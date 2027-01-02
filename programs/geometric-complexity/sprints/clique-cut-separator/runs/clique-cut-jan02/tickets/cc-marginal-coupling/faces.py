"""Exact rational identities for the subspaces of simultaneous ties."""
from collections import defaultdict
from fractions import Fraction as F
from random import Random
from itertools import combinations, product


def edge(a, b):
    assert a != b
    return min(a, b), max(a, b)


def total(*terms):
    out = defaultdict(int)
    for scale, v in terms:
        for key, x in v.items():
            out[key] += scale*x
    return {key: x for key, x in out.items() if x}


def trade(a, b, f, h):
    assert len({a, b, f, h}) == 4
    return {edge(a, b): 1, edge(f, h): 1, edge(a, h): -1, edge(b, f): -1}


def clique(A):
    return {e: 1 for e in combinations(sorted(A), 2)}


def pairs(q):
    return total(*((v, clique(A)) for A, v in q.items()))


def g(j):
    return (j-1)*(j-2)//2


class Basis:
    """Track exact identities among clique incidence vectors, with no LP calls."""
    def __init__(self, tight, target):
        self.rows = {}
        order = list(tight)
        Random(2143).shuffle(order)
        for A in order:
            v, rep = self.reduce(clique(A))
            if v:
                key = min(v)
                scale = F(1, v[key])
                self.rows[key] = (total((scale, v)),
                                  total((scale, {A: 1}), (-scale, rep)))
                if len(self.rows) == target:
                    return
        raise AssertionError(f"only {len(self.rows)} independent atoms, expected {target}")

    def reduce(self, v):
        rep = {}
        while v and (key := min(v)) in self.rows:
            row, coeff = self.rows[key]
            scale = v[key]
            v = total((1, v), (-scale, row))
            rep = total((1, rep), (scale, coeff))
        return v, rep

    def represent(self, v):
        rest, rep = self.reduce(v)
        assert not rest and pairs(rep) == v
        return rep


class Grid:
    def __init__(self, r, counts, markers=2):
        self.r, self.m = r, len(counts)
        self.markers = list(range(markers))
        k = markers
        self.ends = {}
        for i, entries in enumerate(counts):
            for b, n in enumerate(entries):
                self.ends[i, b] = list(range(k, k+n))
                k += n
        self.fill = list(range(k, 3*r))
        assert len(self.fill) >= r+2 and markers >= 2
        self.cuts = {
            x: frozenset(self.markers).union(*(self.ends[i, b] for i, b in enumerate(x)))
            for x in product((0, 1), repeat=self.m)}
        self.masks = list(map(frozenset, combinations(range(3*r), r)))
        self.free = (-1,)*self.m
        self.B = 2**(r**3)
        self.base = {A: self.B**14 for A in self.tight(self.free)}
        self.kernel = Basis(self.base, (3*r)*(3*r-1)//2 - 1 - self.m*(self.m+1)//2)
        self.H = pairs(self.base)
        assert len(self.H) == (3*r)*(3*r-1)//2

    def tight(self, pin):
        tests = [s for x, s in self.cuts.items() if all(
            v == -1 or v == b for v, b in zip(pin, x))]
        return [a for a in self.masks if all(len(a & s) in (1, 2) for s in tests)]

    def unit(self, i, b):
        return trade(self.ends[i, b][0], self.markers[0], *self.fill[:2])

    def padded(self, pin):
        b = self.B
        fixed = [i for i, v in enumerate(pin) if v != -1]
        all_tight = self.tight(pin)
        q = {a: b**10 for a in all_tight}
        goal = total((1, self.H), *((b**11, self.unit(i, 1-pin[i])) for i in fixed))
        origin = tuple(max(0, x) for x in pin)

        def value(*indices):
            s = self.cuts[tuple(v ^ int(i in indices) for i, v in enumerate(origin))]
            return sum(w*g(len(a & s)) for a, w in q.items())

        def add(w, labels):
            assert w >= 0
            a = frozenset(labels + self.fill[:self.r-len(labels)])
            assert a in q
            q[a] += w

        assert value() == 0
        for i, j in combinations(range(self.m), 2):
            c = value(i, j)-value(i)-value(j)
            if not c:
                continue
            if i not in fixed:
                i, j = j, i
            assert i in fixed
            add(abs(c), [self.markers[0], self.ends[i, 1-origin[i]][0],
                         self.ends[j, origin[j] ^ int(c < 0)][0]])
            assert value(i, j) == value(i) + value(j)
        for i in fixed:
            add(b**11-value(i), self.markers[:2]+[self.ends[i, 1-origin[i]][0]])
        delta = total((1, goal), (-1, self.H), (-1, pairs(q)))
        result = total((1, self.base), (1, q), (1, self.kernel.represent(delta)))
        assert pairs(result) == goal
        assert set(result) == set(all_tight)
        for a, w in result.items():
            if a in self.base:
                assert abs(w-b**14) <= b**13
            else:
                assert b**10 <= w <= b**12
        return result


if __name__ == "__main__":
    results = []
    for r, counts in [(4, [(1, 1)]*2), (5, [(2, 1), (1, 2)]),
                      (6, [(2, 2), (1, 1), (1, 1)])]:
        grid = Grid(r, counts)
        d = len(grid.H)
        checked = 0
        for pin in product((-1, 0, 1), repeat=grid.m):
            h = pin.count(-1)
            q = grid.padded(pin)
            Basis(q, d - 1 - h*(h+1)//2)
            checked += 1
        results.append((r, grid.m, checked))
        print("size, variables, faces", results[-1], flush=True)
    assert sum(t[2] for t in results) == 45
