"""Rational stress tests for adaptive private channels and fresh pilot selection."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def branch(prefix):
    p = [F(1, 5), F(3, 10), F(1, 2)]
    q = [F(2, 5), F(1, 4), F(7, 20)]
    if len(prefix) == 1 and prefix[0] != 0:
        q = p
    if len(prefix) >= 2:
        if sum(prefix) % 2:
            p, q = q, p
        j = sum(prefix) % 3
        q = q[j:]+q[:j]
    assert all(a <= 5*b/2 and b <= 5*a/2 for a, b in zip(p, q))
    return p, q


def adaptive():
    B, S, n = 5, 45, 5
    # Even and odd binomial supports agree through power 4.
    mass = [F((-1)**j*comb(B, j), 2**(B-1)) for j in range(B+1)]
    assert all(sum(w*j**h for j, w in enumerate(mass)) == 0 for h in range(B))
    assert sum(w*F(j, S+j) for j, w in enumerate(mass)) != 0
    circle = [(F(2*B*a, t), F(2*B*b, t)) for t, a, b in
              [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1),
               (5, 3, 4), (5, 4, -3), (5, -3, 4), (5, -4, -3)]]
    moments = [F(0)]*len(circle)
    total = mixed = tv = F(0)
    for leaf in product(range(3), repeat=n):
        w, ds = F(1), []
        for i, bit in enumerate(leaf):
            p, q = branch(leaf[:i])
            w *= p[bit]
            ds.append(q[bit]/p[bit]-1)
        total += w
        mixed += w*ds[0]*ds[1]**2
        tv += w*abs(sum(a*prod(1+d*F(j, S+j) for d in ds)
                        for j, a in enumerate(mass)))/2
        for i, (x, y) in enumerate(circle):
            assert x*x+y*y == 4*B*B
            den = (S+x)**2+y*y
            moments[i] += w*prod(((S+(1+d)*x)**2+((1+d)*y)**2)/den for d in ds)
    assert total == 1 and mixed != 0 and tv > 0
    bound = (1+F(3, 2)**2*F(2*B, S-2*B)**2)**n
    assert max(moments) <= bound and tv**2 <= bound/4**B
    return 3**n, len(circle), mixed, tv


def pilot():
    p = [F(0), F(1, 1000), F(999, 1000)]
    law = {}
    for signs in product((-1, 1), repeat=len(p)):
        for d in (-1, 1):
            y = tuple(3*d*x for x in signs)
            law[y] = law.get(y, F(0))+sum(w*F(3+d*x, 48) for w, x in zip(p, signs))
    assert sum(law.values()) == 1
    assert sum(w*y[0] for y, w in law.items()) == 0
    bad = sum(w*y[0] for y, w in law.items() if y[0] < 0)
    assert bad == F(-3, 2)
    count = 0
    for first in law:
        selected = [i for i in range(3) if first[i] < 0]
        for i in selected:
            assert sum(w*y[i] for y, w in law.items()) == p[i]
            for j in selected:
                if i == j:
                    continue
                for group in (1, 2, 3):
                    joint = F(0)
                    for sample in product(law, repeat=group):
                        joint += (prod(law[y] for y in sample)*sum(y[i] for y in sample)
                                  *sum(y[j] for y in sample)/group**2)
                    assert joint == p[i]*p[j]*(1-F(1, group))
                    count += 1
    return count, bad


if __name__ == "__main__":
    print("leaves, complex points, nonorthogonality, TV", adaptive())
    print("selected pairs, reused zero-cell bias", pilot())
