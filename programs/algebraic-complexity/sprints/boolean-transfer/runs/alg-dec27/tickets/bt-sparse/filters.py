"""Finite checks for (5) through (8). No dependencies outside Python."""
from functools import reduce
from itertools import product
from math import comb
from operator import xor
from random import Random


def parity(values):
    return reduce(xor, values, 0)


def rank(rows):
    basis = {}
    for row in rows:
        while row:
            pivot = row.bit_length()
            if pivot not in basis:
                basis[pivot] = row
                break
            row ^= basis[pivot]
    return len(basis)


def position():
    pairs = 0
    for k in range(1, 33):
        K = 1 << (k - 1).bit_length()
        for a, b in product(range(k), repeat=2):
            coeff = sum(comb(a, u) * comb(b, u) for u in range(k))
            assert coeff == comb(a + b, a)
            assert coeff % 2 == 0 or a + b < K
            delta = sum(comb(a, j) * comb(j, b) for j in range(k)) % 2
            assert delta == (a == b)
            pairs += 1
    print("position selectors and formal pairing coefficients:", pairs)


def geometry():
    count = 0
    # Quotients and remainders exercise the unused fringe of each grid.
    for L in range(1, 18):
        step = 4 * (L + 1)
        for side in range(2, 5):
            for rem in (0, 1, step - 1):
                r = step * side + rem
                starts, ends, used = set(), set(), set()
                for x, y in product(range(0, step * side, step), repeat=2):
                    for i in range(L + 1):
                        z = 3 * L - i
                        path = [(x + j, y + i) for j in range(z + 1)]
                        path.extend((x + z, y + j) for j in range(i + 1, 3 * L + 1))
                        assert all(0 <= u < r and 0 <= v < r for u, v in path)
                        assert all(abs(u - a) + abs(v - b) == 1
                                   for (u, v), (a, b) in zip(path, path[1:]))
                        assert used.isdisjoint(path) and len(path) == len(set(path))
                        used.update(path)
                        starts.add(path[0])
                        ends.add(path[-1])
                m = (L + 1) * (r // step)**2
                assert len(starts) == len(ends) == m
                assert 64 * (L + 1) * m >= r**2
                assert all(min(abs(u - a), abs(v - b)) > L
                           for (u, v), (a, b) in product(starts, ends))
                count += 1
    print("path packings:", count)


def projections():
    # Two independent length-two paths, three labels each. In this test
    # all entries carry the same four terminal mask bits, factored out.
    # A local position selector compares prefix parities for k=2.
    def local(bits, match):
        active = [i for i in range(3) if bits >> i & 1]
        rows = [0] * 3
        for s, i in enumerate(active):
            for t, j in enumerate(active):
                same = ((s - t) % 2 == 0) if match else (s == t)
                if same:
                    rows[i] |= 1 << j
        if match:
            assert rank(rows) <= 2
        return rows

    def tensor(a, b):
        return sum(1 << (9*(3*i+j) + 3*p+q)
                   for i, j, p, q in product(range(3), repeat=4)
                   if (a[i] >> p) & (b[j] >> q) & 1)

    def matrix_rank(z):
        return rank((z >> (9 * i)) & 511 for i in range(9))

    def transform(v):
        # Cumulative XOR over subsets, its own inverse.
        out = list(v)
        for i in range(6):
            for j in range(64):
                if (j >> i) & 1:
                    out[j] ^= out[j ^ (1 << i)]
        return out

    def project(v, high):
        # H is the coefficient of the full triple. J is dense plus blank.
        a, b = (range(8) if high >> i & 1 else (0, 7) for i in range(2))
        return parity(v[i | j << 3] for i, j in product(a, b))

    def test(v, h):
        c = transform(v)
        assert transform(c) == v
        assert max(i.bit_count() for i in range(64) if c[i]) == 2 + h
        for i in range(64):
            if (i & 7) != 7 and i >> 3 != 7:
                assert v[i] == truth[i]
        cuts = [project(v, i) for i in range(4)]
        for i, val in enumerate(cuts):
            assert not val or i.bit_count() * 2 <= h
        assert parity(cuts) == truth[-1]
        assert matrix_rank(parity(cuts)) == 9
        return [matrix_rank(z) for z in cuts]

    def table(f, g):
        return [tensor(local(i & 7, f), local(i >> 3, g)) for i in range(64)]

    truth = table(False, False)
    full = table(True, True)
    single = table(True, False)
    # Both summands have a nonzero high-high piece which cancels in the sum.
    other = [a ^ b for a, b in zip(full, single)]
    assert project(full, 3) == project(other, 3) != 0
    assert transform(full)[63] == transform(other)[63] != 0
    assert transform(single)[63] == 0
    print("filter ranks, two selectors:", test(full, 4),
          "after cancellation:", test(single, 2),
          "identity:", test(truth, 0))


def alternating_ranks():
    # Three independent interior tables, cheap side alternates U,V,U.
    # The opposite side may use the argument in an arbitrary joint table.
    rng = Random(2712)
    n, b, a = 7, 19, 2
    peak = 0
    for _ in range(96):
        cheap = [[rng.getrandbits(a) for _ in range(n)] for _ in range(3)]
        rows = [[[rng.getrandbits(b) for _ in range(n)] for _ in range(a)]
                for _ in range(a)]
        cols = [[[rng.getrandbits(b) for _ in range(n)] for _ in range(n)]
                for _ in range(a)]
        weights = [[rng.randrange(2) for _ in range(n)] for _ in range(3)]
        result = [0] * b
        for i, j, k in product(range(n), repeat=3):
            if not (weights[0][i] and weights[1][j] and weights[2][k]):
                continue
            u = parity(rows[x][z][j] for x, z in product(range(a), repeat=2)
                       if cheap[0][i] >> x & 1 and cheap[2][k] >> z & 1)
            v = parity(cols[y][i][k] for y in range(a) if cheap[1][j] >> y & 1)
            for p in range(b):
                if u >> p & 1:
                    result[p] ^= v
        assert rank(result) <= a**3
        peak = max(peak, rank(result))
    assert peak == a**3 < b
    print("96 alternating-side tests, maximum observed rank:", peak)


def completion():
    # Two tables of three bits. At D=3 the only off-promise squarefree
    # supports of size <=3 are the two full triples by themselves.
    def target(x, y):
        return (x & y).bit_count() % 2

    def masked(f, x, y):
        return parity(f(i, j) for i, j in product((0, x), (0, y)))

    for a, b in product((0, 1), repeat=2):
        def trial(x, y):
            return target(x, y) ^ (a & (x == 7)) ^ (b & (y == 7))

        for x, y in product(range(8), repeat=2):
            assert masked(trial, x, y) == target(x, y)

    # The same mask can fail when h=k=2.
    def extra(x, y):
        return target(x, y) ^ ((x == 7) & (y & 1))

    assert all(extra(x, y) == target(x, y) for x, y in product(range(7), repeat=2))
    assert masked(extra, 7, 1) != target(7, 1)
    print("whole-table masks: 256 checks at h=1 and failure at h=k=2")


if __name__ == "__main__":
    position()
    geometry()
    projections()
    alternating_ranks()
    completion()
