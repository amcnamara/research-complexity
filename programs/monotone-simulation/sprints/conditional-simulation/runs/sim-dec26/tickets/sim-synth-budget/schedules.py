"""Exact length, selector and size-degree controls. No circuit searches."""

from fractions import Fraction
from math import comb, isqrt

from counts import ceil_log, threshold


def root(n):
    return isqrt(n // 8)


def edges(v):
    return comb(v, 2)


def least_order(n):
    v = (1 + isqrt(1 + 8 * n)) // 2
    return v + int(edges(v) < n)


def length_tests():
    for v in range(1, 4097):
        assert edges(4*v) < 8*v*v < edges(4*v+1)
        assert edges(4*v+4) < 8*(v+1)**2 <= edges(4*v+5)
        assert all(root(edges(4*v+j)) == v for j in range(1, 5))


def extremal(i, high):
    z = 1 << i
    target = (1 << (2*z-5)) if high else (1 << (z+1))
    sign = 1 if high else -1
    v = least_order(target + sign * (target // z))
    n, q = edges(4*v+1), edges(v)
    assert root(n) == v
    r = 2*z - 5 if high else z
    assert q.bit_length() == r+1 and n.bit_length() == r+5
    assert threshold(n) == threshold(q)+4
    # Normalize with floor(log n), asymptotically equivalent to log n.
    return tuple(Fraction((1 << threshold(a)) * (r+4), n) for a in (n, q))


def check_schedules():
    for i in range(5, 11):
        lo = extremal(i, False)
        hi = extremal(i, True)
        assert lo[0] == 16*lo[1] and hi[0] == 16*hi[1]
        assert lo[0] < 1 < hi[0] and lo[1] < Fraction(1, 16) < hi[1]
        print(f"i={i}  low HC,K3={tuple(round(float(x), 6) for x in lo)}"
              f"  high HC,K3={tuple(round(float(x), 6) for x in hi)}")


def compare():
    # Different test offsets deliberately hit powers of two and both neighbours.
    for seed_constant in (1, 3, 5):
        for e in range(1, 70):
            cap = 2048 * seed_constant * (e+1)
            loss = ceil_log(cap)
            for t in range(loss-1, loss+2):
                assert (t < loss) == ((1 << t) < cap)
    # Compare raw and truncated charges just at the exact width threshold.
    for v in range(256, 2049):
        n, q = edges(4*v+1), edges(v)
        a = edges((4*v+2) // 2)
        for length, p in ((q, n), (n, n), (n, n-a+1)):
            for t in (0, 2, 8):
                budget = threshold(length) - t
                slots = 1 << budget
                need = (p + slots - 1) // slots
                for d in (need - 1, need):
                    assert d > 0
                    cost = ceil_log((p+d-1)//d)
                    assert (cost <= budget) == (d == need)
    # Same total ordinary mass, two different outcomes at a cutoff of 8.
    # Four singletons and sixteen ordinary positions with width four.
    clustered, split = [16], [1, 1, 1, 1, 12]
    assert sum(clustered) == sum(split)
    assert [4 + sum((r+3)//4 for r in profile)
            for profile in (clustered, split)] == [8, 11]


if __name__ == "__main__":
    length_tests()
    check_schedules()
    compare()
