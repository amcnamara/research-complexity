"""Exact finite arithmetic on histograms. No graph enumeration or path search."""

from fractions import Fraction
from math import comb, factorial, lcm


def base(m):
    """Signed coefficient law on 0, 1, and 4*i^2."""
    f = {0: Fraction(1)}
    for i in range(1, m+1):
        f[4*i*i] = Fraction((-1)**(i+1)*2*comb(2*m, m+i),
                            comb(2*m, m)*(4*i*i-1))
    f[1] = -sum(f.values())
    assert sum(map(abs, f.values())) < 4
    return f


def powers(f, m):
    return [sum(c*x**i for x, c in f.items()) for i in range(m+1)]


def multiply(p, q):
    a = {}
    for i, x in p.items():
        for j, y in q.items():
            a[i+j] = a.get(i+j, 0) + x*y
    return a


def steps(L, h):
    return [j for j in range(1, L) for _ in range(h*(L-j))]


def divide(a, j):
    # In-place exact division by 1-z^j, in increasing order.
    for i in range(j, len(a)):
        a[i] += a[i-j]
    assert not any(a[-j:])
    del a[-j:]


def restore(a, j):
    a.extend([0]*j)
    for i in range(len(a)-1, j-1, -1):
        a[i] -= a[i-j]


def populations(r, L, h, u, m, cap, stride):
    N = 1 << r
    assert m >= 1 and u*(m+1) >= comb(L, 2)*h
    assert all(stride % j == 0 for j in range(1, L))
    d = 4*stride*u*m*m
    assert d <= cap and (d+1)*factorial(L)**h < N
    assert r >= 2*u
    scale = N // 4**u
    f = {0: Fraction(scale)}
    g = {i*stride: c for i, c in base(m).items()}
    for _ in range(u):
        f = multiply(f, g)
    den = lcm(*(x.denominator for x in f.values()))
    a = [0]*(d+1)
    for i, c in f.items():
        a[i] = int(den*c)
    factors = steps(L, h)
    for j in factors:
        divide(a, j)
    a = [x//den for x in a]
    for j in reversed(factors):
        restore(a, j)
    assert a[0] == scale and sum(a) == 0
    assert sum(abs(x*den - int(den*f.get(i, 0))) for i, x in enumerate(a)) \
        <= den*(d+1)*factorial(L)**h
    pos = {i: x for i, x in enumerate(a) if x > 0}
    neg = {i: -x for i, x in enumerate(a) if x < 0}
    for histogram in (pos, neg):
        pad = N - sum(histogram.values())
        assert pad >= 1
        histogram[cap] = histogram.get(cap, 0) + pad
        assert sum(histogram.values()) == N and max(histogram) == cap
    k = len(factors)-1
    assert powers(pos, k) == powers(neg, k)
    assert pos[0] - neg.get(0, 0) == scale
    return k, d, scale


def upper(k, D):
    # Integer coefficients of (D-1)^k T_k((D+1-2x)/(D-1)).
    f, g = {0: 1}, {0: D+1, 1: -2}
    for _ in range(k):
        a = multiply({0: 2*(D+1), 1: -4}, g)
        for i, c in f.items():
            a[i] -= (D-1)**2*c
        f, g = g, a
    return f


def run():
    for m in range(1, 41):
        f = base(m)
        assert powers(f, m+1) == [0]*(m+1)+[(-1)**(m+1)*4**m*factorial(m)**2]
    p, q = {0: 45, 4: 20, 16: 63}, {1: 64, 16: 64}
    assert powers(p, 2) == powers(q, 2) == [128, 1088, 16448]
    for L in range(2, 33):
        a = [1]
        for j in steps(L, 1):
            restore(a, j)
        assert len(a)-1 == L*(L*L-1)//6
        assert a[0] == 1 and sum(map(abs, a)) <= factorial(L)
    counts = 0
    for D in range(2, 53):
        for k in range(1, D+1):
            f = upper(k, D)
            for j in range(1, D+1):
                assert abs(sum(c*j**i for i, c in f.items())) <= (D-1)**k
                counts += 1
    print("square laws 40, Vandermonde products 31, upper checks", counts)
    for r in (32, 48, 64, 96):
        m = r//2
        print("linear", r, populations(r, 2, m+1, 1, m, r*r, 1))
    print("split product", populations(64, 3, 5, 3, 4, 64**2, 6))
    for r in (32, 40, 60, 64, 80):
        L = 2
        while factorial(L+1) <= r:
            L += 1
        J = factorial(L)
        h = r//(4*(J-1).bit_length())
        m = h*comb(L, 2)-1
        print("growing", r, populations(r, L, h, 1, m, r**4, J))


if __name__ == "__main__":
    run()
