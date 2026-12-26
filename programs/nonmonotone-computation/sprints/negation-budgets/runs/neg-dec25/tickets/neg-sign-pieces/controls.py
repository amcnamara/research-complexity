"""Small fixed proof-exchange controls. Run with python3 -B controls.py."""
from collections import Counter, defaultdict
from functools import lru_cache, reduce
from itertools import combinations
from operator import xor
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.with_name("neg-sign-marks")))
from marks import Circuit, Host


def circuit(order, balanced):
    """Set the two product orders and pair the two forbidden terms per switch.
    This is done once, before forming any proofs. Use the parent's gate IDs.
    """
    k = len(order)
    H = Host(k, [(i, k+i) for i in range(k)])
    D = Circuit(H, local=True, balanced=balanced)
    binary = lambda g: D.gates[g-D.N]

    def leaves(g):
        if g not in D.groups:
            return [g]
        _, (l, r) = binary(g)
        return leaves(l) + leaves(r)

    B = leaves(D.B)
    remap = {g: B[i] for g, i in zip(B, order)}

    def permute(g):
        if g not in D.groups:
            return remap[g]
        op, args = binary(g)
        D.gates[g-D.N] = op, tuple(permute(c) for c in args)
        D.groups[g] = {order[i] for i in D.groups[g]}
        return g

    permute(D.B)
    assert leaves(D.B) == [B[i] for i in order]
    terms, joins = [], []

    def collect(g):
        op, args = binary(g)
        if op == '|':
            for c in args:
                collect(c)
            joins.append(g)
        else:
            assert op == '&'
            terms.append(g)

    root, = binary(D.z)[1]
    collect(root)
    ids = iter(sorted(joins))

    def join(l, r):
        g = next(ids)
        D.gates[g-D.N] = '|', (l, r)
        return g

    def assemble(gs):
        if len(gs) == 1:
            return gs[0]
        t = len(gs) // 2 if balanced else len(gs) - 1
        return join(assemble(gs[:t]), assemble(gs[t:]))

    assert assemble([join(terms[i], terms[k+i]) for i in range(k)]) == root
    assert len(D.gates) == 32*k+1 and D.N == 8*k
    assert all(max(args) < g for g, (_, args) in enumerate(D.gates, D.N))
    return H, D


def branches(proof, val, parents=()):
    label, children, pos, neg, _ = proof
    signed = label if val[label] else ~label
    yield signed, parents, pos, neg
    for sub in children:
        yield from branches(sub, val, parents+(signed,))


def mask(indices):
    return sum(1 << i for i in indices)


def check(order, balanced, r, holes=False):
    k = len(order)
    H, D = circuit(order, balanced)
    groups = defaultdict(dict)
    expected = {}
    words, negative = {}, {}

    @lru_cache(None)
    def values(word):
        return D.evaluate(word)

    matching = lru_cache(None)(H.half_check)
    for X in H.mats:
        x = mask(X)
        words[x] = frozenset.union(*H.parts(X))
        val = values(words[x])
        assert val[D.out] and not val[D.fallback]
        proof, = D.proofs(val, D.out)
        assert proof[2] == words[x] and len(proof[3]) == 2*k
        negative[x] = proof[3]
        nodes = list(branches(proof, val))
        assert len({g for g, *_ in nodes}) == len(nodes)
        # Addresses with the active or idle origin, indexed by switch.
        A, B, C, E = [], [], [], []
        for i, (u, v, l, a, right, back) in H.e.items():
            A.append(right if i in X else i)
            B.append(l if i in X else k+i)
            C.append(v if i in X else a)
            E.append(u if i in X else l)
        assert set(C+E) == proof[3]

        # Context starts unselected. At each chosen edge toggle the color.
        # In the subtree model, exclude cuts below a chosen edge.
        for cuts in range(1, r+1):
            for pick in combinations(nodes[1:], cuts):
                labels = {w[0] for w in pick}
                ancestry = tuple((g, tuple(t for t in path if t in labels))
                                 for g, path, *_ in pick)
                if not holes and any(path for _, path in ancestry):
                    continue
                pos = reduce(xor, (w[2] for w in pick))
                neg = reduce(xor, (w[3] for w in pick))
                core = [H.arcs[i][0] for i in pos if H.arcs[i][0] < 2*k]
                if not 2*k <= 3*len(set(core)) <= 4*k:
                    continue
                U, V, W, Z = (mask(i for i in range(k) if a[i] in s)
                              for a, s in ((A,pos), (B,pos), (C,neg), (E,neg)))
                assert U.bit_count() + V.bit_count() == len(set(core)) == len(core)
                key = tuple(sorted(labels))
                assert len(key) == cuts
                meta = U, V, W, Z, ancestry
                assert expected.setdefault(key, meta) == meta
                assert x not in groups[key]
                groups[key][x] = frozenset(pos), frozenset(neg)

    pairs, stats = 0, []
    for key, group in groups.items():
        U, V, W, Z, _ = expected[key]
        diff = U ^ V
        old = diff | (U ^ W) | (U ^ Z)
        for x, (d, neg) in group.items():
            for y, (other, neg_other) in group.items():
                mix = d | (words[y] - other)
                stale = bool(mix & (neg | (negative[y] - neg_other)))
                val = values(mix)
                assert (not val[D.z]) == bool(diff & (x ^ y))
                assert stale == bool(old & (x ^ y))
                assert val[D.out] == val[D.z] == matching(mix)
                pairs += 1
        def fibers(bits):
            counts = Counter(x & bits for x in group)
            return len(counts), max(counts.values())

        stats.append((len(group), fibers(diff), fibers(old)))

    def optimum(literal):
        # Largest independent set gives a lower bound for every adaptive
        # assignment. A single signature on the entire cube meets it here.
        j = 2 if literal else 1
        biggest = max(row[j][1] for row in stats)
        attainable = min(row[j][0] for row in stats if row[0] == 2**k)
        assert biggest * attainable == 2**k
        return attainable

    result = optimum(False), optimum(True)
    print(f'order={order} balanced={balanced} r={r} holes={holes} '
          f'records={len(groups)} pairs={pairs} K={result}')
    return result


