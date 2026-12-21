"""Finite tests of common translations and the order of conditioning."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def tagged(T):
    # Integer times with an exact repeat. Noise lives in two shared coordinates.
    z = [F(t,T) for t in (T, T+1, T+1)]
    eta = F(1,T**3)
    def response(x,y):
        w = [(x+y*t)*eta for t in z]
        return ((w[0]//eta)%2, int((w[1]*T//eta)%7 < 3), (w[2]//eta)%2)
    raw = Counter()
    alt = Counter()
    for x,y in product(range(-50,51), repeat=2):
        a = response(x,y)
        b = response(x+1,y-2)
        for t in z:
            assert (x+1+(y-2)*t)*eta == (x+y*t)*eta + eta*(1-2*t)
        # One bit always distinguishes if both nuisance coordinates are revealed.
        assert a[0] != b[0]
        raw[a] += 1
        alt[b] += 1
    dist = F(sum((raw-alt).values()),101**2)
    assert dist <= 1-F(100*99,101**2)
    return dist


def haar():
    # Average after the kernel sum but before changing the external box.
    p = 11
    f = [lambda x: int(x in {0,2,3,6,7}), lambda x: (-1)**x,
         lambda x: int(x in {4,7,8})]
    k = (2,-5,0,3)
    count = 0
    for slopes in [(0,0,0),(1,1,1),(1,2,-3),(0,2,2)]:
        def score(u):
            def val(i,y):
                return f[i]((u+slopes[i]*y)%p)
            return abs(sum(c*val(0,y)*val(1,y)*val(2,y) for y,c in enumerate(k)))
        ref = sum(score(u) for u in range(p))
        for xs in product(range(-2,3),repeat=3):
            shift = sum(a*b for a,b in zip(xs,slopes))
            assert sum(score((u-shift)%p) for u in range(p)) == ref
            count += 1
    return count


if __name__ == "__main__":
    print("Haar windows",haar())
    for bits in (8,30,80):
        print("time",2**bits,"conditional TV 1, marginal TV",tagged(2**bits))
