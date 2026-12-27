"""Finite algebra checks for reserve.md. Run with Python 3.10 or later."""
from math import comb


def coefficients(values):
    """Boolean subset inversion in characteristic two."""
    out = values[:]
    step = 1
    while step < len(out):
        for x in range(len(out)):
            if x & step:
                out[x] ^= out[x ^ step]
        step *= 2
    return [x for x, v in enumerate(out) if v]


def verify():
    parity = direct = inversion = 0
    for t in range(1, 8):
        a = (1 << t) - 1
        for j in range(a + 1):
            for s in range(4 * (a + 1)):
                c = s % (a + 1)
                sign = comb(a - j, c) % 2
                assert sign == int(s & j == 0)
                if s <= a:
                    assert sign == comb(a - s, j) % 2
                parity += 1
            for n in range(1, 13):
                values = [comb(a - j, x.bit_count() % (a + 1)) % 2
                          for x in range(1 << n)]
                # Check even the intermediate coefficients, via digit expansion.
                support = coefficients(values)
                assert support == [x for x in range(1 << n)
                                   if x.bit_count() & j == x.bit_count()]
                assert max(x.bit_count() for x in support) <= j
                inversion += 1
        if a <= 7:
            for prescribed in range(1 << a):
                for c in range(a + 1):
                    count = sum(1 for y in range(1 << a)
                                if y.bit_count() == a - c
                                and y & prescribed == prescribed)
                    assert count == comb(a - prescribed.bit_count(), c)
                    direct += 1
    # A deterministic initial segment can raise degree on the legal slice.
    # First reserve bit for a=3, on three true bits.
    initial = [int(x.bit_count() < 3) for x in range(8)]
    assert coefficients(initial) == [0, 7]
    # Even reserve size 2, omitting one position loses the constant.
    assert comb(2, 1) % 2 == 0
    print(f"{parity} parity cases, {direct} enumerated counts, "
          f"{inversion} full inversions, 2 adverse controls")


if __name__ == "__main__":
    verify()
