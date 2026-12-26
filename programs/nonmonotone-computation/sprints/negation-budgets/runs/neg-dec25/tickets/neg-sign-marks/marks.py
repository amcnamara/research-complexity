"""Finite proof/occurrence checks for the adaptive exchange claim. Run with -B."""
from collections import defaultdict
from functools import lru_cache, reduce
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.with_name("neg-sign-sound")))
from control import DAG, Host  # same incidence model and independent half-path test


class Circuit(DAG):
    """A, projected P, and the exact fallback. Count every binary gate."""
    def __init__(self, H, *, local=False, balanced=False, pad=False, strong=False):
        self.N, self.gates = len(H.arcs), []
        self.groups = {}

        def gate(op, *args):
            self.gates.append((op, args))
            return self.N + len(self.gates) - 1

        def meet(seq):
            return reduce(lambda a, b: gate('&', a, b), seq)

        def join(seq):
            return reduce(lambda a, b: gate('|', a, b), seq)

        def tree(args, start=0):
            if len(args) == 1:
                return args[0]
            m = len(args) // 2 if balanced else len(args) - 1
            node = meet([tree(args[:m], start), tree(args[m:], start + m)])
            self.groups[node] = set(range(start, start + len(args)))
            return node

        left = [[H.e[t] for t in H.edges if H.ends[t][0] == i] for i in H.L]
        bad = [meet([a, v]) for u, v, l, a, r, b in H.e.values()]
        bad += [meet([meet(h[0] for h in part), join(h[2] for h in part)])
                for part in left]
        if strong:
            bad += [meet([H.e[t][3], H.ends[t][1]]) for t in H.edges]
        self.z = gate('!', join(bad))
        factors = []
        for i, part in enumerate(left):
            idle = meet([i] + [h[0] for h in part])
            busy = join(meet([a, r, b] + [h[0] for h in part if h[0] != u])
                        for u, v, l, a, r, b in part)
            if i == 0:
                self.fan = [meet([term, self.z]) for term in (idle, busy)]
                factors.append(join(self.fan))
            else:
                factors.append(join([idle, busy]))
        self.A = tree(factors)
        if local:
            assert H.ends == [(i, H.k+i) for i in H.L]
            outside, exact = [], []
            for i, (u, v, l, a, r, b) in H.e.items():
                outside.append(join([meet([v, H.k+i]), l]))
                exact.append(join([meet([i, H.k+i, u, v]), meet([l, a, r, b])]))
            core = tree(outside)
            pm = meet(exact)
        else:
            one = gate('1')
            ids = list(range(self.N))
            for i in H.L:
                ids[i] = one
            for u, v, l, a, r, b in H.e.values():
                ids[u], ids[a], ids[r], ids[b] = v, one, one, one
            core = join(meet(ids[t] for t in sorted(w)) for w in H.perms)
            pm = join(meet(sorted(w)) for w in H.perms)
        if pad:
            if local:
                one = gate('1')
            self.pad = meet(join([j, one]) for j in H.R)
            core = meet([core, self.pad])
        self.B = core
        extra = join([meet(pair) for row in H.rows for pair in combinations(row, 2)] +
                     [meet(pair) for u, v, l, a, r, b in H.e.values()
                      for pair in ((a, v), (u, b))])
        self.fallback = meet([pm, extra])
        self.out = join([meet([self.A, self.B]), self.fallback])
        assert [n for n, (_, ids) in enumerate(self.gates, self.N)
                if self.z in ids] == self.fan
        assert sum(op == '!' for op, _ in self.gates) == 1

    def proofs(self, values, node):
        """Generate all choices, including false ANDs below NOT."""
        if node < self.N:
            pos = {node} if values[node] else set()
            yield node, (), pos, {node} - pos, False
            return
        op, ids = self.gates[node - self.N]
        if op in ('&', '|') and values[node] == (op == '|'):
            choices = [(v,) for v in ids if values[v] == values[node]]
        else:
            choices = [ids]
        for children in choices:
            for sub in product(*(self.proofs(values, v) for v in children)):
                yield (node, sub, set().union(*(p[2] for p in sub)),
                       set().union(*(p[3] for p in sub)),
                       node == self.z or any(p[4] for p in sub))


def occurrences(proof, context=(set(), set(), False)):
    yield proof, context
    for i, child in enumerate(proof[1]):
        rest = list(context)
        for j, other in enumerate(proof[1]):
            if i != j:
                rest = [a | b for a, b in zip(rest, other[2:])]
        yield from occurrences(child, tuple(rest))


