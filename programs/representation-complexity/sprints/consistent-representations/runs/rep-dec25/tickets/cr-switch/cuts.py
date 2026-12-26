"""Exact coefficient and word checks for cuts.md. Python 3, no packages."""

from fractions import Fraction as Q
from itertools import product


def state(R, x, start=(1, 1)):
    p, q = start
    for j, (r, bit) in enumerate(zip(R, x, strict=True)):
        if j % 3 == 2:
            p, q = p+q, p+2*q
        q *= r**bit
    return p, q


def column(R, y):
    u, v = 1, 1
    for j in reversed(range(len(R))):
        v *= R[j]**y[j]
        if j % 3 == 2:
            u, v = u+v, u+2*v
    return u, v


def between(a, b, lo, hi):
    """Coefficients of the forms normalized to have first entry one."""
    upper = Q(b-lo*a, hi-lo)
    lower = a-upper
    assert lower > 0 and upper > 0
    assert lower+upper == a and lower*lo+upper*hi == b
    return lower, upper


def test_cut(R, n):
    tail = R[n:]
    A, B, C, L = tail[:4]
    zeros = (0,)*len(tail)
    cols = {y: column(tail, y) for y in product(range(2), repeat=len(tail))}
    a, b = cols[zeros]
    lo = Q(b, a)
    hi = A*B*lo
    assert 1 <= lo <= 2 and cols[(1, 1)+zeros[2:]] == (a, A*B*b)
    sa = sum(u for u, _ in cols.values())
    sb = sum(v for _, v in cols.values())
    # Put positive mass on every future while preserving the middle ray.
    eps = Q(1, 100*(sa+sb))
    g, h = between(1-eps*sa, A-eps*sb, lo, hi)
    t0 = between(Q(11, 4), Q(7*A, 4), lo, hi)
    t1 = between(Q(3*C-16, 4*C), Q(A*(7*C-16), 4*C), lo, hi)
    # Only retain the all-zero suffix beyond the probe for the signed test.
    f = (1, 0, 0, 0)+zeros[4:]
    u0, _ = cols[f]
    u1, _ = cols[f[:3]+(1,)+zeros[4:]]
    z = Q(u1-u0, L-1)
    a0, r = u0-z, Q(z, u0-z)
    assert a0 > 0 and r > 0
    for x in product(range(2), repeat=n):
        p, q = state(R[:n], x)

        def energy(y):
            u, v = cols[y]
            value = u*p+v*q
            assert value == sum(state(R, x+y))
            return value

        j, k = Q(energy(zeros), a), Q(energy((1, 1)+zeros[2:]), a)
        G = eps*sum(energy(y) for y in cols)+g*j+h*k
        assert G == p+A*q
        for d, (l, m) in enumerate((t0, t1)):
            U, V = [Q(energy((1, 0, d, bit)+zeros[4:]), a0) for bit in (0, 1)]
            H = (V-U)/(r*(L-1))-4*(L*U-V)/(L-1)
            N = H/C if d else -H
            assert N-G/4-l*j-m*k == 0
    return len(cols)*2**n


def test_orders():
    # Alternating unused bits are fixed to zero. Reverse the toggled chain.
    R = [8, 11, 19, 13, 20, 29, 43]
    for reverse in (False, True):
        for x in product(range(2), repeat=len(R)):
            nodes = [(r, bit) for r, bit in zip(R, x, strict=True)]
            leaves = [item for node in nodes for item in (node, (17, 0))][:-1]
            gaps = [j in (3, 9) for j in range(len(leaves)-1)]
            if reverse:
                leaves.reverse()
                gaps.reverse()
            p, q = 1, 1
            for j, (scale, bit) in enumerate(leaves):
                q *= scale**bit
                if j < len(gaps) and gaps[j]:
                    p, q = p+q, p+2*q
            assert p+q == sum(state(R, x))


def scalar_control():
    # The two prefix rows are nonproportional even after taking positive roots.
    R = [8]*7
    P = [[sum(state(R, (0, 0, x, 0, 0, 0, y))) for y in (0, 1)]
         for x in (0, 1)]
    assert P[0][0]*P[1][1] != P[0][1]*P[1][0]
    return P


if __name__ == '__main__':
    count = 0
    for R in ([8]*7, [Q(17, 2), 100, 9, 812, 8, 11, 12],
              [2**(2**i+3) for i in range(10)]):
        for n in range(0, len(R)-1, 3):
            count += test_cut(R, n)
    test_orders()
    print(count, "cut-word pairs and 256 order checks passed")
    print("Scalar control", scalar_control())
