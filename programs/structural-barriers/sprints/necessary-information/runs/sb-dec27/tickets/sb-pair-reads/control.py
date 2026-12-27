"""Exact Bayes control on four physical bits. Only standard-library integers."""
from fractions import Fraction
from functools import lru_cache

WORDS = tuple(range(16))
SINGLE = (1, 2, 4, 8)
DISJOINT = SINGLE + (3, 12)
CROSSING = DISJOINT + (5, 6, 9, 10)
# Active positions where the two possible reconstructions differ.
# One representative per orbit under within-pair and whole-pair permutations.
CENTERS = (1, 3, 5, 7, 15)
GAINS = tuple(tuple(c.bit_count() - 2 * (c & x).bit_count() for x in WORDS)
              for c in CENTERS)
WEIGHTS = {a: tuple(3 if (a & x).bit_count() % 2 == 0 else 1 for x in WORDS)
           for a in CROSSING}


def solve(queries, cap):
    """Maximum signed gain over all trees, separately per decoder pair."""
    @lru_cache(maxsize=None)
    def value(weights, remaining):
        if not remaining:
            return tuple(abs(sum(w * g for w, g in zip(weights, gain)))
                         for gain in GAINS)
        best = (0,) * len(CENTERS)
        for a in queries:
            left = value(tuple(w * t for w, t in zip(weights, WEIGHTS[a])),
                         remaining - 1)
            right = value(tuple(w * (4 - t) for w, t in zip(weights, WEIGHTS[a])),
                          remaining - 1)
            best = tuple(max(u, l + r) for u, l, r in zip(best, left, right))
        return best

    gains = value((1,) * 16, cap)
    value.cache_clear()
    return tuple(Fraction(1, 2) - Fraction(v, 8 * 16 * 4**cap) for v in gains)


def check_tilt():
    # Two bits, one parity reply of one, both answers reconstructed as zero.
    # Exponentiate divergences to keep all comparisons rational.
    posterior = [Fraction(a, 8) for a in (1, 3, 3, 1)]
    tilt_mean = sum(p / 2**x.bit_count() for x, p in enumerate(posterior))
    mean_loss = sum(p * x.bit_count() for x, p in enumerate(posterior))
    assert mean_loss == 1
    joint = tilt_mean * 2
    # Each conditional error probability is 1/4 or 3/4 with equal weight.
    # Both bits have the same conditional divergence.
    both = 2 * (1 - Fraction(1, 8)) * (1 - Fraction(3, 8))
    assert (joint, both) == (Fraction(17, 16), Fraction(35, 32))
    assert both > joint and both < joint**2
    print("exp joint, exp sum of conditionals:", joint, both)


if __name__ == "__main__":
    check_tilt()
    expected = {
        4: ((821, 2048), (821, 2048), (821, 2048), (199, 512), (199, 512)),
        6: ((821, 2048), (821, 2048), (821, 2048), (199, 512), (199, 512)),
        10: ((821, 2048), (821, 2048), (821, 2048), (395, 1024), (391, 1024)),
    }
    for queries in (SINGLE, DISJOINT, CROSSING):
        ans = solve(queries, 5)
        assert ans == tuple(Fraction(n, d) for n, d in expected[len(queries)])
        print(len(queries), "queries:", *ans, "minimum", min(ans))
