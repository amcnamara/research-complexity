"""Rational checks of the scaled polynomial, with rigorous bounds on log 2."""
from fractions import Fraction as F


def evaluate(a, x):
    y = 0
    for c in reversed(a):
        y = x*y+c
    return y


# Twice atanh(1/3), with a geometric upper bound for the remainder.
lo = sum(F(2, (2*j+1)*3**(2*j+1)) for j in range(64))
hi = lo + F(9, 4*129*3**129)
assert F(2, 3) < lo <= hi < F(7, 10)

# p records P_L minus 2x log 2, in increasing order.
p = [F(0), F(-3, 2)]
prev, curr = [1], [1, -2]
endpoints = moments = 0
for L in range(1, 65):
    if L >= 2:
        nxt = [0]*(L+1)
        for i, a in enumerate(curr):
            nxt[i] += 2*a
            nxt[i+1] -= 4*a
        for i, a in enumerate(prev):
            nxt[i] -= a
        prev, curr = curr, nxt
        assert curr[0] == 1 and sum(map(abs, curr)) <= 7**L
        p.append(F(0))
        for i in range(1, L+1):
            p[i] -= F(curr[i], L*(L**2-1))
    envelope = list(map(abs, p))
    envelope[1] = max(abs(p[1]+2*lo), abs(p[1]+2*hi))
    assert p[0] == 0 and sum(envelope) <= 7**L
    for k in [*range(23), 101, 2048]:
        x = F(1, 2**k)
        residual = -evaluate(p, x)
        for log_two in (lo, hi):
            assert 0 <= residual+(k-2)*x*log_two <= F(1, L*(L+1))
        endpoints += 1
    # Compare a weighted coefficient sum squared with the claimed envelope
    # via Cauchy-Schwarz. No large floating point powers or underflow.
    for x in (0, F(1, 2), 1, F(1001, 1000), 2, 100, 2**2048):
        assert sum(envelope)*evaluate(envelope, 1+x*x) <= (10*max(1, x))**(2*L)
        moments += 1

print("degrees", L, "dyadic intervals", endpoints, "weighted bounds", moments)
