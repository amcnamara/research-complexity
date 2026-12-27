"""Enumerate the connected slope distribution and the splice equations exactly."""
from collections import Counter
from fractions import Fraction
from itertools import combinations


def subsets(mask):
    universe = mask
    while True:
        yield mask
        if not mask:
            return
        mask = (mask - 1) & universe


def index(mask):
    return [j for j in range(mask.bit_length()) if (mask >> j) & 1]


def parity(x):
    return x.bit_count() & 1


def run(n, edges):
    m = len(edges)
    full = (1 << m) - 1
    top = (1 << n) - 1
    stars = [sum(1 << j for j, e in enumerate(edges) if v in e) for v in range(n)]
    cuts = {s: sum(1 << j for j, (a, b) in enumerate(edges)
                   if ((s >> a) ^ (s >> b)) & 1) for s in range(1, 1 << (n - 1))}
    trees = [t for t in range(full + 1) if t.bit_count() == n - 1
             and all(t & c for c in cuts.values())]
    bridges = full
    counts = Counter()
    for t in trees:
        bridges &= t
        for q in subsets(full ^ t):
            counts[q | t] += 1
    total = sum(counts.values())
    assert total == len(trees) * (1 << (m - n + 1))
    alpha = min(Fraction(c.bit_count(), min(s.bit_count(), n - s.bit_count()))
                for s, c in cuts.items())
    rho = 1 / (1 + alpha ** 2 / (16 * max(w.bit_count() for w in stars)))
    free = full ^ bridges
    # Use the exact maximum marginal as a stronger check of joint inclusion.
    actual = max(Fraction(sum((t >> j) & 1 for t in trees), len(trees))
                 for j in index(free))
    assert actual <= rho < 1
    factor = (1 + actual) / 2
    for q in subsets(free):
        freq = sum((t & q) == q for t in trees)
        assert freq <= len(trees) * actual ** q.bit_count()
        moment = sum(1 << (t & q).bit_count() for t in trees)
        assert Fraction(moment, len(trees) << q.bit_count()) <= factor ** q.bit_count()

    inc = [sum(parity(star & x) << i for i, star in enumerate(stars))
           for x in range(full + 1)]
    equations = tests = asymmetric = 0
    for s, c in cuts.items():
        for d in counts:
            # Every odd charge pattern and every difference is tested.
            # For fixed difference the attainable right sides are exactly the
            # incidences of all base addresses XOR its correction on shore two.
            left = {inc[x & d] for x in range(full + 1)}
            for delta in range(full + 1):
                shift = inc[d & delta] & (top ^ s)
                if parity(delta & c & d):
                    assert all((r ^ shift) in left for r in range(top + 1) if parity(r))
                else:
                    assert all((r ^ shift) not in left for r in range(top + 1) if parity(r))
                equations += 1
        # All coordinate pivot sets with arbitrary fixed right sides.
        # Also try a triangular family of affine systems.
        for q in subsets(c & free):
            piv = index(q)
            other = c & ~q
            for triangular in (False, True):
                forms = [(1 << j) ^ (other if triangular else 0) for j in piv]
                mass = Counter()
                for d, weight in counts.items():
                    rhs = tuple(parity(d & a) for a in forms)
                    mass[rhs] += weight
                assert max(mass.values()) <= total * factor ** len(piv)
                tests += 1
        if c.bit_count() >= 2:
            # Equality of [crossing string = 0] has two accepting rectangles.
            xs = list(subsets(c))
            assert all(any((x == 0) != ((x ^ delta) == 0) for x in xs)
                       for delta in xs if delta)
            asymmetric += 1
    print(n, "vertices", len(trees), "trees", len(counts), "connected slopes",
          bridges.bit_count(), "bridges", equations, "splice checks",
          tests, "pivot tests", asymmetric, "asymmetry checks")


if __name__ == "__main__":
    run(4, tuple(combinations(range(4), 2)))
    run(5, ((0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2), (1, 4)))
    run(5, tuple(combinations(range(4), 2)) + ((3, 4),))
