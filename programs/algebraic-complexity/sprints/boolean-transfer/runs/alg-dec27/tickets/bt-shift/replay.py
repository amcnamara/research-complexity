"""Exact finite checks for parity.md. Python 3.12+, no external packages."""

from fractions import Fraction
from math import comb


def check_rounding():
    # With a = log2(1+z) and b = -2 log2 z, the slope is (4+a+b)/(3a+b).
    z = Fraction(11, 20)
    p, q = 175527, 100000
    assert 2 ** (4 * q) > (1 + z) ** (3 * p - q) * (1 / z) ** (2 * (p - q))
    # The total subtracted term (8+a+b)/(3a+b) is less than three.
    assert 2**8 < (1 + z) ** 8 * (1 / z) ** 4


def vertex_bound(r, d):
    dimension = r - d - 1
    return comb(r - (dimension + 1) // 2, d + 1) + comb(
        r - dimension // 2 - 1, d + 1
    )


def first_width(n):
    # Test all possible smaller excesses. The larger excess can equal it.
    for r in range(n + 1, 4 * (n - 2) + 1):
        for d in range((r - n - 1) // 2 + 1):
            if vertex_bound(r, d) >= 2 ** (n - 1):
                return r
    raise AssertionError("No admissible width below the constructed upper bound")


def active_terms(word, n, row):
    # Label (i,a,b) in the proof, taking the least significant bit first.
    prefix = [0]
    for i in range(n):
        prefix.append(prefix[-1] ^ ((word >> i) & 1))
    return {
        (i, prefix[i - 1] ^ int(not row), prefix[i]) for i in range(2, n)
    }


def check_matrix(n):
    x_terms = {}
    y_terms = {}
    for word in range(1 << n):
        odd = word.bit_count() % 2 == 1
        (x_terms if odd else y_terms)[word] = active_terms(word, n, odd)
    assert len(x_terms) == len(y_terms) == 2 ** (n - 1)
    all_terms = {(i, a, b) for i in range(2, n) for a in range(2) for b in range(2)}
    for side in (x_terms, y_terms):
        assert set.union(*side.values()) == all_terms
        # Check midpoint witnesses in both orientations on the complete domains.
        other = y_terms if side is x_terms else x_terms
        for u in side:
            for v in side:
                if u < v:
                    bit = (u ^ v) & -(u ^ v)
                    assert u ^ bit in other and v ^ bit in other
                    assert {u & bit, v & bit} == {0, bit}
    # Integers after multiplying by the reciprocal of the shift.
    for x, left in x_terms.items():
        for y, right in y_terms.items():
            drops = len(left & right)
            distance = (x ^ y).bit_count()
            for denominator in (1, 4, 2 ** (n * n)):
                residual = denominator - 1
                assert 2 * drops * denominator + residual == distance * denominator - 1
    return len(x_terms) * len(y_terms)


if __name__ == "__main__":
    check_rounding()
    assert [first_width(n) for n in range(3, 9)] == [4, 7, 8, 11, 12, 15]
    for n in range(3, 11):
        count = check_matrix(n)
        print(f"N={n}: {count} pairs, 3 shifts, widths "
              f"{first_width(n)} to {4*(n-2)} (unit) or {4*(n-2)+1} (smaller)")
    for n in (16, 32, 64, 100):
        r = first_width(n)
        assert 100000 * (r + 3) > 175527 * n
        print(f"N={n}: first width passing the vertex count is {r}")
