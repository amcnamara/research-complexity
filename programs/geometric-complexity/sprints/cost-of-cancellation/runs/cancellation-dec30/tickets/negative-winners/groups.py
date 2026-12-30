"""Exact replay of the disjoint group pairs in (14), with zero-based bit indices."""

from itertools import combinations, product
from math import comb

from check import determinant


def group_directions(g, r):
    """First coordinate is the price index for one endpoint of a pair."""
    assert r == 3
    result = {}
    for i, j in combinations(range(g), 2):
        result[i, j] = tuple(
            {(r*i + z, r*j + col): value for z, value in enumerate((8, -6, 1))}
            for col in range(2)
        )
    return result


def tiny_shadow(m):
    out = []
    for bits in product(range(2), repeat=m):
        z = 0
        for i, bit in enumerate(bits):
            if bit:
                z = 4**i - z
        out.append(z)
    assert len(set(out)) == 2**m
    return out


def main():
    g, r, m = 5, 3, 4
    n = g*r
    blocks = group_directions(g, r)
    pairs = list(combinations(range(n), 2))
    used = set()
    for directions in blocks.values():
        for v in directions:
            assert used.isdisjoint(v)
            used.update(v)
            # The three quadratic price features. Singles are absent.
            assert sum(a * 2**(i+j) for (i, j), a in v.items()) == 0
            assert sum(a * 4**(i+j) for (i, j), a in v.items()) == 0
            assert sum(a * (4**i*2**j + 2**i*4**j) for (i, j), a in v.items()) == 0
    # Label n represents the cut root. Include triples not containing it.
    surviving = []
    for fixed in combinations(range(n+1), 3):
        kept = 0
        for (i, j), directions in blocks.items():
            if {i, j}.isdisjoint(index // r for index in fixed):
                assert all(set(edge).isdisjoint(fixed) for v in directions for edge in v)
                kept += 1
        surviving.append(kept)
    assert min(surviving) == comb(g-3, 2)

    # The local shadow parameters are integers in units of 1/L.
    values = tiny_shadow(m)
    L = 4**(m-1)
    first, second = 0, r
    x = tuple(int(i == first or (i != second and i % 3 == 2)) for i in range(n))
    y = tuple(int(i == second or (i != first and i % 4 == 1)) for i in range(n))

    def label(z):
        return sum(2**i * t for i, t in enumerate(z)), sum(4**i * t for i, t in enumerate(z))

    # This is the two-selector penalty, with the two selector labels omitted
    # from both Hamming sums.
    def join(z):
        def distance(w):
            return sum(z[i] != w[i] for i in range(n) if i not in (first, second))
        return -z[first]*z[second] - z[first]*distance(x) - z[second]*distance(y)

    zero = (0,) * n
    linear = [join(tuple(int(i == j) for i in range(n))) - join(zero) for j in range(n)]
    q = {edge: join(tuple(int(i in edge) for i in range(n))) - join(zero)
         - linear[edge[0]] - linear[edge[1]] for edge in pairs}
    kept = []
    for index, directions in blocks.items():
        if set(index).isdisjoint((0, 1)):
            assert all(sum(a*q[edge] for edge, a in v.items()) == 0 for v in directions)
            kept.append(index)
    assert len(kept) == comb(g-2, 2)

    # Use a different parabola point on every block. Since the supports
    # are disjoint we can set the score on its two directions by two pivots.
    correction = {}
    for t, (v, u) in zip(values[:len(blocks)], blocks.values(), strict=True):
        correction[max(v)] = 2*t
        correction[max(u)] = -L
        assert all(2*t*t - t*t > 2*t*z - z*z for z in values if z != t)
        assert sum(correction.get(edge, 0)*a for edge, a in v.items()) == 2*t
        assert sum(correction.get(edge, 0)*a for edge, a in u.items()) == -L

    def read(z):
        return sum(a*z[i]*z[j] for (i, j), a in correction.items())

    gap = read(x) - read(y)
    assert x[first] - y[first] == 1
    scale = 1 + abs(gap) + sum(map(abs, correction.values()))
    p, t = label(x), label(y)
    best = read(y)
    hits = 0
    for z in product(range(2), repeat=n):
        score = read(z) - gap*z[first] - scale * determinant(p, t, label(z))**2
        assert (score == best) == (z in (x, y))
        assert score <= best
        assert join(z) <= 0
        assert (join(z) == 0) == (z in (x, y) or z[first] == z[second] == 0)
        hits += join(z) == 0
    print(f"{len(surviving)} triples, {len(blocks)} independent shadows, "
          f"{len(kept)} untouched at the chosen join, {2**n} target scores, {hits} primary ties")


if __name__ == "__main__":
    main()
