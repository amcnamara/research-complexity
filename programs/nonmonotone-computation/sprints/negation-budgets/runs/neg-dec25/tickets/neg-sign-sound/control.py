"""Structural checks of the one-NOT exchange example on three fixed hosts."""
from functools import reduce
from itertools import combinations, product
from operator import and_, or_


def subsets(items):
    for n in range(len(items) + 1):
        yield from map(frozenset, combinations(items, n))


class Host:
    def __init__(self, k, pairs):
        self.k, self.edges = k, range(len(pairs))
        self.ends = pairs
        self.L, self.R = range(k), range(k, 2*k)
        self.m = 2*k + 2*len(pairs)
        self.loops = list(range(self.m))
        arcs = [(x, x) for x in self.loops]
        self.e = {}
        for t, (i, j) in enumerate(pairs):
            u, v = 2*k + 2*t, 2*k + 2*t + 1
            l, a, r, b = range(len(arcs), len(arcs) + 4)
            self.e[t] = u, v, l, a, r, b
            arcs.extend([(i, u), (u, j), (j, v), (v, i)])
        self.arcs = arcs
        self.rows, self.cols = ([[z for z, edge in enumerate(arcs) if edge[side] == x]
                                 for x in self.loops] for side in (0, 1))
        self.mats = [X for X in subsets(self.edges) if
                     len({v for t in X for v in pairs[t]}) == 2*len(X)]
        # Board permutations for the test DAG, by row and column incidence.
        self.perms = [frozenset(w) for w in product(*self.rows)
                      if len({arcs[z][1] for z in w}) == self.m]

    def parts(self, X):
        points = {v for t in X for v in self.ends[t]}
        A, B = set(self.L) - points, set(self.R) - points
        for t, (u, v, l, a, r, b) in self.e.items():
            if t in X:
                A.update((a, r, b))
                B.add(l)
            else:
                A.add(u)
                B.add(v)
        return frozenset(A), frozenset(B)

    def half_check(self, word):
        # Independently enumerate the two directed halves. They must hit
        # the same core labels and cover unused labels by their loops.
        for P, Q in product(self.mats, repeat=2):
            ends = {v for t in P for v in self.ends[t]}
            if ends != {v for t in Q for v in self.ends[t]}:
                continue
            if not (set(range(2*self.k)) - ends <= word):
                continue
            if all(({l, a} if t in P else {u}) <= word and
                   ({r, b} if t in Q else {v}) <= word
                   for t, (u, v, l, a, r, b) in self.e.items()):
                return True
        return False


class DAG:
    def __init__(self, H):
        self.N = len(H.arcs)
        self.gates = []

        def gate(op, *ids):
            self.gates.append((op, ids))
            return self.N + len(self.gates) - 1

        def meet(seq):
            return reduce(lambda i, j: gate('&', i, j), seq)

        def join(seq):
            return reduce(lambda i, j: gate('|', i, j), seq)

        per_left = [[H.e[t] for t in H.edges if H.ends[t][0] == i] for i in H.L]
        self.signal = join([meet([a, v]) for u, v, l, a, r, b in H.e.values()] +
                           [meet([meet(z[0] for z in part), join(z[2] for z in part)])
                            for part in per_left])
        self.z = gate('!', self.signal)
        local = []
        for i, part in enumerate(per_left):
            idle = meet([i] + [z[0] for z in part])
            active = join(meet([a, r, b] + [z[0] for z in part if z[0] != u])
                          for u, v, l, a, r, b in part)
            if i == 0:
                self.fan = [meet((idle, self.z)), meet((active, self.z))]
                local.append(join(self.fan))
            else:
                local.append(join((idle, active)))
        self.U = meet(local)
        one = gate('1')
        labels = list(range(self.N))
        for i in H.L:
            labels[i] = one
        for u, v, l, a, r, b in H.e.values():
            labels[u] = v
            labels[a] = labels[r] = labels[b] = one
        self.V = join(meet(labels[t] for t in sorted(w)) for w in H.perms)
        self.guarded = meet((self.U, self.V))
        pm = join(meet(sorted(w)) for w in H.perms)
        extra = join([meet(pair) for row in H.rows for pair in combinations(row, 2)] +
                     [meet(pair) for u, v, l, a, r, b in H.e.values()
                      for pair in ((a, v), (u, b))])
        self.fallback = meet((pm, extra))
        self.out = join([self.guarded, self.fallback])
        assert sum(op == '!' for op, _ in self.gates) == 1
        assert [i for i, (_, ids) in enumerate(self.gates, self.N)
                if self.z in ids] == self.fan

    def evaluate(self, word, replace=None):
        vals = [i in word for i in range(self.N)]
        for op, ids in self.gates:
            if op == '1':
                vals.append(True)
            elif op == '!':
                vals.append(not vals[ids[0]])
            else:
                a, b = ids
                val = replace[1] if replace and len(vals) == replace[0] else vals[b]
                vals.append((and_ if op == '&' else or_)(vals[a], val))
        return vals

    def proof(self, vals, root):
        if root < self.N:
            return ({root}, set()) if vals[root] else (set(), {root})
        op, ids = self.gates[root - self.N]
        if len(ids) == 2 and vals[root] == (op == '|'):
            ids = [next(t for t in ids if vals[t] == vals[root])]
        pieces = [self.proof(vals, t) for t in ids]
        return tuple(set().union(*(p[k] for p in pieces)) for k in (0, 1))


