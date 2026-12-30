"""Small independent controls for repair.md. Standard library only."""
from fractions import Fraction
from itertools import product, combinations
from math import log


def subsets(items):
    for r in range(len(items)+1):
        for s in combinations(sorted(items),r):
            yield frozenset(s)


def information():
    # Products of averaged side vectors with missing disjoint mass.
    # The geometry and probability counts below are integral. This
    # Jensen-Shannon test uses natural logs and a floating tolerance.
    vectors = list(product(range(3),repeat=2))
    def js(a,b):
        return sum(s*log(2*s/(s+t)) for s,t in zip(a,b) if s)/2 + sum(
                   t*log(2*t/(s+t)) for s,t in zip(a,b) if t)/2
    count = useful = 0
    for u,v,r,s in product(vectors,repeat=4):
        weights = [[i*j for i,j in zip(row,col)]
                   for row,col in ((u,r),(v,r),(u,s),(v,s))]
        m = max(1,max(map(sum,weights)))
        p,q,a,b = weights
        assert all(i*j==l*h for i,j,l,h in zip(p,b,q,a))
        rem = [m-sum(x) for x in weights]
        ps,qs,as_ = [[z/m for z in x+[d]] for x,d in zip(weights[:3],rem[:3])]
        rhs = (rem[3]-rem[1]-rem[2])/(16*m)
        assert (js(ps,qs)+js(ps,as_))/2 + 1e-12 >= rhs
        count += 1
        useful += int(rhs>0)
    return count,useful


def tests(k):
    # Freeze fillers, average the active positions and compare the two
    # evaluations of beta and the dummy-slot correction in (4).
    outcomes = [(0,0),(1,0),(0,1)]
    def beta(y):
        return Fraction(1,1+sum((j+1)*x for j,x in enumerate(y)))
    def missing(x,y,J):
        return Fraction(sum((i+1)*(x[i]+2*y[i]) for i in J),3*k*k)
    total = 0
    for J in subsets(range(k)):
        if not J:
            continue
        expected = actual = miss = mass = 0
        for z in product(outcomes,repeat=k):
            x,y = zip(*z)
            w = 2**z.count((0,0))
            for j in J:
                expected += w*beta(y[:j]+(1,)+y[j+1:])
                for a,b in ((1,0),(0,1)):
                    miss += w*missing(x[:j]+(a,)+x[j+1:],y[:j]+(b,)+y[j+1:],J)
            actual += w*4*sum(y[j] for j in J)*beta(y)
            mass += w*4*sum(y[j]+x[j] for j in J)*missing(x,y,J)
        assert expected==actual and miss==mass
        total += 1
    return total


def blocks(n):
    labels = set(range(n))
    pairs = list(combinations(labels,2))
    M = n**3
    checks = images = 0
    ids = {}
    for h in labels:
        for x in subsets(labels-{h}):
            k = len(x)
            if not 3<=k<=4:
                continue
            active = list(combinations(sorted(x),2))
            # Each feasible corner checked independently on the block.
            for l in (1,2,3,5):
                for first in range(0,n,l):
                    block = range(first,min(first+l,n))
                    for j in subsets(block):
                        score = -M*(k-2)*len(j&x)
                        weights = [int(a in j)-int(b in j) for a,b in active]
                        # Sum the coefficients first, then choose endpoints.
                        upper = score + M*sum(map(abs,weights))
                        assert upper <= M
                        assert upper == M*(2*len(j&x)-len(j&x)**2)
                        checks += 1
            for mark in x|{-1}:
                u = [int(i in x)*(k-2)*(M//n) for i in range(n)]
                v = [M*int(a in x and b in x)*(int(a==mark)-int(b==mark))
                     for a,b in pairs]
                # Include collisions from reusing a point, and two different
                # old negative optimizers with equal single coordinates.
                for shift in (0,1,1):
                    singles = tuple(1+z-int(i==h) for i,z in enumerate(u))
                    target = [int(a!=h and b!=h) for a,b in pairs]
                    correction = [int(a==h or b==h) for a,b in pairs]
                    old = [shift*int(i==0) for i in range(len(pairs))]
                    out = tuple(a+b+c+d for a,b,c,d in zip(target,correction,old,v))
                    assert out == tuple(1+c+d for c,d in zip(old,v))
                    key = (singles,out)
                    witness = (h,x,mark,shift)
                    assert ids.setdefault(key,witness)==witness
                    images += 1
    return checks,images,len(ids)


if __name__=="__main__":
    print("information tests, positive right sides",information())
    print("filler identities",tests(5))
    print("subset bounds, images, distinct",blocks(7))
