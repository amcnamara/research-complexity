"""Integer enclosures for the depth-three law, no sampled inputs."""
from functools import cache
from math import comb, isqrt

# All endpoint integers have common denominator H. Bounds are propagated
# by outward rounding, including the powers in the three guard levels.
H = 1 << 400


def power(x, n, upper=False):
    assert 0 <= x <= H and n >= 0
    add = (H-1) if upper else 0
    z = H
    while n:
        if n % 2:
            z = (z*x+add)//H
        x = (x*x+add)//H
        n //= 2
    return z


@cache
def levels(k):
    s = k*(1 << k)
    h = H-(H >> k)
    lo, hi = power(h, s), power(h, s, True)
    assert lo > 0 and H//lo == H//hi
    m = H//hi
    a = (k*k).bit_length()-1
    assert (1 << a) <= k*k < 2 << a and 0 < a < k
    # Even with no sharing the leaf cost stays small.
    assert m*s*k <= 1 << (4*k)
    return s, m, 1 << a, k-a


@cache
def prob(N, W, j):
    k = N.bit_length()-1
    s, m, h, _ = levels(k)
    assert 0 <= W <= N and 1 <= j < h
    numerator, denominator = (N+W)*h-j*N, 2*N*h

    def endpoint(upper):
        z = (H*numerator+(denominator-1 if upper else 0))//denominator
        u = power(H-z, k, not upper)
        b = power(H-u, s, upper)
        return H-power(H-b, m, not upper)
    lo, hi = endpoint(False), endpoint(True)
    assert 0 <= lo <= hi <= H
    return lo, hi


def lower_mass(r, interval):
    # This remains valid when the exact mode changes inside the interval.
    lo, hi = interval
    a = [comb(r, i)*power(lo, i)*power(H-hi, r-i)//H for i in range(r+1)]
    assert sum(a) <= H
    return a


def lower_win(a, b):
    # Fair tie, stochastically larger count on the left. Return an
    # integer lower bound on H times the excess over one half.
    cum = total = 0
    for x, y in zip(a, b):
        total += x*(2*cum+y)
        cum += y
    return total//(2*H)-H//2


def test(N, W, D):
    k = N.bit_length()-1
    _, _, h, r = levels(k)
    j = (2*W*h+N)//(2*N)
    assert 1 < j < h
    now = prob(N, W, j)
    mass = prob(N, W, j-1)[0]-now[1]
    assert mass > 0 and now[0] > 0 and now[1] < H
    real = lower_mass(r, now)
    left, right = prob(N, W-D, j), prob(N, W+D, j)
    assert left[1] < now[0] <= now[1] < right[0]
    # The real count is drawn at W in BOTH comparisons.
    for excess in (lower_win(real, lower_mass(r, left)),
                   lower_win(lower_mass(r, right), real)):
        assert excess > 0
        # Retain just bucket j-1. Test a conservative finite constant
        # against the scale D*k^(5/2)/N, with no irrational arithmetic.
        assert (10**6*mass*excess*N)**2 >= H**4*D*D*k**5
    return 2


def sweep():
    dense = large = 0
    for V in range(24, 65):
        N = comb(V, 2)
        for W in range((N+2)//3, 2*N//3+1):
            for D in (1, 3):
                dense += test(N, W, D)
    for target in (12, 16, 23, 31, 40, 60, 90, 120):
        V = isqrt(2 << target)+2
        N = comb(V, 2)
        assert N.bit_length() == target+1
        _, _, h, _ = levels(target)
        # Near a boundary between two nearest grid points, take both sides.
        mid = N*(h+1)//(2*h)
        for W in ((N+2)//3, mid, mid+1, N//2, 2*N//3):
            for D in (1, target, target**2):
                large += test(N, W, D)
    print("all central weights, both directions", dense)
    print("larger native orders, both directions", large)


if __name__ == "__main__":
    sweep()
