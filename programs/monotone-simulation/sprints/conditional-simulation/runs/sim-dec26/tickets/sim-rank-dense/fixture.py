"""Exact labelled fixtures for the two graph variants. No clique search."""
from itertools import combinations, product
from math import comb
from random import Random


def bits(items):
    return sum(1 << i for i in items)


def weight(rows):
    return sum(map(int.bit_count, rows)) // 2


def add(rows, i, j):
    assert i != j and not (rows[i] >> j & 1 or rows[j] >> i & 1)
    rows[i] |= 1 << j
    rows[j] |= 1 << i


def coords(rows, i, j):
    x = rows[i] >> j & 1
    return rows[i].bit_count(), rows[j].bit_count(), x, (rows[i] & rows[j]).bit_count()


def order(T, unions):
    if not unions:
        return T
    a, b, x, c = T
    return x, a - x, b - x, c, a + b - 2 * x - c


def dominates(new, old, unions):
    return all(a >= b for a, b in zip(order(new, unions), order(old, unions)))


class Graph:
    def __init__(self, v, unions):
        self.unions = unions
        self.v = v
        d = self.d = v // 64
        h = self.h = (v + 1) // 2
        H = self.H = 5 * d
        s = self.s = h - H
        assert d >= 10 and 30 * d + 8 <= v - s
        labels = list(range(v))
        Random(712 + v).shuffle(labels)

        def take(count):
            return [labels.pop() for _ in range(count)]

        self.pad = take(s)
        self.A = [take(d), take(d)]
        self.U = [take(d), take(d)]
        self.R = [take(d // 2), take(d - d // 2)]
        self.core = sum(self.A + self.U + self.R, [])
        self.X = [take(2 * (d + 1)) for _ in range(2)]
        self.Z = [take(3 * d) for _ in range(2)]
        self.P, self.Q = take(d), take(d)
        self.common = take(H + 4 * d)
        self.private = [take(2 * (d + 1)) for _ in range(2)]
        self.idle = set(labels)
        rows = self.rows = [0] * v
        full = (1 << v) - 1
        pad = bits(self.pad)
        C = bits(self.core)
        for i in range(v):
            rows[i] = full ^ (1 << i) if pad >> i & 1 else pad
        for i in self.core:
            rows[i] |= C ^ (1 << i)

        parts = [[x for j, x in enumerate(self.X[side]) if (j // 2) % 2 == color]
                 for side in range(2) for color in range(2)]
        parts.append(self.Z[0] + self.Z[1])
        E = sum(len(A) * len(B) for A, B in combinations(parts, 2))
        self.reserved = [Z[2::3] if unions else [] for Z in self.Z]
        if unions:
            E += d * d - 8 * d * (d + 1)
            parts[-1] = sorted(set(parts[-1]) - set(sum(self.reserved, [])))
            for i, j in product(*self.reserved):
                add(rows, i, j)
        for A, B in combinations(parts, 2):
            for i, j in product(A, B):
                add(rows, i, j)
        for side in range(2):
            for j, x in enumerate(self.X[side]):
                across = self.A[1 - side] + self.U[1 - side]
                for z in across + self.R[(j // 2) % 2]:
                    add(rows, x, z)
            for comp, group in enumerate([self.A[side], self.U[side]]):
                for z in group:
                    add(rows, z, self.X[side][comp])
            for z in (self.P, self.Q)[side]:
                for j in self.common[:H] + self.private[side]:
                    add(rows, z, j)
        self.W0 = (comb(s, 2) + s * (v - s) + comb(H, 2) + E
                   + 4 * sum(len(self.R[j % 2]) for j in range(d + 1))
                   + 4 * d * (2 * (d + 1) + 1) + 2 * d * (H + 2 * (d + 1)))
        assert weight(rows) == self.W0

    def begin(self, r):
        self.r = r
        self.D = self.h + 2 * (self.d + 1) + 5 * r
        self.c = self.h + 4 * r
        self.W = self.W0 + 29 * self.d * r
        assert self.W == weight(self.rows)
        self.main = [A.copy() for A in self.A]
        self.comp = [U.copy() for U in self.U]
        self.match = [(p, self.Q[(j + r) % self.d]) for j, p in enumerate(self.P)]
        self.levels()

    def levels(self):
        for i in sum(self.main + self.comp, []):
            assert self.rows[i].bit_count() == self.D
        for i, j in self.match:
            assert coords(self.rows, i, j) == (self.D, self.D, 0, self.c)

    def core_step(self, side, i, comp):
        r = self.r
        left = self.comp if comp else self.main
        left[side].remove(i)
        X = self.X[side]
        for z in [X[2*r + 1 - comp], X[2*r + 2 + comp]] + self.Z[side][3*r:3*r+3]:
            add(self.rows, i, z)

    def outside_step(self, pair):
        self.match.remove(pair)
        add(self.rows, *pair)
        start = self.H + 4 * self.r
        for i in pair:
            for z in self.common[start:start+4]:
                add(self.rows, i, z)

    def finish(self):
        for side in range(2):
            for comp, left in enumerate([self.main, self.comp]):
                for i in left[side].copy():
                    self.core_step(side, i, comp)
        for pair in self.match.copy():
            self.outside_step(pair)
        assert weight(self.rows) == self.W + 29 * self.d
        pad = bits(self.pad)
        for i, row in enumerate(self.rows):
            assert not row >> i & 1
            assert row & pad == pad & ~(1 << i)
