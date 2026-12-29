"""Finite structural checks for fall.md. No instance search or circuit synthesis."""
from fractions import Fraction
from itertools import product


def parity():
    count = 0
    for q in range(2, 5):
        for degree in (2, 3):
            for columns in product(range(1 << q), repeat=degree):
                weights = [s.bit_count() for s in columns]
                even, odd = 1, 0
                for w in weights:
                    even, odd = even * (q - w) + odd * w, odd * (q - w) + even * w
                assert even + odd == q**degree
                assert all(n == 0 or n >= q ** (degree - 1) for n in (even, odd))
                count += 1
    return count


def clamp():
    # A 2-socket cycle with parallel edges for a local check.
    # Test empty rows and pairs contained in complementary parity lists.
    count = 0
    for e in (17, 34, 68, 136):
        for f in range(256):
            if (f & (f >> 4)) & 15:
                continue
            for pins in range(256):
                if (e ^ f) & pins:
                    continue
                if f & 15 == 0:
                    enlarged = 240
                elif f >> 4 == 0:
                    enlarged = 15
                else:
                    # The six nonconstant binary affine half-spaces on two
                    # labels give the only nonempty complementary parity lists.
                    low, high = f & 15, f >> 4
                    masks = (3, 5, 6, 9, 10, 12)
                    option = next((m for m in masks if not (low & ~m or high & m)), None)
                    if option is None:
                        continue
                    enlarged = option | ((15 ^ option) << 4)
                g = enlarged & ~(pins & ~e)
                assert f & g == f and not (g & (g >> 4) & 15)
                assert not ((g ^ e) & pins)
                assert g.bit_count() >= 4 - pins.bit_count()
                count += 1
    return count


def price():
    # Worst offset changes and extremal suffix digits.
    count = 0
    for divisor, width, bound in product(range(1, 9), range(1, 9), range(8)):
        for ty, ux in product(range(3 * divisor), range(2 * width)):
            uy = ux + bound
            tx = ty + (bound + 2 * width) * divisor
            x = ((ux + tx // divisor) // width) * width
            y = (1 + (uy + ty // divisor) // width) * width + width - 1
            assert y < x
            count += 1
    a = 2**24
    slack = Fraction(1, 16 * 8192) - Fraction(1, 16 * 8400) - Fraction(1, a)
    assert slack > 0 and (1 << 32784) > 100 * a
    return count, slack


if __name__ == "__main__":
    print("parity tables", parity())
    print("pinned extensions", clamp())
    cases, room = price()
    print("floor cases", cases, "capacity slack per port", room)
