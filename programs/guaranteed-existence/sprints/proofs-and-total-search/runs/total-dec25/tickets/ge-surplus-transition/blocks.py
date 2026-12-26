"""Exact two-slot and convolution tests, plus an in-range analytic error bound."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import factorial
from random import Random


def check(n, d, p, masks):
    """Use shift w = i/2. Scale v and h by n and each shifted slot by another 2."""
    m, K = n+d, 2*p-1
    b = d-2*K
    assert 0 <= b <= n and len(masks) == m-2
    rows = range(m)
    holes = range(n)
    f = [[int(j == 0) for j in holes]]*2
    f += [[2*((mask >> j) & 1) for j in holes] for mask in masks]
    v = [sum(row) for row in f]
    h = [[n*x-a for x in row] for row, a in zip(f, v)]
    # Independent-row moments in scaled units.
    A = F(sum(x*x for row in h for x in row), m*n)
    B = F(sum(x*x for x in v), m)
    C = F(sum(sum(v[i]*h[i][j] for i in rows)**2 for j in holes), n*m*m)
    X = A*B-C
    T = 4*A+B
    assert X >= 0
    G = [[n*sum(x*y for x, y in zip(r, s))-a*c for s, c in zip(f, v)]
         for r, a in zip(f, v)]
    E = [[v[i]*v[k]-G[i][k] for k in rows] for i in rows]
    second = lambda mat: F(sum(x*x for row in mat for x in row), m*m)
    assert second(G) <= A*A and second(E) == B*B+second(G)-2*C
    total = 0
    for i in rows:
        for k in rows:
            assert n*G[i][k] == sum(x*y for x, y in zip(h[i], h[k]))
            for j in holes:
                total += (v[i]*h[k][j]+v[k]*h[i][j])**2+(v[i]*v[k])**2
    assert F(total, n*m*m) == B*T-2*X

    # Sum over all labeled bijections. Gaussian integer pair (real, imaginary).
    @cache
    def evaluate(left, g, e, singles):
        if not left:
            return 1, 0
        re = im = 0
        if g+e:
            for i, k in combinations(left, 2):
                rem = tuple(r for r in left if r != i and r != k)
                c = 2*(G if g else E)[i][k]
                x, y = evaluate(rem, max(0, g-1), e-int(g == 0), singles)
                re += c*x
                im += c*y
        else:
            for i in left:
                rem = tuple(r for r in left if r != i)
                if singles:
                    a, c = v[i], 0
                else:
                    a, c = 2*h[i][len(rem)], v[i]
                x, y = evaluate(rem, 0, 0, max(0, singles-1))
                re += a*x-c*y
                im += c*x+a*y
        return re, im

    def square(g, e, k):
        x, y = evaluate(tuple(rows), g, e, k)
        return F(x*x+y*y, factorial(m)**2)

    assert square(0, 0, d) <= B**d*T**n
    for j in range(K+1):
        cap = F(m, m-1)**(K+b) * second(G)**j * second(E)**(K-j)
        cap *= (B*T-2*X)**b * T**(n-b)
        assert square(j, K-j, b) <= cap


def large():
    # A concrete case of (7), with d²/(n log n) about 4.03.
    n, d = 2**30, 300000
    m, p = n+d, d//80
    K = 2*p-1
    assert sum(F(7, 10)**j / factorial(j) for j in range(4)) > 2  # log(2) < 0.7
    assert 300*d <= n and d*d > 3*n*21
    assert F(d, m)/F(4*d, 3*n) <= F(19, 25)
    # Use log(19/25) <= -6/25 and e > 2, then round exponents up.
    base = F(3*d*d, 2*n)
    exponents = (base-F(6*K, 25), 1+base-F(p, 2))
    assert max(exponents) < 0
    cap = F(n*m*(m-1), d)*F(25, 6)*sum(F(1, 2**int(-x)) for x in exponents)
    assert cap < F(1, 2**1600)
    print(f"n={n} d={d} p={p} K={K} normalized error below 2^-1600")


if __name__ == "__main__":
    rng = Random(72)
    for n, d, p in ((2, 4, 1), (3, 7, 2), (4, 8, 2)):
        N, full = n+d-2, 2**n-1
        tests = [[mask]*N for mask in range(full+1)]
        tests += [[mask, full ^ mask]*(N//2) for mask in range(full+1)]
        tests += [[rng.randrange(1, full+1) for _ in range(N)] for _ in range(18)]
        tests += [[1]*(N-1)+[full ^ 1]]
        for sample in tests:
            check(n, d, p, sample)
        print(f"n={n} d={d} p={p} arrays={len(tests)}")
    large()
