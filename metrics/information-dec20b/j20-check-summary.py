"""Adversarial adaptive corrections and exact finite projection checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import log, prod


def adaptive(h):
    # Two letters. The crossing errors in units of pi are
    # R_i = x[1-i,0] * product_{j>0} x[i,j].
    # Change the first color of the opposite letter on active products.
    # The changes stay in the formal correction alphabet.
    samples = []
    law = Counter()
    for x in product((-1,0,1),repeat=2*h):
        mass = F(2**x.count(0),4**(2*h))
        tail = [prod(x[i*h+1:(i+1)*h]) for i in range(2)]
        z = tuple(-x[i*h]*int(bool(tail[i])) for i in (1,0))
        samples.append((x,tail,z,mass))
        law[z] += mass
    assert sum(law.values()) == 1

    def phase(x,t,z):
        return prod(1 if (x[i*h]+z[1-i])*t[i] % 2 == 0 else F(1,4)
                    for i in (0,1))

    marginal = F(0)
    for z,f in law.items():
        w = sum(m*phase(x,t,z) for x,t,_,m in samples)
        # eta=4, gamma=1. Repeated color differences on the original law.
        assert w**(2**h) <= (1-F(3,4*2**h))**2
        marginal += w*f
    assert all(phase(x,t,z)==1 for x,t,z,_ in samples)
    info = -sum(float(p)*log(p) for p in law.values())
    assert info >= -log(marginal)>0
    print("colors",h,"adaptive test 1, independent",marginal,"information",info)


def projector():
    # One mode per distinct off-target vector. Dot products measured in pi.
    small = F(1,10**120)
    values = [(F(x*y),small*y*z,small*small*x) for x,y,z in product((0,1),repeat=3)]
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y))
    for y in values:
        diff = [tuple(a-b for a,b in zip(x,y)) for x in values]
        vectors = set(diff) - {(0,0,0)}
        modes = [tuple(a/dot(t,t) for a in t) for t in vectors]
        for t in diff:
            products = [dot(m,t) for m in modes]
            if any(t):
                assert 1 in products
            else:
                assert not any(products)
    print("exact indicator pairs",len(values)**2)


if __name__ == "__main__":
    for h in (2,3,4):
        adaptive(h)
    projector()
