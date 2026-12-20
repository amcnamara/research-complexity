"""Exact rate comparisons, a global pinning trap and tilted exposure checks."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import log2, prod, lcm
from collections import defaultdict


def compare(terms, bound, greater=False):
    k = lcm(bound.denominator, *(a.denominator for a,b in terms))
    lhs = prod(b**int(k*a) for a,b in terms)
    rhs = Q(2)**int(k*bound)
    assert lhs>rhs if greater else lhs<rhs
    return sum(float(a)*log2(b) for a,b in terms)


def mark(d):
    return [(Q(1,2),2/(1+d)),(d/2,2*d/(1+d)),((1-d)/2,Q(2))]


def budgets():
    print("Mark price:", compare(mark(Q(12,1000)),Q(954,1000)))
    print("Two barrier prices:",compare(mark(Q(202,10000)),Q(9284,10000),True),
          compare(mark(Q(64,10000)),Q(972,1000),True))
    assert Q(16,16384)<Q(1,1000)
    a,b = Q(1,4),Q(4,7)
    for x,y in [(Q(0),Q(1,6)),(Q(0),Q(1)),(Q(5,9),Q(1))]:
        terms = [(x/2,1/a),((1-x)/2,1/b),(y/2,1/(1-a)),((1-y)/2,1/(1-b))]
        print("Direct price:",x,y,compare(terms,Q(948,1000)))
    p = 1-Q(1,3)+Q(1,1000)
    assert (1-p)*Q(9284,10000)+p*Q(972,1000)>Q(9574,10000)
    assert 8192*101800==833945600


def entropy(table):
    return sum(-float(w)*log2(w) for w in table.values() if w)


def H(rows, f):
    t = defaultdict(Q)
    for s,j,v,x,w in rows:
        t[f(s,j,v,x)] += w
    return entropy(t)


def cond(rows, f, g):
    return H(rows,lambda *r:(f(*r),g(*r)))-H(rows,g)


def pins():
    # A fixed-weight request and its complement share an unordered-pair
    # label. Condition on an independent guessed bit equalling the first
    # membership. This costs one bit of KL, but every site learns the guess.
    for n in (2,4,6,8):
        words = [s for s in product(range(2), repeat=n) if sum(s)==n//2]
        rows = [(s,min(s,tuple(1-b for b in s)),s[0],None,Q(1,len(words))) for s in words]
        j = lambda s,r,g,x:r
        jg = lambda s,r,g,x:(r,g)
        pin = lambda s,r,g,x:(r,s[0])
        for i in range(n):
            f = lambda s,r,g,x:s[i]
            assert abs(cond(rows,f,j)-1)<1e-10 and abs(cond(rows,f,jg))<1e-10
            assert abs(cond(rows,f,pin))<1e-10
    print("One-bit tilt: stale local information sum up to",n,"bits, after pin zero")


def exposure():
    # v=2 exposes membership, otherwise x is the independent bit v.
    # The tilt couples sites, exposure coins and memberships.
    n = 3
    count = 0
    for p in (Q(1,3),Q(7,8)):
        for tilt in range(4):
            rows = []
            for s,v in product(product(range(2),repeat=n),product(range(3),repeat=n)):
                if sum(s)!=1:
                    continue
                j = s[0]^s[1]
                x = tuple(1-a if b==2 else b for a,b in zip(s,v))
                w = prod((p/2,p/2,1-p)[t] for t in v)
                w *= (1,1+3*(v[1]==2),2+sum(x),1+5*(x[0]==s[2]))[tilt]
                rows.append((s,j,v,x,w))
            norm = sum(row[-1] for row in rows)
            rows = [(*row[:-1],row[-1]/norm) for row in rows]
            for order in permutations(range(n)):
                low = cond(rows,lambda s,j,v,x:s,lambda s,j,v,x:(j,v))
                upper = 0
                for k,i in enumerate(order):
                    for exposed in (False,True):
                        sub = [row for row in rows if (row[2][i]==2)==exposed]
                        mass = sum(row[-1] for row in sub)
                        sub = [(*row[:-1],row[-1]/mass) for row in sub]
                        key = (lambda s,j,v,x:j) if exposed else (
                            lambda s,j,v,x:(j,tuple(s[l] for l in order[k+1:]),
                                             tuple(x[l] for l in order[:k])))
                        upper += float(mass)*cond(sub,lambda s,j,v,x:s[i],key)
                assert low<=upper+1e-10
                count += 1
    print("Exposure ordering checks:",count)


if __name__=="__main__":
    budgets()
    pins()
    exposure()
