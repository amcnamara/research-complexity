"""Exact checks of the square grids in both directions and the price tolerances."""
from fractions import Fraction as Q
from math import comb, prod


def grid(d):
    J = 2*d*d
    rho = Q(1, 512*d)
    q, t = 1-rho, 1-rho/2
    delta = rho/2048
    assert 1-q/t > rho/2 > 512*delta
    assert 1-t*q+512*delta < 2*rho
    moves = 0
    for sign in (-1, 1):
        for h in (delta, -delta):
            nodes = [sign*i*i for i in range(d+1)]
            for i in range(1, d+1):
                node = nodes[i]
                coeff = prod((h-n)/(node-n) for n in nodes if n != node)
                assert abs(coeff)*i*i <= 64*abs(h)*q**(i*i)
    for m in range(J+1):
        sign = 1 if m <= d*d else -1
        assert 0 <= m+sign*d*d <= J
        moves += 1
    return moves


def bands(d):
    rho = Q(1, 512*d)
    q, t = 1-rho, 1-rho/2
    delta = rho/2048
    J = 2*d*d
    tests = 0
    for j in range(0, d, 2):
        # Negative at -1, nonnegative for all sampled arguments.
        # Large alternating coefficients are allowed.
        def p(x):
            return (x+2*delta)*(x-j-Q(1, 3))**(2*((d-1)//2))
        assert p(-1) < 0
        centers = [p(Q(m)) for m in range(J+1)]
        B = max(abs(y)*q**m for m, y in enumerate(centers))
        low, high = [], []
        for m in range(J+1):
            vals = [p(m+h) for h in (0, -delta, delta, delta/7)]
            assert min(vals) >= 0
            assert max(abs(y-centers[m]) for y in vals)*q**m <= 256*delta*B
            low.append(min(vals))
            high.append(max(vals))
        assert any((low[i] > 0 and high[i+1] <= t*low[i])
                   or (low[i+1] > 0 and high[i] <= t*low[i+1]) for i in range(J))
        tests += 1
    return tests


def exposure(r):
    k = 3*r
    d = comb(k, 2)
    C = 32*d*(12*r+2)**2+2
    D = r//10
    assert 2*D*D <= comb(r//2-1, 2)
    delta = Q(2, r*r)+Q(52*(12+4*k+d), C)
    assert 256*delta <= Q(1, 4096*D)


if __name__ == "__main__":
    print("grid centers", sum(grid(d) for d in range(1, 31)))
    print("shifted polynomials", sum(bands(d) for d in range(1, 13)))
    for r in range(10**6, 10**6+4096):
        exposure(r)
    print("4096 exposure sizes")
