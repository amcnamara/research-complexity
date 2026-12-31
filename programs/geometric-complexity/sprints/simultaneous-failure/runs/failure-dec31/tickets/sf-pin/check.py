"""Exact finite checks of the pinning obstruction, with no external packages."""

from itertools import combinations, permutations, product
from math import comb


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def faces():
    # Square pyramid with a nonsimple apex, and one unbounded hidden ray.
    # The upper rows x+z, -x+z, y+z, -y+z have bound 1, and -z has bound 0.
    # The sixth row bounds the negative of the hidden coordinate by 0.
    # Each vertex has that last row tight, as well as an x row and a y row.
    m = 4096
    d = [2**i for i in range(6)]
    basis_sets = set()
    points = set()
    for r in permutations(range(1, 7)):
        a, b, c, e, f, _ = (int(i < 4) * m**2 + m * d[i] - r[i] for i in range(6))
        # Distinct upper caps. The smaller one was tied with the other at t=0.
        assert 0 < a + b < c + e and -2 * f < 0
        bases = set()
        # Store twice each coordinate in units of 1/m^2.
        for z in (-2 * f, a + b):
            for x, y in product((2 * a - z, z - 2 * b), (2 * c - z, z - 2 * e)):
                readings = (x + z, -x + z, y + z, -y + z, -z)
                gaps = [2 * g - v for g, v in zip((a, b, c, e, f), readings, strict=True)]
                assert min(gaps) == 0
                active = tuple(i for i, s in enumerate(gaps) if s == 0)
                assert len(active) == 3
                bases.add(active)
                points.add((x, y, z))
        assert len(bases) == 6
        basis_sets.add(frozenset(bases))
    assert len(basis_sets) == 1
    base = [(x, y, 0) for x, y in product((-1, 1), repeat=2)]
    old = base + [(0, 0, 1)]
    prices = list(product(range(-2, 3), repeat=3))
    # A base face, projection to its first two coordinates and prices lifted
    # by a very large common component. Include ties, positive multiples and 0.
    prices.extend((u, v, -10**30) for u, v in product(range(-2, 3), repeat=2))

    def argmax(vertices, w):
        values = {v: dot(v, w) for v in vertices}
        optimum = max(values.values())
        return {v for v in values if values[v] == optimum}

    original = [argmax(old, w) for w in prices]
    perturbed = [argmax(points, w) for w in prices]
    crossing = nested = 0
    for i, j in combinations(range(len(prices)), 2):
        if original[i] <= original[j] or original[j] <= original[i]:
            nested += 1
        else:
            crossing += 1
            assert perturbed[i].isdisjoint(perturbed[j])
            # Any two distinct old vertices with opposite unit losses
            # force joint loss at least 1 in scaled integer output units.
            u, v = prices[i], prices[j]
            a, b = next(iter(perturbed[i])), next(iter(perturbed[j]))
            joint = max(dot(p, tuple(x + y for x, y in zip(u, v))) for p in points)
            assert dot(a, u) + dot(b, v) - joint >= 1
    print("Pyramid:", len(points), "outputs,", nested, "nested,", crossing, "crossed tests")


def rows():
    count = fractional = 0
    for k in range(2, 10):
        layer = [a for a in range(1, 1 << k) if a.bit_count() == k // 2]
        assert len(layer) == comb(k, k // 2)
        for a, b in combinations(range(1, 1 << k), 2):
            if not (a & ~b and b & ~a):
                continue
            i = (a & ~b) & -(a & ~b)
            j = (b & ~a) & -(b & ~a)
            assert (i & a) == i and not (i & b)
            assert (j & b) == j and not (j & a)
            assert ((i | j) & a).bit_count() == ((i | j) & b).bit_count() == 1
            # Mix each singleton with a common zero-loss origin with weight 1/5.
            # Two columns with that mixture still have crossed gaps at scale 1/5.
            for x, row, other in ((i, a, b), (j, b, a)):
                assert (1 - (x & row).bit_count()) ** 2 == 0
                assert (1 - (x & other).bit_count()) ** 2 == 1
                fractional += 1
            count += 1
    print("Panels:", count, "incomparable pairs,", fractional, "singleton checks")


if __name__ == "__main__":
    faces()
    rows()
