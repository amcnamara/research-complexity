"""Exact signed fixtures. Only pattern moments and designated probes are read."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, lcm
from random import Random


def edge(x, y):
    assert x != y
    return min(x, y), max(x, y)


class Layout:
    def __init__(self, r, sizes, marker_count=None):
        self.r, self.m = r, len(sizes)
        self.cells = []
        j = 0
        for q in sizes:
            self.cells.append(tuple(range(j, j+q)))
            j += q
        t = marker_count or self.m
        self.markers = list(range(j, j+t))
        self.fill = list(range(j+t, 3*r))
        assert len(self.fill) >= r+2
        self.patterns = Counter()
        self.L = 2**(8*r)

    def add(self, selected, w=1):
        assert len(set(selected)) == len(selected) <= self.r
        self.patterns[tuple(sorted(selected))] += w

    def moments(self):
        f = len(self.fill)
        scale = 32*lcm(*(comb(f, self.r-len(A)) for A in self.patterns))
        h, z, total, filler, within = Counter(), Counter(), 0, 0, 0
        cross = Counter()
        for A, wt in self.patterns.items():
            w = scale*wt
            total += w
            j = self.r-len(A)
            assert w % comb(f, j) == 0
            filler += w*j//f
            within += w*j*(j-1)//(f*(f-1))
            for x in A:
                h[x] += w
                cross[x] += w*j//f
            for e in combinations(A, 2):
                z[e] += w
        for y in self.fill:
            h[y] = filler
            for x in range(self.fill[0]):
                z[x, y] = cross[x]
        for e in combinations(self.fill, 2):
            z[e] = within
        assert len(z) == comb(3*self.r, 2) and min(z.values()) > 0
        assert all(v % 32 == 0 for v in z.values())
        assert sum(h.values()) == self.r*total and sum(z.values()) == comb(self.r, 2)*total
        rows = Counter()
        for (i, j), v in z.items():
            rows[i] += v
            rows[j] += v
        assert all(rows[i] == (self.r-1)*v for i, v in h.items())
        assert max(h.values()) < total
        assert (total+20).bit_length() < comb(3*self.r, 2)
        self.mass, self.h, self.z, self.scale = total, h, z, scale

    def verify(self, S):
        S = sorted(S)
        assert self.mass-sum(self.h[i] for i in S)+sum(
            self.z[e] for e in combinations(S, 2)) == 0
        assert 7*self.mass < 5*sum(self.h[i] for i in S) < 8*self.mass

    def choice(self, word):
        return set(self.markers).union(C[b] for C, b in zip(self.cells, word))

    def perturb(self, a, b, c, d, S):
        change = {edge(a, c): 1, edge(b, d): 1, edge(a, d): -1, edge(b, c): -1}
        assert sum(v for e, v in change.items() if set(e) <= S) == -1
        for i in (a, b, c, d):
            assert sum(v for e, v in change.items() if i in e) == 0
        for sign in (-1, 1):
            distance = 0
            new = self.z.copy()
            for e, v in change.items():
                old = self.z[e]+18, 18
                fields = old[0]+int(sign*v == 1), old[1]+int(sign*v == -1)
                distance += sum((p ^ q).bit_count() for p, q in zip(fields, old))
                new[e] = fields[0]-fields[1]
                assert new[e] == self.z[e]+sign*v > 0
            assert distance == 4 and sum(new.values()) == sum(self.z.values())
            assert all(sum(v for e, v in new.items() if i in e) == (self.r-1)*h
                       for i, h in self.h.items())
            assert self.mass-sum(self.h[i] for i in S)+sum(
                new[e] for e in combinations(sorted(S), 2)) == -sign


def sparse(sizes):
    a = Layout(sum(sizes), sizes)
    m = a.m
    for i, C in enumerate(a.cells):
        a.add(C, a.L)
        a.add([a.markers[i], a.markers[(i+1) % m]], a.L)
        for t in a.markers:
            a.add([*C, t])
    for C, D in combinations(a.cells, 2):
        a.add(C+D)
    for t in a.markers:
        a.add([t])
    for e in combinations(a.markers, 2):
        a.add(e)
    return a


def sparse_trials():
    number = 0
    for m, q in ((3, 2), (4, 3), (5, 7), (4, 12)):
        a = sparse([q]*m)
        a.moments()
        C, D = a.cells[:2]
        S = a.choice([0, 1]+[0]*(m-2))
        a.verify(S)
        a.perturb(C[0], C[1], D[0], D[1], S)
        # Pressure from the residual singleton reading at every rare option.
        for i in range(a.r):
            value = sum(a.z[edge(i, j)] for j in S if i != j)
            assert (value-int(i not in S)*a.h[i])*2**(4*a.r) <= a.h[i]
            assert 3*m*a.h[i] >= a.mass
        for t in range(1, q+1):
            assert Q(q-t, q) <= Q(q-1, q)**t
            number += 1
    return number


def internal(q):
    # One cell of q options, q markers and 4q fillers.
    a = Layout(2*q, [q], q)
    C = a.cells[0]
    for i, x in enumerate(a.markers):
        a.add([x], a.L)
        a.add([x, a.markers[(i+1) % q]], a.L)
        for y in C:
            a.add([x, y])
    for pair in combinations(a.markers, 2):
        a.add(pair)
    for i in range(0, q, 2):
        a.add([x for x in C if x not in (i, i+1)])
    a.moments()
    assert len(set(a.h[i] for i in C)) == 1
    assert len(set(a.z[e] for e in combinations(C, 2))) == 2
    for y in range(q, 6*q):
        assert len(set(a.z[i, y] for i in C)) == 1
    S = set(a.markers).union([0, 6])
    a.verify(S)
    a.perturb(0, 2, 4, 6, S)
    return len(a.patterns)


def records(n, edges, q):
    a = sparse([q]*n+[q*q]*len(edges))
    for l, (i, j) in enumerate(edges):
        for u, v in product(range(q), repeat=2):
            x = a.cells[n+l][q*u+v]
            for vertex, target in [(i, u), (j, v)]:
                for t in range(q):
                    if t != target:
                        a.add([a.markers[0], x, a.cells[vertex][t]])
    a.moments()
    rows = []
    for word in product(range(q), repeat=n):
        digits = list(word)+[q*word[i]+word[j] for i, j in edges]
        S = a.choice(digits)
        a.verify(S)
        rows.append(sum(1 << x for x in S if x < a.r))
    return a, rows


def common_views(n, edges, q, full_check=False):
    a, rows = records(n, edges, q)
    rng = Random(24)
    full = (1 << a.r)-1
    if full_check:
        partitions = range(1, full)
    else:
        partitions = [rng.randrange(1, full) for _ in range(256)]
        partitions += [(1 << j)-1 for j in range(1, a.r)]
    count = 0
    for A in partitions:
        # Connected components of the bipartite tie relation, via both projections.
        parent = {x: x for x in rows}

        def find(x):
            while parent[x] != x:
                x = parent[x]
            return x

        for side in (A, full ^ A):
            seen = {}
            for x in rows:
                k = x & side
                if k in seen:
                    parent[find(x)] = find(seen[k])
                seen[k] = x
        parts = Counter(find(x) for x in rows)
        # Greedily pick common observations. A split cell gives membership
        # on its support. Different monochrome tables give a common vertex.
        supports, colors = [], [set() for _ in range(n)]
        for C, scope in zip(a.cells, [(v,) for v in range(n)]+edges):
            bits = {(A >> x) & 1 for x in C}
            if len(bits) == 2:
                supports.append(set(scope))
            else:
                for v in scope:
                    colors[v].update(bits)
        supports += [{v} for v in range(n) if len(colors[v]) == 2]
        used = set()
        t = 0
        for scope in supports:
            if used.isdisjoint(scope):
                used.update(scope)
                t += 1
        L = min(A.bit_count(), a.r-A.bit_count())
        degree = max(sum(v in e for e in edges) for v in range(n))
        # All fixture graphs here have vertex expansion at least 1/2.
        assert L <= 6*(q+q*q*degree)*t
        assert max(parts.values())*q**(2*t) <= len(rows)*(q*q-1)**t
        assert len(parts) >= 2**t
        count += 1
    return count


if __name__ == '__main__':
    print('sparse counts', sparse_trials(), 'internal patterns', [internal(q) for q in (8, 16)])
    print('partitions', [common_views(n, list(combinations(range(n), 2)), q, n == 2)
                         for n, q in ((2, 2), (3, 2), (4, 2), (4, 3))])
