"""Finite controls of the structural identities, using only synthetic small graphs."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def chebyshev(degree, x):
    a, b = F(1), F(x)
    for _ in range(degree):
        a, b = b, 2*x*b-a
    return a


def cut_values(m, degree):
    return [chebyshev(degree, F(m+1-2*j, m-1))/chebyshev(degree, F(m+1, m-1))
            for j in range(m+1)]


def first_failure():
    # Two-bit vertices, each predecessor record is one truth table on two bits.
    n, m = 4, 2
    maps = list(product(range(n), repeat=n))
    rows = list(product((0, 1), repeat=n))
    kernel = cut_values(m, 5)
    assert kernel[0] == 1 and max(map(abs, kernel[1:])) <= F(1, 120)
    stats = Counter()
    for s in maps:
        path = [0]
        while s[path[-1]] not in path:
            path.append(s[path[-1]])
        closing = s[path[-1]]
        # Each row independently contributes one candidate time or infinity.
        bad = {}
        for j in range(m):
            for row in rows:
                bad[j, row] = next((i for i, u in enumerate(path)
                                    if row[s[u]] != ((u >> j) & 1)), n)
        cuts = sorted(set(bad.values()) - {n})
        assert len(cuts) <= m * len(rows)
        for p in maps:
            times = [bad[j, tuple((u >> j) & 1 for u in p)] for j in range(m)]
            # Reconstruct the two step functions by finite sums on a fixed partition.
            first = min(times)
            exact = int(first < n and path[first] >= 2)
            previous, value = 1, 0
            for cut in cuts:
                current = kernel[sum(v <= cut for v in times)]
                value += (path[cut] >= 2) * (previous - current)
                previous = current
            assert abs(value-exact) <= F(1, 12)
            if p[0] == 0 and s[0] != 0 and p[s[0]] == 0:
                endpoints = [u for u in range(1, n) if (s[p[u]] == u) != (p[s[u]] == u)]
                assert 1 <= first < len(path) and path[first] in endpoints
                colours = {int(u >= 2) for u in endpoints}
                if len(colours) == 1:
                    assert exact in colours
                stats['mixed' if len(colours) > 1 else 'pure'] += 1
                if first == len(path)-1:
                    stats['closure at zero' if closing == 0 else 'closure elsewhere'] += 1
    print("all 65536 two-bit map pairs", dict(stats))
    assert len(stats) == 4 and all(stats.values())
    # Nontrivial degree truncation on a larger scalar count domain.
    large = cut_values(256, 100)
    assert large[0] == 1 and max(map(abs, large[1:])) < F(1, 100000)


def wide():
    # K=2, two banks of four entries, two columns, one binary reduction.
    # Cell starts are 0,9,12. The last value (bit 13) is the colour.
    n = 14
    bank = (1 << 4) | (1 << 8)
    tested = Counter()

    def pred(u):
        return ((u & 511 if u & (1 << 9) else 0)
                | (u & (7 << 9) if u & (1 << 12) else 0))

    for a, b, c, d in product(range(4), repeat=4):
        def succ(u):
            x = ((u >> (1+a)) ^ (u >> (5+b))) & 1
            y = ((u >> (1+c)) ^ (u >> (5+d))) & 1
            z = ((u >> 10) ^ (u >> 11)) & 1
            return (1 | bank | ((u & 1) << 9) | (x << 10) | (y << 11)
                    | (((u >> 9) & 1) << 12) | (z << 13))

        path = [0]
        for _ in range(3):
            path.append(succ(path[-1]))
        assert pred(0) == 0 and len(set(path)) == 4
        assert path[-1] >> 13 == sum(i == 3 for i in (a, b, c, d)) % 2
        assert {(u, succ(u)) for u in range(2**n) if pred(succ(u)) == u} == set(
            zip(path[:-1], path[1:], strict=True))
        tested[path[-1] >> 13] += 1
    print("wide cells, address quadruples by bit", dict(tested))


def flags():
    # One minimal group. Here each bank is compressed to its readout value.
    # The two branch functions on the banks are F(z)=z*i, G(z)=z*j.
    # These include all four possibilities at the initialized banks.
    for i, j in product((0, 1), repeat=2):
        def succ(u):
            _, phase, left, _, payload, a, b = u
            if phase:
                return 1, 0, 0, 1, i & left, payload & (1-a), b
            return 0, 1, 1, 0, i & left, payload & (1-a), b

        def pred(v):
            red, _, _, right, payload, a, b = v
            if red:
                return 0, 1, 1, 0, j & right, a, payload & (1-b)
            return 0, 0, 0, 0, j & right, a, payload & (1-b)

        start = (0,)*7
        mid = (0, 1, 1, 0, 0, 0, 0)
        last = (1, 0, 0, 1, 0, 0, 0)
        expected = {(start, mid)} if i or j else {(start, mid), (mid, last)}
        assert pred(start) == start
        assert {(u, succ(u)) for u in product((0, 1), repeat=7) if pred(succ(u)) == u} == expected
    for size in range(1, 9):
        for payload in range(2**size):
            fixed = [a for a in (0, 1) if a == (bool(payload) and not a)]
            assert fixed == ([] if payload else [0])
    print("four flag graphs, payload groups through size eight")


def product_norm():
    # Direct Walsh transform of the K=3,d=2 readouts (one row per map).
    width = 6
    word = range(2**width)

    def pass_row(x):
        return 1 - ((x & (x >> 1) & 0b010101).bit_count() % 2)

    v = [prod((pass_row(a), pass_row(b))) for a in word for b in word]
    for j in range(2*width):
        for i in range(len(v)):
            k = i ^ (1 << j)
            if i < k:
                v[i], v[k] = v[i]+v[k], v[i]-v[k]
    assert F(sum(map(abs, v)), len(v)) == F(9, 2)**2
    print("product spectral norm", F(sum(map(abs, v)), len(v)))


if __name__ == "__main__":
    first_failure()
    wide()
    flags()
    product_norm()
