"""Exact counts and the fourth-moment upper bound used in mask.md."""
from fractions import Fraction as Q
from math import comb


def count(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def bound(n):
    assert n >= 5 and n % 2 == 1
    a = (n+1)//2
    r = Q(2**n, comb(n, a)+comb(n, a+1))
    return r*r/comb(n, 2)+2*n*Q(3, n)**4+Q(2, n+1)**4


def overlap(n, output_weight, first, second):
    # Ordered pairs giving one particular difference string of this weight.
    if (output_weight+first-second) % 2:
        return 0
    hit = (output_weight+first-second)//2
    return count(output_weight, hit)*count(n-output_weight, first-hit)


def verify(n):
    a = (n+1)//2
    sizes = (a, a+1)
    mass = sum(comb(n, k) for k in sizes)
    assert abs(comb(n, a)-comb(n, a+1))*a == mass
    # Unnormalized Walsh coefficients of the two-layer indicator.
    walsh = [sum((-1)**j*count(k, j)*count(n-k, w-j)
                 for w in sizes for j in range(k+1)) for k in range(n+1)]
    assert walsh[0] == mass
    assert sum(comb(n, k)*v**2 for k, v in enumerate(walsh)) == 2**n*mass
    fourth = Q(sum(comb(n, k)*v**4 for k, v in enumerate(walsh) if k), mass**4)
    for same in (True, False):
        other = sizes if same else (n-a, n-a-1)
        pairs = [sum(overlap(n, j, u, v) for u in sizes for v in other)
                 for j in range(n+1)]
        assert sum(comb(n, j)*s for j, s in enumerate(pairs)) == mass**2
        chi = Q(2**n*sum(comb(n, j)*s*s for j, s in enumerate(pairs)), mass**4)-1
        assert chi == fourth <= bound(n)
    return fourth


if __name__ == "__main__":
    for n in range(5, 102, 2):
        value = verify(n)
    assert 3*value < Q(175, 10**6)
    # Exp(-800)<2^-800, so even after multiplying by 2^101 and
    # taking the union over three columns, TV is below 2^-696.
    eps = Q(1, 2**696)
    assert 4*eps*(696+2+3*101) < Q(1, 10**10)
    print("49 sizes x two target relations, last one-column chi-square:", float(value))
    for n, cap in [(101, Q(26, 1000)), (5001, Q(48, 100000))]:
        assert 3*bound(n) < cap
        print(n, "reports, 3 times bound:", float(3*bound(n)))
