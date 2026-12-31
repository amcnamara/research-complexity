"""Finite checks for the face restriction and cost arithmetic in the launch report."""
from itertools import combinations, product
from fractions import Fraction


def check_faces():
    samples = 0
    for n in range(2, 9):
        # Coordinate symmetry places the selector at 0.
        for d in range(1, n):
            for subset in combinations(range(1, n), d):
                retained = (subset[0], *(j for j in range(1, n) if j not in subset))
                points = set()
                for word in product((0, 1), repeat=n):
                    hits = sum(word[j] for j in subset)
                    if hits != word[0]:
                        continue
                    x = tuple(word[j] for j in retained)
                    points.add(x + tuple(a * b for a, b in combinations(x, 2)))
                assert len(points) == 2 ** (n - d)
                samples += 1
    return samples


def check_cost():
    # A record ratio permits the largest drop at equality of the two ratios.
    samples = 0
    for n in range(2, 81):
        for d in range(1, n):
            ratio = Fraction(n - d, n)
            for extra in (0, 1, 17):
                drop = 1 + extra - ratio ** 3
                assert drop - extra <= Fraction(3 * d, n)
                assert drop - extra == Fraction(d, n) * (1 + ratio + ratio ** 2)
                samples += 1
    return samples


if __name__ == "__main__":
    print(check_faces(), "selector faces and", check_cost(), "cost checks")
