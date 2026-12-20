"""Exact cut and retention stress test, including singular label and huge fields."""
from collections import Counter
from fractions import Fraction as F
from math import factorial

n = 7
cube = range(2**n)
W = [[(i != j)*((i+j)**2-11*i*j+9) for j in range(n)] for i in range(n)]
h = [10**100,-10**100]+[3,4,5,-2,-3]
signs = [[1-2*((x>>i)&1) for i in range(n)] for x in cube]
scores = [sum(h[i]*v for i,v in enumerate(row))+
          sum(W[i][j]*row[i]*row[j] for i in range(n) for j in range(i)) for row in signs]
band = 270
P = [F(int(abs(s)<=band),sum(abs(t)<=band for t in scores)) for s in scores]
assert 0 < max(P) < 1


def label(j):
    raw = [F(2)**sum(row[i]*row[(i+1)%n] for i in range(n))
           if j==0 or row[-1]==1 else F(0) for row in signs]
    z = sum(raw)
    return [a/z for a in raw]


q = [label(j) for j in range(2)]
Q = [(a+b)/2 for a,b in zip(*q)]
K = 4
assert max(P)*len(cube) <= K
rho = sum(map(min,P,Q))
total = F(0)
nulls = trimmed = 0
for law in q:
    v = [a*min(p,b)/b for a,p,b in zip(law,P,Q)]
    total += sum(v)**2/2
    for z in cube:
        A = [i for i in range(n) if not ((z>>i)&1)]
        J = [i for i in range(n) if i not in A]
        cut = sum(W[i][j]**2 for i in A for j in J)
        for i in range(n):
            changed = sum(W[i][j]**2*(1 if (j in A)==(i in A) else -1) for j in range(n))
            assert abs(changed)<=sum(t*t for t in W[i]) and cut+changed>=0
        mass = [law[x]*law[x^z] for x in cube]
        norm = sum(mass)
        left,right = Counter(),Counter()
        for x,b in enumerate(mass):
            left[x&~z]+=b
            right[x&z]+=b
        if not norm:
            nulls+=1
        for x,row in enumerate(signs):
            score = sum(row[j]*(h[j]+sum(W[i][j]*row[i] for i in A)) for j in J)
            assert 2*score == scores[x]-scores[x^z]
            a = v[x]*v[x^z]
            assert a <= mass[x] and a*len(cube)**2 <= K**4
            assert not a or abs(score)<=band
            l,r = left[x&~z],right[x&z]
            assert l*r == norm*mass[x]
            # A lower threshold than K^6 deliberately activates clipping.
            trimmed += l*2**len(A)>2*norm or r*2**len(J)>2*norm
assert total >= rho**2 and trimmed and nulls
print("cells, null masks, clipped cells at threshold two",2*len(cube)**2,nulls,trimmed)
# erf(.92) from above via truncating after a positive term and pi>3.14
t = F(23,25)
a = sum((-1)**j*t**(2*j+1)/((2*j+1)*factorial(j)) for j in range(5))
assert 4*a*a < F(314,100)*F(81,100)**2
print("erf upper < 0.81")
