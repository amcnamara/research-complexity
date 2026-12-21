"""Exact checks for an entropy-preserving comparison coupling and a mask audit."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import log, sqrt
from random import Random

def cost(J, rows):
    rows = tuple(rows)
    return max(sum(abs(sum(s*a[i] for s,i in zip(signs,rows))) for a in zip(*J))
               for signs in product((-1,1),repeat=len(rows)))

def check_pins(J):
    n = len(J)
    c = cost(J,range(n))
    for cuts in product(range(3),repeat=n):
        groups = [[i for i in range(n) if cuts[i] == j] for j in range(3)]
        assert sum(cost(J,g)**2 for g in groups) <= 3*c*c
    return 3**n

def entropy(P):
    return -sum(float(t)*log(float(t)) for t in P if t)

def test(P, d):
    # Maximal sequential coupling to fair bits. Each input gets all
    # forward transition probabilities (arbitrary defaults on null rows).
    words = list(product((0,1),repeat=d))
    size = len(words)
    prob = {}
    for j in range(d):
        for key in product((0,1),repeat=j):
            m = sum(p for w,p in zip(words,P) if w[:j] == key)
            t = sum(p for w,p in zip(words,P) if w[:j] == key and w[j])
            prob[key] = t/m if m else F(1,2)
    joint = []
    for x,p in zip(words,P):
        row = []
        for u in words:
            wt = p
            for i,b in enumerate(x):
                q = prob[x[:i]]
                a = q if b else 1-q
                stay = min(a,F(1,2))/a if a else F(1)
                wt *= stay if u[i] == b else 1-stay
            row.append(wt)
        assert sum(row) == p
        joint.append(row)
    assert all(sum(col) == F(1,size) for col in zip(*joint))
    err = sum(joint[i][j]*(i^j).bit_count() for i in range(size) for j in range(size))
    deficit = d*log(2)-entropy(P)
    assert float(err)**2 <= d*deficit/2+1e-10
    delta = F(1,7)
    smoothed = []
    for row in joint:
        out = [sum(p*delta**(i^j).bit_count()*(1-delta)**(d-(i^j).bit_count())
                   for i,p in enumerate(row)) for j in range(size)]
        smoothed.append([sum(a*b*size for a,b in zip(out,rev)) for rev in joint])
    assert [sum(row) for row in smoothed] == P
    assert [sum(col) for col in zip(*smoothed)] == P
    assert entropy(t for row in smoothed for t in row)-entropy(P) >= (
        d*entropy([delta,1-delta])-deficit-1e-10)
    return size**2

def audit(m):
    n = 1<<m
    hist = Counter()
    sep = distinct = 0
    squares = [i*i for i in range(n)]
    for t in range(1,n):
        # For each full mask, count pairs with each unchanged input assignment.
        records = Counter((squares[x]^squares[x^t], x&~t) for x in range(n))
        best = {}
        for (s,_),k in records.items():
            best[s] = max(k,best.get(s,0))
        sep += sum(best.values())
        counts = Counter(squares[x]^squares[x^t] for x in range(n))
        hist.update(counts.values())
        low = t & -t
        for x in range(0,n,low):
            assert counts[squares[x]^squares[x^t]] == 2
            distinct += 1
    assert distinct == 2*(n*n-1)//3
    return m,n*n,hist[2]*2,sep+n,distinct

if __name__ == "__main__":
    rnd = Random(2026122102)
    print("partitions",sum(check_pins([[rnd.randrange(-8,9) if i else 4096
                                       for _ in range(8)] for i in range(5)])
                           for _ in range(10)))
    comparisons = 0
    for i in range(40):
        d = 3+i%2
        v = [rnd.randrange(5) for _ in range(1<<d)]
        comparisons += test([F(t,sum(v)) for t in v],d)
    print("coupling entries",comparisons)
    print("m, ordered pairs, pairs alone up to order, sum largest fibers, unequal trailing counts")
    for m in range(2,12):
        print(*audit(m))
