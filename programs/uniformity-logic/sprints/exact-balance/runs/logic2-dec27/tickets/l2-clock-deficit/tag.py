"""Exact arithmetic checks for tags, shell offsets, budgets and forced votes."""
from fractions import Fraction
from itertools import product


def inside(x):
    return x**3 * (1+x) < (1-x)**2


def width(j, eta):
    # xi is an upper approximation to the root. All decisions are integer ones.
    lo, hi = Fraction(1, 2), Fraction(3, 4)
    while (hi-lo)*j*j > 1:
        mid = (lo+hi)/2
        if inside(mid):
            lo = mid
        else:
            hi = mid
    assert inside(lo) and not inside(hi)
    a, b = eta.numerator, eta.denominator
    num, den = hi.numerator**(a*j), hi.denominator**(a*j)
    t = ((den//num).bit_length()-1)//b
    assert (num << (b*t)) <= den < (num << (b*(t+1)))
    # In these test cases the bracket changes the real estimate by < one bit.
    assert (hi/lo)**(a*j) < 2**b
    return t


def scaled(j, alpha, times):
    p, q = alpha.numerator, alpha.denominator
    def fits(v):
        return (4*v)**q <= times**q * j**p
    lo, hi = 0, j+1
    while hi-lo > 1:
        mid = (hi+lo)//2
        if fits(mid):
            lo = mid
        else:
            hi = mid
    assert fits(lo) and not fits(lo+1)
    return lo


def locations():
    tests = 0
    for j in (128, 257, 512, 1024, 4096):
        N = 1 << (j-2)
        for eta in (Fraction(1, 2), Fraction(1), Fraction(21, 20)):
            t = width(j, eta)
            for alpha in (Fraction(3, 4), Fraction(4, 5)):
                w = scaled(j, alpha, 1)
                s = t-scaled(j, alpha, 3)
                # Use only dimensions where the eventual layout fits.
                if not 0 <= s <= j-2:
                    continue
                Q = 1 << s
                M = 2*(1 << (w+2))**2
                if 2*Q+M+5+2*j > 2*N:
                    continue
                assert s+2*w <= t-w
                for r in (N, N+Q-1, 2*N-Q, 2*N-1):
                    base, u = r-r%Q, r%Q
                    for off in (0, Q//2, Q-1):
                        L = 4*base+off
                        assert 4*N <= L < 8*N
                        assert Q*(L//(4*Q))+u == r
                        assert L-(2*r+M+5) >= 2*j
                        tests += 1
    return tests


def populations():
    checks = tags = 0
    for z in range(1, 65):
        for a in range(z+1):
            for t in range(z+1):
                yes = 16*z+31*a+t
                assert 0 <= yes <= 64*z
                if 8*a <= z:
                    assert 3*yes < 64*z
                if 8*a >= 7*z:
                    assert 3*yes > 128*z
                checks += 1
    # Every payload of up to 7 bits, including empty and leading zeros.
    # Suffixes of length 10 allow different active sample lengths.
    seen = {}
    for bits in range(8):
        for payload in product("01", repeat=bits):
            t = int("1"+"".join(payload), 2)
            assert sum(i < t for i in range(1024)) == t
            for length in (1, 2):
                for hits in range((1 << length)+1):
                    a = hits << (10-length)
                    yes = 16*1024+31*a+t
                    assert yes % 256 == t
                    assert seen.setdefault(yes, payload) == payload
                    tags += 1
    return checks, tags


def readout():
    cases = 0
    for q in (2, 4, 8):
        for p in (Fraction(i, 2*q) for i in range(2*q+1)):
            choices = [([0] if p <= Fraction(i-1, q)
                        else [1] if p >= Fraction(i+1, q) else [0, 1])
                       for i in range(1, q)]
            for votes in product(*choices):
                last = max((i for i, vote in enumerate(votes, 1) if vote), default=0)
                assert abs(Fraction(last, q)-p) <= Fraction(2, q)
                cases += 1
    return cases


if __name__ == "__main__":
    print("fits and offsets", locations())
    print("population counts and tag comparisons", populations())
    print("forced and arbitrary grid patterns", readout())
