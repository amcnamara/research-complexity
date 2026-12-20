"""Exact small adverse controls for trimming, mask dependence and phase collisions."""
from collections import Counter
from fractions import Fraction as F
from math import comb

N = 7
words = range(2**N)


def bits(x):
    return [(x >> i) & 1 for i in range(N)]


def score(x):
    a,b,c,d,e,f,z = bits(x)
    # Rational basis 10^-60 and sqrt(2), with hubs outside the matching.
    return a*b + c*d - e*f, z*(a-c+f)


slice0 = [x for x in words if score(x) == (0,0)]
P = [F(x in slice0,len(slice0)) for x in words]


def component(j):
    raw = []
    for x in words:
        b = bits(x)
        t = sum(u*v*((i+2*k+j)%3 - 1)
                for i,u in enumerate(b) for k,v in enumerate(b) if k < i)
        raw.append(F(2)**t if not (j and b[6]) else F(0))
    return [u/sum(raw) for u in raw]


q = [component(j) for j in range(2)]
Q = [(2*u+v)/3 for u,v in zip(*q)]
rho = sum(map(min,P,Q))
v = [[u*min(a,b)/b for u,a,b in zip(row,P,Q)] for row in q]
assert (2*sum(v[0])+sum(v[1]))/3 == rho
retained = (2*sum(v[0])**2+sum(v[1])**2)/3
assert retained > rho**2
# Use h=4 for both the target and label trim.
assert max(P)*len(words) <= 4 and max(map(max,v))*len(words) <= 16
lost = informative = nulls = masks = 0


def split(row,z):
    left, right = Counter(), Counter()
    mass = [u*row[x^z] for x,u in enumerate(row)]
    for x,a in enumerate(mass):
        left[x & ~z] += a
        right[x & z] += a
    total = sum(mass)
    return total, mass, [left[x & ~z]*right[x & z] for x in words]


for old, kept in zip(q,v):
    for z in words:
        s,base,prod = split(old,z)
        t,data,fake = split(kept,z)
        assert all(a*s == b for a,b in zip(base,prod))
        assert all(a <= b and a*len(words)**2 <= 4**4 for a,b in zip(data,base))
        if s == 0:
            assert not t
            nulls += 1
        if t:
            masks += 1
            informative += any(a*t != b for a,b in zip(data,fake))
            loss = sum(fake[x] for x in words if score(x) != score(x^z))
            assert all(not data[x] or score(x) == score(x^z) for x in words)
            lost += loss > 0
assert 0 < lost <= informative and nulls > 0
print("slice size, retained masks, dependent, equality loss, null reference",
      len(slice0),masks,informative,lost,nulls)

# Exact constant Fourier coefficient, including all-equal and opposite weights.
# Each increment has multiplicities 1,6,1 at -2w,0,2w modulo a large prime.
for k in (1,3,8,23,45):
    prime = 97
    const = sum(comb(k,2*j)*comb(2*j,j)*6**(k-2*j) for j in range(k//2+1))
    rows = []
    for w in (1,-1,25,96):
        d = [1]+[0]*(prime-1)
        for _ in range(k):
            d = [6*d[t]+d[(t-2*w)%prime]+d[(t+2*w)%prime] for t in range(prime)]
        assert d[0] == const
        rows.append(d)
    assert rows[0] == rows[1] == rows[-1]
    assert sum(a*b for a,b in zip(rows[0],rows[2])) <= sum(a*a for a in rows[0])
print("20 exact cyclic fourth-trace moments")
