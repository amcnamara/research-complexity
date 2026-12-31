"""Exact checks for the geometric example. No numerical rank tolerance."""
from itertools import product
from fractions import Fraction as F

# Row-major coefficient triples. Check the 64 entries of the order-two tensor.
triples = (
    ((1,0,0,1),(1,0,0,1),(1,0,0,1)),
    ((0,0,1,1),(1,0,0,0),(0,0,1,-1)),
    ((1,0,0,0),(0,1,0,-1),(0,1,0,1)),
    ((0,0,0,1),(-1,0,1,0),(1,0,1,0)),
    ((1,1,0,0),(0,0,0,1),(-1,1,0,0)),
    ((-1,0,1,0),(1,1,0,0),(0,0,0,1)),
    ((0,1,0,-1),(0,0,1,1),(1,0,0,0)),
)
for i,j,k,l,m,n in product(range(2),repeat=6):
    coeff = sum(a[2*i+j]*b[2*k+l]*c[2*m+n] for a,b,c in triples)
    assert coeff == int(j==k and i==m and l==n)

# Fold equality, strictness on the unused side, unique squared-distance contact.
contacts = 0
for levels in range(1,10):
    for q in range(1<<levels):
        for u in (F(-2,3), F(0), F(1,5)):
            z = q
            lam = 0
            for j in range(levels):
                h = 1 << (levels-j-1)
                v = max(z-h,h-1-z)
                assert 0 <= v < h
                a,b = v+h-z,v+z-h+1
                assert a*b == 0 and a+b > 0
                assert abs(z*u-v*u-h*u) == a*abs(u)
                assert abs(z*u+v*u-(h-1)*u) == b*abs(u)
                lam += (2*h-1)*z+v-h*(h-1)
                z = v
            assert z == 0 and lam == q*q
            contacts += 1
    for x,y in product(range(1<<levels),repeat=2):
        assert (y*y-2*x*y == -x*x) == (x==y)
        assert (1-2*(y-x)**2 > 0) == (x==y)

# At order two eliminate only the absolute-value equalities in each selected
# cap and the fold coordinates after checking them separately above. Keep the
# seven independent scalar readings and all four correction vectors.
def rank(rows):
    pivots = {}
    for v in rows:
        for j,w in sorted(pivots.items()):
            if v[j]:
                v = [w[j]*x-v[j]*y for x,y in zip(v,w)]
        if any(v):
            pivots[next(i for i,x in enumerate(v) if x)] = v
    return len(pivots)

def row(coefs):
    v = [0]*23   # four Y, four V, seven scalar slots, eight correction coordinates
    for i,c in coefs:
        v[i] += c
    return v

def slot(s,g,j):
    return 15 + 4*s + 2*g + j

masks = tuple(product((0,1),repeat=2))
tests = active = 0
for base in product(masks,repeat=2):
    flat = base[0]+base[1]
    fixed = []
    for i,(a,b,c) in enumerate(triples):
        delta = sum(x*y for x,y in zip(a,flat))
        fixed.append(row([(8+i,1)]+[(j,-delta*x) for j,x in enumerate(b)]))
    for size in (1,2):
        for path in product(masks,repeat=size):
            restrictions = []
            occupied = 0
            for h,x in enumerate(path):
                earlier = ([] if h == 0 else fixed) + restrictions
                current = []
                changed = x != base[h]
                if changed:
                    for g,j in product(range(2),repeat=2):
                        current.append(row([(slot(occupied,g,j),1),(2*g+j,base[h][g]-x[g])]))
                for j in range(2):
                    coefs = [(4+2*h+j,1)]+[(8+i,-c[2*h+j]) for i,(a,b,c) in enumerate(triples)]
                    if changed:
                        coefs += [(slot(occupied,g,j),-1) for g in range(2)]
                    current.append(row(coefs))
                support = current + (fixed if h == 0 else [])
                graph = [row([(4+2*h+j,1)]+[(2*g+j,-x[g]) for g in range(2)]) for j in range(2)]
                assert rank(earlier+support+graph) == rank(earlier+support)
                assert rank(earlier+graph) == rank(earlier)+2
                active += 1
                restrictions += current
                occupied += int(changed)
            rows = fixed+restrictions
            free = [row([(i,1)]) for i in list(range(4))+list(range(4+2*size,8))]
            assert rank(rows+free) == rank(rows)+len(free)
            tests += 1
print(64, "tensor entries,", contacts, "fold contacts,", tests,
      "prefix projections,", active, "step comparisons")

# Block histories. One reference for each common prefix. Integer weights
# double on each match, equivalent to halving the nonmatches.
from itertools import combinations
checked = 0
words = list(product(range(2),repeat=4))
for centers in combinations(words,3):
    labels = {}
    for path in words:
        weights = [1]*len(centers)
        misses = 0
        for h in (0,2):
            votes = {}
            for center,w in zip(centers,weights):
                votes[center[h:h+2]] = votes.get(center[h:h+2],0)+w
            ref = max(votes,key=votes.get)
            assert labels.setdefault(path[:h],ref) == ref
            old = sum(weights)
            weights = [w*(1+int(c[h:h+2] == path[h:h+2])) for c,w in zip(centers,weights)]
            if ref != path[h:h+2]:
                misses += 1
                assert 2*sum(weights) <= 3*old
        best = min(sum(x!=y for x,y in zip(c,path)) for c in centers)
        assert 4**misses <= 3**misses * len(centers) * 2**best
        checked += 1
print(checked, "path and center-family tests")
