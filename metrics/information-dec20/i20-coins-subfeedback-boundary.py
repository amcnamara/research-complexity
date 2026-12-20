"""Exact modular-count TV conditional on pilot choices for BSC(1/4)."""
from fractions import Fraction as Q
from math import cos, exp, pi, sin, sqrt


def residue(m, inputs):
    w = [1] + [0]*(m-1)
    for x in inputs:
        p = 1+2*x
        w = [(4-p)*w[j]+p*w[j-1] for j in range(m)]
    assert sum(w) == 4**len(inputs)
    return w


def check(m, anchor, inputs):
    n = m*m
    earlier = m//2
    nt = m
    rem = inputs[earlier:]
    assert 0 <= anchor <= earlier
    r = residue(m, rem[nt:])
    t = residue(m, rem[:nt])
    # Cosine sign at multiples of 2π/m, with nonnegative ties.
    hit = [int(4*min(j, m-j) <= m) for j in range(m)]
    a = [sum(t[i]*hit[(anchor+i+j) % m] for i in range(m)) for j in range(m)]
    num = sum(x*y for x, y in zip(r, a))
    den = sum(r)*sum(t)
    tv = Q(sum(r[j]*abs(a[j]*sum(r)-num) for j in range(m)), sum(r)*den)
    b = lambda j: (1-.75*sin(j*pi/m)**2)**(len(rem)/2)
    lower = ((1-b(2))/2-b(1)-4*pi/m*sqrt(3*nt/16))/2
    assert float(tv) >= lower-1e-12
    return tv


if __name__ == "__main__":
    for m in (16, 32, 64):
        n = m*m
        cases = [check(m, anchor, inputs)
                 for anchor in (0, m//4, m//2)
                 for inputs in ([0]*n, [1]*n, [0, 1]*(n//2))]
        print(n, "min conditional TV", float(min(cases)))
    limit = ((1-exp(-12*pi*pi/8))/2-exp(-3*pi*pi/8))/2
    print("limiting analytic bound", limit)
    assert limit > .23
