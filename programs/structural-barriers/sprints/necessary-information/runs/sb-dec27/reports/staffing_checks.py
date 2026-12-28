"""Reproduce the two exact checks in the 02:20 UTC staffing record."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import factorial


def spans(x, y):
    """Two vectors in the binary plane, coded by 0, 1, 2 and 3."""
    return bool(x and y and x != y)


def redraw_probability(common):
    """Average the sixth power after conditioning on the common vectors."""
    rows = range(4)
    total = Fraction(0)
    for prefix in product(rows, repeat=common):
        ways = sum(spans(*(prefix + rest))
                   for rest in product(rows, repeat=2 - common))
        total += Fraction(ways, 4 ** (2 - common)) ** 6
    return total / 4**common


def receiver_check():
    pairs = tuple(combinations(range(4), 2))
    arrays = tuple(product(range(4), repeat=4))
    fixed = Fraction(sum(all(spans(row[i], row[j]) for i, j in pairs)
                         for row in arrays), len(arrays))
    assert fixed == 0 < redraw_probability(0) == Fraction(729, 262144)

    # Condition on the original four vectors. All six masks are independent.
    successes = sum(sum(spans(row[i], row[j]) for i, j in pairs) ** 6
                    for row in arrays)
    actual = Fraction(successes, len(arrays) * len(pairs)**6)
    # For the redraw only the intersection size matters.
    masks = tuple(map(frozenset, pairs))
    sizes = Counter(len(frozenset.intersection(*draws))
                    for draws in product(masks, repeat=6))
    assert sizes == {0: 43746, 1: 2904, 2: 6}
    redraw = sum(Fraction(freq, len(masks)**6) * redraw_probability(k)
                 for k, freq in sizes.items())
    assert actual - redraw == Fraction(12049685, 226492416)
    print("fixed", fixed, redraw_probability(0))
    print("averaged", actual, redraw, "advantage", actual - redraw)


def records(half, crossings):
    """Choose inside endpoints, inject outside partners, pair the rest."""
    left = half - crossings
    assert left >= 0 and left % 2 == 0
    return factorial(half)**2 // (factorial(crossings) * factorial(left)
                                 * 2**(left // 2) * factorial(left // 2))


def budget_check():
    for n in range(8, 2049, 8):
        half = n // 2
        bits = 2 * ((n ** (n // 8)).bit_length() - 1)
        count = sum(records(half, g) for g in (0, 2))
        late = bits - half
        assert (count <= 1 << late) == (n >= 176)
        if n in (168, 176):
            print(n, "available", late, "required", (count - 1).bit_length())
    print("checked 256 sizes")


if __name__ == "__main__":
    receiver_check()
    budget_check()