def comb(k, r, holes):
    """Check just the geometric optimization on opposite combs."""
    whole = (1 << k) - 1
    first = [(1 << i)-1 for i in range(2, k+1)]
    last = [m << (k-i) for i, m in enumerate(first, 2)]
    a = [1 << i for i in range(k)] + first
    b = [1 << i for i in range(k)] + last
    edges = a + [m << k for m in b]
    best = k
    for count in range(1, r+1):
        for pick in combinations(edges, count):
            moved = reduce(xor, pick)
            if not holes and moved.bit_count() != sum(x.bit_count() for x in pick):
                continue
            if 2*k <= 3*moved.bit_count() <= 4*k:
                best = min(best, ((moved & whole) ^ (moved >> k)).bit_count())
    return best


def grid(m):
    """Both antichains and arbitrary toggles on perfect trees, for m=2,4."""
    k = m*m
    whole = (1 << k)-1

    def nodes(order):
        yield mask(order)
        if len(order) > 1:
            n = len(order) // 2
            yield from nodes(order[:n])
            yield from nodes(order[n:])

    rows = list(nodes(list(range(k))))
    cols = list(nodes([i*m+j for j in range(m) for i in range(m)]))
    edges = rows + [z << k for z in cols]
    best = [k, k]
    for r in range(1, m+1):
        for pick in combinations(edges, r):
            moved = reduce(xor, pick)
            size = moved.bit_count()
            if 2*k <= 3*size <= 4*k:
                d = ((moved & whole) ^ (moved >> k)).bit_count()
                best[1] = min(best[1], d)
                if sum(z.bit_count() for z in pick) == size:
                    best[0] = min(best[0], d)
        assert m*(m+1-r) <= 54*best[1] and 2*best[0] <= 3*m*(m+1-r)
        print(f'grid m={m} r={r} min split (disjoint, nested)={tuple(best)}')
    target = mask(range(k//2))
    matches = [mask(i*m+j for i in range(m//2)) for j in range(m)]
    assert target in rows and all(g in cols for g in matches)
    assert sum(matches) == target and target.bit_count() * 2 == k


if __name__ == '__main__':
    assert check([0,1,2,3], True, 2) == (1, 4)
    assert check([0,1,2,3], True, 3) == (1, 1)
    assert check([0,2,1,3], True, 2)[0] == 2
    for holes in (False, True):
        assert check([3,2,1,0], False, 2, holes)[0] == 2
    for k in range(3, 11):
        for r in range(1, 5):
            assert comb(k, r, False) == max(0, (2*k+2)//3 - 2*(r-1))
    print('opposite combs k=3..10 r=1..4 passed')
    assert (comb(9, 3, False), comb(9, 3, True)) == (2, 0)
    print('opposite combs k=9 r=3 split counts 2 without holes, 0 with holes')
    grid(2)
    grid(4)
