"""Exact step-by-step constrained/product checks on nine remaining sites."""

from collections import Counter
from itertools import product

n = 9
m = 1 << n
dim = 5
words = range(m)
rows = range(dim)
signs = [[1-2*((j&x).bit_count() % 2) for x in words]
         for j in words if j.bit_count() <= 2]


def project(v):
    # Integer units multiplied by m. Histories use a small register.
    coefs = [[sum(y[i]*s for y,s in zip(v,chi)) for i in rows] for chi in signs]
    return [[sum(c[i]*chi[x] for c,chi in zip(coefs,signs)) for i in rows]
            for x in words]


def diff(a,b):
    return [[p-q for p,q in zip(row,rr)] for row,rr in zip(a,b)]


def normsq(v):
    return [sum(y*y for x,row in enumerate(v) if (x.bit_count() % 2) == p for y in row)
            for p in range(2)]


def transform(v, step):
    out = []
    for x,y in enumerate(v):
        a = x >> (step%n) & 1
        # An input-bit-controlled permutation. Moves can be inverted.
        u = [(2*i+step+a)%dim for i in rows]
        out.append([y[i] for i in u])
    return out


def compare():
    initial = [[(3-(x&1)-((x>>3)&1))*int(j==0) for j in rows] for x in words]
    v = initial
    p = project(v)
    stats = Counter()
    for t in range(3*n):
        nxt = transform(v,t)
        pn = project(nxt)
        full = [[x*m for x in r] for r in v]
        fn = [[x*m for x in r] for r in nxt]
        err = normsq(diff(full,p))
        new = normsq(diff(fn,pn))
        transported = normsq(diff(transform(p,t),pn))
        assert transported[0] == transported[1]
        stats["steps"] += 1
        stats["nonzero"] += int(transported[0] > 0)
        stats["different"] += int(new[0] != new[1])
        for a,b,c in zip(new, err, transported):
            # sqrt(a) <= sqrt(b)+sqrt(c), written in integer arithmetic.
            assert max(0,a-b-c)**2 <= 4*b*c
            stats["triangle"] += 1
        v, p = nxt, pn

    for shift,mode in product(range(n),range(2)):
        def test(x,j):
            a = x >> ((j+shift)%n) & 1
            b = x >> ((2*j+shift+1+a)%n) & 1
            return a^b^mode
        restricted = [[p[x][j]*test(x,j) for j in rows] for x in words]
        vals = normsq(restricted)
        assert vals[0] == vals[1]
        stats["terminal"] += 1
    return stats


if __name__ == "__main__":
    print(compare())
