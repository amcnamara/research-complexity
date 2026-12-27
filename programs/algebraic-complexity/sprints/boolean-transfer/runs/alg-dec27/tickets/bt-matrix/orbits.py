"""Finite checks of two-by-two binary matrix orbits. No inputs or evaluator."""

from collections import Counter
from fractions import Fraction
from itertools import product


def mul(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return (a * e ^ b * g, a * f ^ b * h, c * e ^ d * g, c * f ^ d * h)


def add(left, right):
    return tuple(a ^ b for a, b in zip(left, right))


def rank(matrix):
    a, b, c, d = matrix
    if not any(matrix):
        return 0
    return 2 if a * d != b * c else 1


def main():
    mats = tuple(product(range(2), repeat=4))
    units = [a for a in mats if sum(a) == 1]
    invertible = [a for a in mats if rank(a) == 2]
    assert len(invertible) == 6

    # Independently check the number of two-slot maps C -> A C B.
    signatures = Counter(
        tuple(mul(mul(a, c), b) for c in units)
        for a, b in product(mats, repeat=2)
    )
    assert Counter(signatures.values()) == {1: 225, 31: 1}

    # For nonzero Y, exhaust the entire orbit, shifts and boundary vectors.
    minimum = Fraction(1)
    transitions = {}
    for y in mats:
        if not rank(y):
            continue
        orbit = Counter(mul(mul(u, y), v) for u, v in product(invertible, repeat=2))
        assert set(orbit) == {x for x in mats if rank(x) == rank(y)}
        assert len(set(orbit.values())) == 1
        for z in mats:
            minimum = min(minimum, 1 - Fraction(orbit[z], 36))

        frequencies = Counter(rank(add(x, z)) for x, z in product(orbit, repeat=2))
        probabilities = tuple(Fraction(frequencies[r], len(orbit)**2) for r in range(3))
        assert probabilities == transitions.setdefault(rank(y), probabilities)

        a, b, c, d = y
        good = sum((i * a * k ^ i * b * l ^ j * c * k ^ j * d * l)
                   for i, j, k, l in product(range(2), repeat=4))
        assert Fraction(good, 16) == (1 - Fraction(1, 2**rank(y))) / 2

    assert minimum == Fraction(5, 6)
    assert transitions == {
        1: (Fraction(1, 9), Fraction(4, 9), Fraction(4, 9)),
        2: (Fraction(1, 6), Fraction(1, 2), Fraction(1, 3)),
    }
    print(f"two-slot maps = {len(signatures)}, minimum survival = {minimum}")
    for r, probs in sorted(transitions.items()):
        print(f"from rank {r} to ranks (0,1,2):", *(str(p) for p in probs))


if __name__ == "__main__":
    main()
