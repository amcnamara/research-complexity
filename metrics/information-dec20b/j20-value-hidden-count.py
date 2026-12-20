"""Exact finite checks of the hidden-block construction and the tournament."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb


def cycles(p):
    remaining = set(range(len(p)))
    while remaining:
        i = min(remaining)
        k = 0
        while i in remaining:
            remaining.remove(i)
            i = p[i]
            k += 1
        yield k


def check_correlation():
    trials = 0
    for d,n in [(2,5),(3,4),(4,3),(5,3)]:
        a = F(1,2**(d-1))
        for perm in permutations(range(n)):
            b = F(1)
            for k in cycles(perm):
                b *= a**k + (1-a)**k
            w = 0
            for bits in product(range(2), repeat=n):
                summand = 0
                for y in product(range(2), repeat=n):
                    sums = sum(z*(y[i]+y[perm[i]]) for i,z in enumerate(bits))
                    summand += (-1)**sums
                w += summand*(2**(d-1)-1)**bits.count(0)
            assert F(w,2**(d*n))==b
            assert b*b <= (1-a)**sum(i!=j for i,j in enumerate(perm))
            trials+=1
    return trials


def truncated(d,n,k,m):
    q = F(1,2**d)
    r = 1-2*q
    return sum(comb(k,h)*comb(n-k,j-h)*(-2*(1-q))**h*(2*q)**(j-h)*r**(n-j)
               for j in range(m+1) for h in range(j+1))


def low_order():
    checked = 0
    for d,n,m in [(2,6,2),(3,4,1),(2,7,3)]:
        weights = [(-1)**k-truncated(d,n,k,m) for k in range(n+1)]
        subsets = list(s for r in range(m+1) for s in combinations(range(d*n),r))
        mass = Counter()
        for x in product(range(2),repeat=n*d):
            k = sum(all(x[i:i+d]) for i in range(0,d*n,d))
            ones = [i for i,u in enumerate(x) if u]
            for r in range(m+1):
                for s in combinations(ones,r):
                    mass[s] += weights[k]
        assert all(mass[s]==0 for s in subsets)
        assert any(weights)
        checked += len(subsets)
    return checked


def tournament():
    # Two partitions of four bits, all histograms of three words.
    words = list(product(range(2),repeat=4))
    def row(x,i):
        a,b,c,d=x
        return a*b+c*d if i==0 else a*c+b*d
    ks = [[row(x,i) for x in words] for i in (0,1)]
    sizes = [9,6,1]
    sets = set()
    for i,j in product(range(2),repeat=2):
        for perm in permutations(range(6)):
            sets.add(tuple(r for r in range(16) if perm[ks[i][r]]>perm[3+ks[j][r]]))
    def hist(law,k):
        h=Counter()
        for u,t in zip(law,k):
            h[t]+=u
        return [F(h[t],sizes[t]) for t in k]
    def dist(p,q):
        return sum(max(0,a-b) for a,b in zip(p,q))
    def dev(p,q):
        return max(abs(sum(p[i]-q[i] for i in s)) for s in sets)
    total=0
    for bits in [(0,1,15),(1,2,3),(6,7,8),(12,14,15),(4,4,5)]:
        emp = [F(bits.count(i),3) for i in range(16)]
        out=min((hist(emp,k) for k in ks),key=lambda p:dev(p,emp))
        for k in ks:
            for q in [(1,1,1),(2,0,1),(0,1,0),(8,7,1)]:
                law=[F(q[t],sum(q)*sizes[t]) for t in k]
                assert dist(law,out) <= 3*dev(law,emp)
                total+=1
    return total


if __name__=="__main__":
    print("cycle comparisons", check_correlation())
    print("vanishing moments",low_order())
    print("minimum distance",tournament())
