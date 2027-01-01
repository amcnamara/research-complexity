"""Integer and rational controls for the paired tests and the trace proof."""
from fractions import Fraction as F
from itertools import combinations
from math import comb


def exchange(pool, d):
    inside = set(pool[:d])
    yield inside
    for pos in pool[:d]:
        yield (inside - {pos}) | {pool[d]}
    for pos in pool[d:]:
        yield (inside - {pool[0]}) | {pos}


def ray():
    # r=5, l=2, N=10, with one unused label.
    k, n, l, r = 15, 10, 2, 5
    m = n // l
    E = list(range(n))
    Z = {10, 11}
    core = {12, 13}
    Y = [[0]*k for _ in range(k)]
    total = 0
    for P in combinations(E, l):
        for tag, w in [(10, l-1), (11, n-l)]:
            A = set(P) | core | {tag}
            assert len(A) == r
            total += w
            for i in A:
                for j in A:
                    Y[i][j] += w
    assert total == (n-1)*comb(n, l)
    p = [Y[i][i] for i in range(k)]
    assert sum(p) == r*total
    checks = ties = 0

    def both(A, count, i):
        nonlocal checks, ties
        demand = p if i is None else [p[j]-Y[i][j] for j in range(k)]
        miss = total if i is None else total - p[i]
        assert min(demand) >= 0
        ties += miss == 0
        for D, s in [(A, count), (set(range(k))-A, r-count)]:
            assert sum(demand[j] for j in D) == s*miss
            checks += 1

    for A, c in [(set(E), l), (Z, 1), ({12}, 1), ({13}, 1)]:
        for i in [None]+list(range(k)):
            both(A, c, i)
    for A in exchange(E, m):
        both(A, 1, None)
    for i in E:
        for A in exchange([j for j in E if j != i], m-1):
            both(A | {10}, 1, i)

    # Shift the tag probability while keeping the core and E unchanged.
    # The genuine new law must fail a conditional equation of this one cover.
    changed = (1-F(1, m))*(F(l, n-1)+(m-1)*F(l, n-1))
    assert changed > 1-F(1, m)
    return checks, ties


def pair_values(n, l):
    p = F(l, n)
    b = F(l*(l-1), n*(n-1))
    d0, s = n//l, l//2
    if d0 < 3 or p <= 2*b:
        return False
    d = (s*(1-2*p+b))//(p-2*b)
    assert 1 <= d <= n-2
    x = F(d, s*(n-2))
    u = (1-2*p+b)/((p-2*b)*(n-2))
    assert 0 <= u-x < F(1, s*(n-2)) and 2*u < 1
    g = lambda z: (l*z-1)/(1-2*z)
    assert g(u) == b/(1-2*p)
    assert g(u) - g(x) == (l-2)*(u-x)/((1-2*u)*(1-2*x))
    triple = F(n-3-(d0-3)*l, n-d0)
    return (p <= F(1, 48) and triple <= F(405, 100)*p
            and g(x)*(1-triple) >= F(96, 100)*p*p)


def floors():
    passed = 0
    # Cubic sizes use l=j^2. Also check r=j^3+j, where the floor is
    # still j^2 since (j^3+j)^2 < (j^2+1)^3.
    for j in range(500, 1501):
        for bump in [0, j]:
            r = j**3 + bump
            l = j*j
            assert l**3 <= r*r < (l+1)**3
            assert pair_values(2*r+l, l)
            passed += 1
    # An intentionally sparse data slice outside the asymptotic premise.
    # Here the rounded bound vanishes so the relative estimate cannot follow.
    assert not pair_values(10**9, 100)
    return passed


def charges():
    # Discrete overflow and rounding checks including odd caps.
    tested = 0
    for s in range(3, 100):
        for a in range(7):
            for b in {0, s//2, (s+1)//2, s, 2*s}:
                for c in {0, s//2, (s+1)//2, s, 3*s}:
                    m = a+b
                    l = a+c
                    assert 2*max(0, m-s) <= max(0, 2*l-s) + 2*b*(2*b>s)
                    tested += 1
    return tested


def bins():
    # Check the full grouping bound for several scales, including thin and
    # highly uneven weights. Credit C here bounds every packed group.
    cases = 0
    for h in [8192, 32768, 10**6]:
        for m in [12, 1300, 20000]:
            a = 1024*(1+F(m, h))
            C = 0
            ws = 0
            for j in range(h.bit_length()):
                d = F(h, 2**(j+1))
                if d <= a/4:
                    continue
                group = []
                for i in range(j, m, h.bit_length()):
                    t = 1+(i*101+47) % (h-1)
                    if d < t <= 2*d and t > a/2:
                        w = 1 << (i % 80)
                        ws += w*t
                        group.append(w*(t-1)*(t-2)//2)
                for start in range(0, len(group), 2**j):
                    C = max(C, sum(group[start:start+2**j]))
            assert ws <= 16*C*F(m, h)+64*C/a
            assert ws/a <= F(C, 16)
            cases += 1
    return cases


if __name__ == "__main__":
    print("tag equations, zero-mass conditionals", ray())
    print("uniform sizes with the strict pair estimate", floors())
    print("integer excess inequalities", charges())
    print("grouped weight bounds", bins())
