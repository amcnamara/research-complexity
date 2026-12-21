"""Exact three-outcome readout, skew mixture and off-code decoder controls."""
from fractions import Fraction as F
from itertools import product
from math import prod


def effect(x,z):
    return (((1+z)/3, x/3), (x/3, (1-z)/3))


povm = [effect(F(1,2),F(0)), effect(F(0),F(1,3)), effect(F(-1,2),F(-1,3))]
g, h = (4,-2,-2), (-3,6,-3)
A = 6


def tag(x,y,n):
    def r(j):
        t = F(j,64*n)
        return (1-t*t)/(1+t*t), 2*t/(1+t*t)
    a,b = r(x)
    c,d = r(y)
    return a*c-b*d, a*d+b*c


def test(i,j,a,b,n):
    x,y = tag(i,b,n)
    def overlap(k,l):
        u,v = tag(k,l,n)
        return x*v-y*u
    den = overlap(i,a)*overlap(j,b)
    assert abs(den) >= F(1,(128*n)**2)
    scores = tuple((1+(y*y-x*x)*z-2*x*y*t)/(2*den) for t,z in zip(g,h))
    for k,l,expected in [(a,b,1),(b,a,0)]:
        u,v = tag(i,k,n), tag(j,l,n)
        val = sum(s*u[c]*E[c][d]*v[d] for s,E in zip(scores,povm)
                  for c,d in product(range(2),repeat=2))
        assert val == expected
    return scores


def matched():
    scores = test(0,1,0,1,4)
    seen = 0
    ans = 0
    # Difference is Y tensor Y / 2 on two logical qubits.
    for record in product(range(3),repeat=4):
        raw = weighted = 0
        for i,a in product(range(2),repeat=2):
            word = i,1-i,a,1-a
            base = F(-1 if i == a else 1,2)
            base *= prod(povm[y][x][1-x] for y,x in zip(record,word))
            raw += base
            left,right = tag(i,a,4),tag(1-i,1-a,4)
            weighted += base*sum(s*left[c]*e[c][d]*right[d]
                                 for s,e in zip(scores,povm)
                                 for c,d in product(range(2),repeat=2))
        assert raw == 0
        seen += int(weighted != 0)
        ans += prod(g[y] for y in record)*weighted/2
    assert ans == -F(1,2)
    return seen


def decoder():
    words = list(product(range(2),repeat=3))
    flips = {e:prod(F(5,12) if bit else F(7,12) for bit in e) for e in words}
    def f(w,e):
        return int(sum(i ^ j for i,j in zip(w,e)) >= 2)
    for w in words:
        assert all(f(w,e)+f(tuple(1-i for i in w),e)==1 for e in words)
    for u,v in product(words,repeat=2):
        pair = all(i != j for i,j in zip(u,v))
        # Check both pulled-back effects for every matrix unit.
        target = sum(p*f(u,e) for e,p in flips.items()) if u == v else 0
        x = z = 0
        for y in product(range(3),repeat=3):
            weight = prod(povm[k][i][j] for k,i,j in zip(y,u,v))
            x += weight*prod(g[k] for k in y)
            z += weight*sum(prod((1+(1-2*i)*F(h[k],A))/2 for i,k in zip(w,y))
                            for w in words if sum(w)>=2)
        assert x == int(pair) and z == target
    return len(words)**2


if __name__ == "__main__":
    cases = 0
    for n in (4, 2**24):
        for i,j,a,b in product((0,1,n-2,n-1),repeat=4):
            if i != j and a != b:
                test(i,j,a,b,n)
                cases += 1
    print("tags, distinguishing weighted records, matrix units", cases,matched(),decoder())
