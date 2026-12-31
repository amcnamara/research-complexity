"""Finite checks of the two layer maps and the balanced hinge probabilities."""

from fractions import Fraction
from itertools import combinations
from math import comb, factorial


def orbit_size(n, overlap):
    """Sizes of the four membership classes and their permutation orbit."""
    half = n // 2
    sizes = (overlap, half - overlap, half - overlap, overlap)
    stabilizer = 1
    for size in sizes:
        stabilizer *= factorial(size)
    return factorial(n) // stabilizer


def check_transfer(r, t):
    n = 4 * r
    m = n // (8 * t)
    N = 4 * m - 1
    # Only the small input layer is enumerated. The common permutation
    # is accounted for by its full orbit on balanced pairs.
    first = N * t
    private_total = 2 * r - m * t
    words = list(combinations(range(N), m))
    blocks = [frozenset(i * t + a for i in word for a in range(t))
              for word in words]
    universe = set(range(n))
    checks = 0
    for reverse in (False, True):
        common = r if reverse else r - t
        left = set(range(first, first + private_total))
        right = set(range(first, first + common)) | set(
            range(first + private_total, first + 2 * private_total - common))
        assert left | right <= universe
        for x in blocks:
            a = left | x
            for y in blocks:
                j = len(x & y) // t
                if j > 1:
                    continue
                b = right | y
                if reverse:
                    b = universe - b
                target = r - j * t if reverse else r - t + j * t
                assert len(a) == len(b) == 2 * r and len(a & b) == target
                assert orbit_size(n, target) == (
                    comb(n, 2 * r) * comb(2 * r, target) ** 2)
                checks += 1
    return checks


def check_hinge(r):
    # Up to permutation the two positions are in one half or different
    # halves. Condition on selecting exactly r positions in each half.
    choices = list(combinations(range(2 * r), r))
    for same_half in (False, True):
        values = [(int(0 in a), int(1 in a if same_half else 0 in b))
                  for a in choices for b in choices]
        mean = lambda f: Fraction(sum(f(i, j) for i, j in values), len(values))
        assert mean(lambda i, j: i) == mean(lambda i, j: j) == Fraction(1, 2)
        assert mean(lambda i, j: max(2*i, j)) - 1 >= Fraction(1, 4)
    return 2 * len(choices)**2


if __name__ == "__main__":
    count = sum(check_transfer(2 * m * t + extra, t)
                for m in (1, 2, 3) for t in (1, 2, 3) for extra in (0, 1))
    print(f"{count} layer transfers")
    print(f"{sum(check_hinge(r) for r in range(2, 6))} balanced hinge rows")