def check(H, **opts):
    D = Circuit(H, **opts)
    k = H.k
    strong = opts.get('strong', False)
    simple = opts.get('local') and not opts.get('pad')
    bmin = (2*k+2)//3
    core = set(range(2*k))

    def rows(entries):
        return {H.arcs[t][0] for t in entries}

    @lru_cache(None)
    def values(word):
        return D.evaluate(word)

    choices, groups, census = [], defaultdict(set), []
    projections, repeated = {}, set()
    words = {X: frozenset.union(*H.parts(X)) for X in H.mats}
    for X, word in words.items():
        vals = values(word)
        assert vals[D.out] and not vals[D.fallback]
        A, B = H.parts(X)
        busy = {v for t in X for v in H.ends[t]}
        expected = {H.e[t][1 if t in X else 3] for t in H.edges}
        expected.update(H.e[t][0] for t in X)
        expected.update(H.e[t][2] for t in H.edges if H.ends[t][0] not in busy)
        if strong:
            expected.update(busy & set(H.R))
        at_word = set()
        count = 0
        for proof in D.proofs(vals, D.out):
            count += 1
            assert proof[2] == word and proof[3] == expected
            assert rows(expected) <= rows(A)
            assert len(rows(expected)) == k + len(H.edges) + strong*len(X)
            labels = set()
            for (g, _, inside, neg, z), (outside, nout, zo) in occurrences(proof):
                r = rows(inside) & core
                if not bmin <= len(r) <= 4*k//3:
                    continue
                assert inside <= A or inside <= B
                assert z != zo and (neg if z else nout) == expected
                if g in (D.A, D.B):
                    assert not (rows(inside | neg) & rows(outside | nout))
                labels.add(g)
                rep = r & rows(outside)
                if simple:
                    assert not rep
                    assert len(D.groups[g]) == len(r)
                    key = g, frozenset(D.groups[g] & X)
                    at_word.add(key)
                    projections.setdefault(key, len(projections))
                if g == getattr(D, 'pad', None) and len(r) == bmin:
                    assert r == rep
                    repeated.add(X)
                groups[g].add((X, frozenset(inside), frozenset(outside), z, zo))
            assert {D.A, D.B} <= labels
        assert count > 0
        census.append(count)
        choices.append([1 << projections[key] for key in at_word])

    # Both wires from z matter to the total answer under both overrides.
    e = next(t for t in H.edges if H.ends[t][0] == 0)
    idle, active = frozenset(), frozenset([e])
    for wire, X, Y in [(D.fan[0], idle, active), (D.fan[1], active, idle)]:
        crossed = H.parts(X)[0] | H.parts(Y)[1]
        assert not D.evaluate(words[X], (wire, False))[D.out]
        assert not H.half_check(crossed) and D.evaluate(crossed, (wire, True))[D.out]

    checked = 0
    for g, group in groups.items():
        for (X, part, _, z, _), (Y, _, rest, _, zo) in product(group, repeat=2):
            mix = part | rest
            blocked = (z or zo) and not values(mix)[D.z]
            if not blocked:
                assert values(mix)[D.out] and H.half_check(mix)
                assert words[Y] - rest <= part
                if strong:
                    active = [{p for e in M for p in H.ends[e]} for M in (X, Y)]
                    assert not (rows(part) & core & (active[0] ^ active[1]))
            if simple:
                assert blocked == bool(D.groups[g] & (X ^ Y))
            if g == getattr(D, 'pad', None):
                assert blocked == (strong and bool(rows(part) - rows(H.parts(Y)[1])))
            checked += 1

    print(f"k={k} edges={len(H.edges)} {opts} gates={len(D.gates)} "
          f"words={len(words)} proofs={sum(census)} pairs={checked}", end='')
    if simple:
        assert len(D.gates) == 32*k+1
        totals = [reduce(int.__or__, assignment).bit_count() for assignment in product(*choices)]
        width = min(len(D.groups[g]) for g in groups)
        assert min(totals) == 2**width
        print(f" assignments={len(totals)} minK={min(totals)}", end='')
    if opts.get("pad"):
        assert repeated == {X for X in H.mats if len(X) <= k-bmin}
        print(f" all-repeated={len(repeated)}", end='')
    print()


if __name__ == "__main__":
    three = Host(3, [(i, 3+i) for i in range(3)])
    four = Host(4, [(i, 4+i) for i in range(4)])
    square = Host(2, list(product(range(2), range(2, 4))))
    check(three, local=True)
    check(four, local=True, balanced=True)
    for extra in (False, True):
        check(three, local=True, pad=True, strong=extra)
        check(square, pad=True, strong=extra)