def check(H):
    D = DAG(H)
    perms = set(H.perms)
    parts = {X: H.parts(X) for X in H.mats}
    switches = {a | b for a, b in parts.values()}
    assert switches <= perms
    for A, B in parts.values():
        vals = D.evaluate(A | B)
        assert vals[D.guarded] and not vals[D.fallback]
        pos, neg = D.proof(vals, D.U)
        assert pos == A and D.proof(vals, D.V) == (set(B), set())
        inside = {H.arcs[t][0] for t in pos | neg}
        outside = {H.arcs[t][0] for t in B}
        assert inside.isdisjoint(outside)
        assert len(inside & set(range(2*H.k))) == H.k
    heavy = 0
    for X, Y in product(H.mats, repeat=2):
        mix = parts[X][0] | parts[Y][1]
        vals = D.evaluate(mix)
        assert len(mix) == H.m + len(X) - len(Y)
        assert vals[D.z] == vals[D.out] == H.half_check(mix) == (X == Y)
        heavy += len(mix) > H.m

    # The two signal uses are individually live under both replacements.
    e = next(t for t in H.edges if H.ends[t][0] == 0)
    for i, (X, Y) in enumerate(((frozenset(), frozenset([e])),
                                (frozenset([e]), frozenset()))):
        x = parts[X][0] | parts[X][1]
        y = parts[X][0] | parts[Y][1]
        assert not D.evaluate(x, (D.fan[i], False))[D.out]
        assert D.evaluate(y, (D.fan[i], True))[D.out] and not H.half_check(y)

    # Coverage control on one crossing switch with all private rows duplicated.
    u, v, l, a, r, b = H.e[e]
    i, j = H.ends[e]
    mixed_cover = (set(H.loops) - {j}) | {r, a, b}
    assert len(mixed_cover) == H.m + 2
    assert all(mixed_cover.intersection(row) for row in H.rows + H.cols)
    assert not H.half_check(mixed_cover)

    if D.N <= 16:
        tests = subsets(range(D.N))
    else:
        tests = set(perms)
        for p in perms:
            tests.update(p ^ {t} for t in range(D.N))
        tests.update(x | y for x, y in product(perms, repeat=2))
    total = 0
    for word in tests:
        vals = D.evaluate(word)
        truth = H.half_check(word)
        assert vals[D.out] == truth and (not vals[D.guarded] or truth)
        if word in perms:
            assert vals[D.fallback] == (word not in switches)
        total += 1
    print(f'bits={D.N} gates={len(D.gates)-1} permutations={len(perms)} '
          f'switches={len(switches)} hybrids={len(parts)**2} heavy={heavy} boards={total}')


if __name__ == '__main__':
    check(Host(1, [(0, 1)]))
    check(Host(2, [(0, 2), (1, 3)]))
    check(Host(2, list(product(range(2), range(2, 4)))))
