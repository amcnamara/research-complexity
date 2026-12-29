"""Finite exact tests of the sign projections in projection.md."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial


def subsets(pool):
    for degree in range(len(pool) + 1):
        for part in combinations(sorted(pool), degree):
            yield frozenset(part)


def sign(indices, negatives):
    return (-1) ** len(indices & negatives)


def paired_moment(n, order):
    return sum(comb(n, a) * (n - 2 * a) ** order
               for a in range(n + 1)) // 2**n


def projection_tests():
    # The characteristic function at cos=3/5, sin=4/5, scaled by 5^n.
    count = 0
    for n in range(1, 8):
        universe = frozenset(range(n))
        supports = list(subsets(universe))
        for retained in range(n + 1):
            shared = frozenset(range(retained))
            private = universe - shared
            for degree in range(n + 1):
                parts = [a for a in supports if len(a) == degree]
                keep = [a for a in parts if a <= shared]
                values = []
                for neg in subsets(shared):
                    conditional = sum(
                        sum(sign(a, neg | other) for a in parts)
                        for other in subsets(private)
                    )
                    value = sum(sign(a, neg) for a in keep)
                    assert conditional == 2**len(private) * value
                    values.append(value)
                    count += 1
                assert sum(x*x for x in values) == 2**retained * len(keep)
                assert len(keep) * n**degree <= len(parts) * retained**degree
        for neg in supports:
            expansion = sum(sign(a, neg) * 3**(n-len(a)) * (4j)**len(a)
                            for a in supports)
            assert expansion == (3+4j)**(n-len(neg)) * (3-4j)**len(neg)
        for b in range(1, 7):
            assert paired_moment(n, 2*b) <= n**b * factorial(2*b) // (
                2**b * factorial(b))
    return count


def covariance_tests():
    count = 0
    for a, b in product(range(1, 6), repeat=2):
        for overlap in range(min(a, b) + 1):
            left = frozenset(range(a))
            right = frozenset(range(a - overlap, a - overlap + b))
            for r in range(1, min(a, b) + 1):
                terms = [list(combinations(sorted(s), r)) for s in (left, right)]
                supports = [[frozenset(t) for t in ts] for ts in terms]
                cross = 0
                for neg in subsets(left | right):
                    x, y = [sum(sign(t, neg) for t in ts) for ts in supports]
                    cross += x * y
                assert cross == 2**len(left | right) * comb(overlap, r)
                squared = Fraction(comb(overlap, r)**2, comb(a, r)*comb(b, r))
                assert squared <= Fraction(overlap**2, a*b)**r
                count += 1
    return count


if __name__ == "__main__":
    print("conditional projections", projection_tests())
    print("cross moments", covariance_tests())
