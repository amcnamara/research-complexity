"""Exact finite control for one conditional-expectation step in setup.md."""

from fractions import Fraction
from itertools import product

J, R = 4, 3
edges = list(product(range(2), repeat=2))


def coefficient_count(favorable, threshold):
    """Number of assignments producing at least threshold successes."""
    coeffs = [1]
    for z in favorable:
        new = [0] * (1 + len(coeffs))
        for i, c in enumerate(coeffs):
            new[i] += (J - z) * c
            new[i + 1] += z * c
        coeffs = new
    assert sum(coeffs) == J ** len(favorable)
    return sum(coeffs[threshold:])


def tests():
    # Old value 2, b=k=1 and a=2. An additional parent needs both children
    # of cost zero. On this square T=4 requires all four edges. Missing
    # zero-cost labels cannot cause the event. Higher fees are immaterial.
    for left in product(range(R), repeat=2):
        for right in product(range(R + J), repeat=2):
            yield tuple(right[v] - left[u] for u, v in edges)


def expectation(prefix):
    numerator = 0
    for differences in tests():
        z = [J * int(prefix[i] == diff) if i < len(prefix)
             else int(0 <= diff < J) for i, diff in enumerate(differences)]
        numerator += coefficient_count(z, 4)
    return Fraction(numerator, J ** len(edges))


def all_prefixes():
    exact = {}
    # Independently enumerate digits at the left and test agreement at the
    # right, without the polynomial product or the test generator.
    for shift in product(range(J), repeat=4):
        failures = sum(x + shift[0] == y + shift[2] and x + shift[1] == y + shift[3]
                       for x, y in product(range(R), repeat=2))
        exact[shift] = Fraction(failures)
    for length in reversed(range(4)):
        for prefix in product(range(J), repeat=length):
            exact[prefix] = sum(exact[prefix + (s,)] for s in range(J)) / J
    for prefix in exact:
        assert exact[prefix] == expectation(prefix)
    assert 0 < exact[()] < 1
    prefix = ()
    scores = [str(exact[prefix])]
    for _ in edges:
        prefix += (min(range(J), key=lambda s: expectation(prefix + (s,))),)
        assert exact[prefix] <= exact[prefix[:-1]]
        scores.append(str(exact[prefix]))
    assert exact[prefix] == 0 and exact[(0,) * len(edges)] > 0
    print("prefixes, shifts, expectations", len(exact), prefix, scores)


def unequal():
    # Check all thresholds, including zero and one past the total, for
    # three indicators with different numbers of favorable digits.
    count = 0
    for z in product(range(J + 1), repeat=3):
        for threshold in range(5):
            brute = sum(sum(a < b for a, b in zip(digits, z)) >= threshold
                        for digits in product(range(J), repeat=3))
            assert coefficient_count(z, threshold) == brute
            count += 1
    print("unequal-probability tests", count)


if __name__ == "__main__":
    all_prefixes()
    unequal()
