"""Exact adverse preparations and recovery controls for a frozen tag."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt

words = list(product(range(2), repeat=4))
atoms = [(1,1,0,0), (0,0,1,1), (0,1,1,0)]


def channel(x):
    return {y: F(int(y[2:] == x[2:] and y[0] <= x[0] and y[1] >= x[1]),
                 2**(x[0]+1-x[1])) for y in words}


q = {x: channel(x) for x in words}


def binary(v):
    x, y, z = v
    a, b = (1, -1) if x == y == z else (y-z, z-x)
    h = Counter({atoms[0]: 2*a, atoms[1]: 2*b, atoms[2]: -a-b,
                 (0,1,0,0): -a, (0,1,1,1): -b})
    laws = []
    for sign in (1, -1):
        part = {u: sign*w for u,w in h.items() if sign*w > 0}
        norm = sum(part.values())
        assert 2*norm == 3*(abs(a)+abs(b))+abs(a+b)
        aligned = Counter()
        hist = Counter()
        for u,w in part.items():
            hist[sum(u)] += F(w,norm)
            for r,mass in q[u].items():
                aligned[r] += F(w,norm)*mass
        laws.append((aligned,hist))
    (s,p), (t,r) = laws
    assert sum(s.values()) == sum(t.values()) == 1
    for u in words:
        expected = dict(zip(atoms, (a,b,-a-b))).get(u,0)
        assert (s[u]-t[u])*norm == expected
    assert sum((s[u]-t[u])*v[i] for i,u in enumerate(atoms)) == 0
    return sum(abs(p[k]-r[k]) for k in range(5))/2


def ternary():
    for x in words:
        estimate = Counter()
        for y,w in q[x].items():
            if w == 0:
                continue
            t = sum(y)
            down = F(y[0]*(2-y[1]),4)
            up = F((1+y[0])*(1-y[1]),4)
            assert down+up <= 1
            estimate[t] += w*(1+4*(down+up))
            estimate[t-1] -= 4*w*down
            estimate[t+1] -= 4*w*up
        assert {k:v for k,v in estimate.items() if v} == {sum(x): 1}


def windows(m):
    # Absolute inverse masses times 3^m. Coefficients correspond to
    # (2+z^-1)^r (2+z)^(m-r) before normalization.
    step = 4*isqrt(m)
    assert isqrt(m)**2 == m
    last = set()
    for r in range(0,m+1,step):
        weights = Counter()
        for a in range(r+1):
            for b in range(m-r+1):
                weights[b-a] += comb(r,a)*comb(m-r,b)*2**(m-a-b)
        assert sum(weights.values()) == 3**m
        assert sum(w*(3*j-m+2*r) for j,w in weights.items()) == 0
        assert sum(w*(3*j-m+2*r)**2 for j,w in weights.items()) == 2*m*3**m
        good = {j for j in weights if (3*j-m+2*r)**2 <= 9*m}
        assert not good & last
        last |= good
        assert 9*sum(weights[j] for j in good) >= 7*3**m
    return m//step+1


if __name__ == "__main__":
    vals = [binary(v) for v in product(range(9),repeat=3)]
    assert min(vals) == F(1,3)
    ternary()
    print(len(vals), min(vals), len(words), sum(windows(m) for m in [64,144,256]))
