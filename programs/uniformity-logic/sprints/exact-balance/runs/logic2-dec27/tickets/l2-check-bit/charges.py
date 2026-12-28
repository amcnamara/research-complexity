"""Integer boundary and unary length checks, with no machine execution."""

from math import lcm


def exponent(x, u, v):
    power = x**(v+u)
    b = (power.bit_length()-1)//v
    assert (1 << (v*b)) <= power < (1 << (v*(b+1)))
    return b


def jumps():
    exact = changes = 0
    for u, v in ((1, 4), (1, 3), (2, 5), (3, 2), (7, 3)):
        for slope, offset in ((1, 0), (4, 1)):
            for j in range(12, 205):
                # First integer R whose power crosses the j-th dyadic tick.
                lo, hi = 0, 1 << j
                pivot = 1 << (v*j)
                while hi > lo+1:
                    mid = (hi+lo)//2
                    if (slope*mid+offset)**(v+u) < pivot:
                        lo = mid
                    else:
                        hi = mid
                x = slope*hi+offset
                if lo == 0:
                    continue
                assert exponent(x-slope, u, v) < j <= exponent(x, u, v)
                exact += x**(v+u) == pivot
                changes += 1
    return changes, exact


def loader():
    # Distance arithmetic for one addressed bit. No table is constructed.
    tests = 0
    for b in range(1, 9):
        for z in range(1 << b):
            dist = [(z ^ y).bit_count() for y in range(1 << b)]
            assert dist.count(0) == 1
            for shift in range(b):
                marks = [((y >> shift) ^ y.bit_count()) % 2 for y in range(1 << b)]
                for guess in (0, 1):
                    moved = [h-(guess != bit) for h, bit in zip(dist, marks)]
                    assert (min(moved) >= 0) == (guess == marks[z])
                    if min(moved) >= 0:
                        assert [h+(guess != bit) for h, bit in zip(moved, marks)] == dist
                    tests += 1
            for shift in reversed(range(b)):
                dist = [h-(((z ^ y) >> shift) & 1) for y, h in enumerate(dist)]
                assert min(dist) >= 0
            assert max(dist) == 0
    return tests


def charged():
    tests = cap = seed = 0
    for v, w in ((12, 3), (16, 4), (20, 5)):
        # epsilon = 1/v and eta = 1/w for illustrative arithmetic only.
        # A one-row source with t tapes has exactly 5t+13 unary bits.
        for t in (1, 2, 4, 10, 20, 40, 80):
            k = 5*t+13
            for off in (-1, 0, 1):
                R = (1 << (v*k))+off
                r, L = R-1, 4*R
                assert ((1 << (k*v)) <= R) == (off >= 0)
                cap += off == 0
                q = 4 << (((R-1).bit_length()+v-1)//v)
                assert (4**v)*R <= q**v < (8**v)*R
                M = 2*q*q
                assert 2*r+M-1 <= L < M*r
                seed += 1
                T = 1 << exponent(L+1, 1, w)
                for a in (0, exponent(R, 1, v)):
                    H = 1 << a
                    assert H**v <= R**(v+1)
                    if a:
                        assert (2*H)**v > R**(v+1)
                    assert [j <= H for j in (0, H, H+1)] == [True, True, False]
                    # Polynomial headroom before log factors and hidden constants.
                    d = lcm(v, w)
                    work = (M+1)*(R+H)
                    assert work**d * R**(d//w-3*(d//v)) <= (516*T)**d
                    for i in (1, q//2, q-1):
                        lengths = (k, max(1, a.bit_length()), q.bit_length(), i.bit_length())
                        m = sum(2*x+1 for x in lengths)
                        b = 1
                        while b*(1 << b) < 2*m+1:
                            b += 1
                        assert b*(1 << b) <= 4*(2*m+1)
                        assert b*b+b*(1 << b) <= 8*(2*m+1)
                        tests += 1
    return tests, cap, seed


if __name__ == "__main__":
    print("Deadline crossings and exact hits", jumps())
    print("Position and restoration cases", loader())
    print("Payload charges, exact length caps, seed comparisons", charged())
