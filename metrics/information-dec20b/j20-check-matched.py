"""Independent slice incidence, interpolation and rational Jacobian certificate."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod


def inverse(m):
    n = len(m)
    a = [list(map(F, row)) + [F(i == j) for i in range(n)] for j, row in enumerate(m)]
    for j in range(n):
        k = next(k for k in range(j, n) if a[k][j])
        a[j], a[k] = a[k], a[j]
        a[j] = [x / a[j][j] for x in a[j]]
        for k in range(n):
            if k != j:
                a[k] = [x - a[k][j] * y for x, y in zip(a[k], a[j])]
    return [row[n:] for row in a]


def primitive(row):
    den = lcm(*(x.denominator for x in row))
    nums = [int(x * den) for x in row]
    return tuple(x // gcd(*nums) for x in nums)


def distances(x):
    return tuple(sum(x[i] == x[(i+d) % 8] for i in range(8)) for d in range(1, 5))


words = list(product(range(2), repeat=8))
K = [(0,-2,-2), (4,3,-1), (1,0,0), (0,1,0), (-2,-2,0), (0,0,1), (1,1,-1)]
reps = ['0246','0347','0356','0357','0457','0467','0567']
def orbit(x):
    return min(tuple(t ^ x[(i+j) % 8] for i in range(8)) for j in range(8) for t in (0,1))


keys = [orbit(tuple(int(str(i) in s) for i in range(8))) for s in reps]
mid = {x: keys.index(orbit(x)) for x in words if sum(x) == 4}
assert len(mid) == 70 and len(set(keys)) == 7
B = list(map(distances, keys))
assert all(B[j] == distances(x) for x,j in mid.items())
E = [primitive(row) for row in inverse([b+k for b,k in zip(B,K)])[4:]]
print("independent consistency tests", E)


def subset(x, y):
    return all(a <= b for a,b in zip(x,y))


for a in range(3):
    coef = {x: K[j][a] for x,j in mid.items()}
    for x in words:
        assert sum(y for s,y in coef.items() if subset(s,x)) == coef.get(x,0)
        if sum(x) <= 3:
            assert sum(y for s,y in coef.items() if subset(x,s)) == 0
w = [sum(x*y for x,y in zip(k,(19,9,29))) for k in K]
assert w == [-76,74,19,9,-56,29,-1]
assert all(sum(w[j] for x,j in mid.items() if subset(s,x)) == w[i] for s,i in mid.items())
print("monomial moments and quartic interpolation passed", len(words), "words")


def monomial(v,k):
    return prod(x**a for x,a in zip(v,k))


c = [F(x,10**13) for x in (11363742087122,10353557644861,17851557072966)]
r = F(1,10**9)
corners = list(product(*[(x-r,x+r) for x in c]))
u = [monomial(c,k) for k in K]
q = [a/(b-1) for a,b in zip(w,u)]
y = [monomial(q,e) for e in E]
assert all(t != 1 for t in y)  # the printed point does not solve the system
assert min(c)-r > 1
intervals = []
for k,a in zip(K,w):
    bounds = [monomial(v,k) for v in corners]
    lo,hi = min(bounds),max(bounds)
    assert F(1,4) < lo <= hi < 2 and min(a*(lo-1),a*(hi-1)) > 0
    intervals.append((lo,hi))


def gradient(e,k):
    return sum(e[j]*K[j][k]*t/(1-t) for j,t in enumerate(u)) / c[k]


dy = [[z * gradient(e,k) for k in range(3)] for z,e in zip(y,E)]
M = inverse(dy)
step = max(abs(sum(m*(t-1) for m,t in zip(row,y))) for row in M)


# Intervals for the derivative of each rational product, no log estimates.
def row_bound(e):
    qi = [sorted(a/(t-1) for t in pair) for a,pair in zip(w,intervals)]
    yi = [prod(sorted(t**p for t in pair)[side] for pair,p in zip(qi,e)) for side in (0,1)]
    for k in range(3):
        terms = [sorted(d*b[k]*t/(1-t) for t in pair)
                 for d,b,pair in zip(e,K,intervals)]
        si = list(map(sum, zip(*terms)))
        values = [z*s/(c[k]+h) for z,s,h in product(yi,si,(-r,r))]
        yield (min(values),max(values))


boxes = [list(row_bound(e)) for e in E]
loss = max(sum(abs(m)*sum(max(abs(a-d),abs(b-d)) for (a,b),d in zip(bounds,row))
               for m,bounds,row in zip(mi,boxes,dy)) for mi in M)
assert step < 3*r/100000 and loss < F(81,10**6)
print("displacement/r, derivative row bound (display only)", float(step/r),float(loss))
