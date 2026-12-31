"""Exact checks of the rank and withholding arguments on small real spaces."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache

# Integer row elimination. Each index denotes a single vector. A word can
# contribute several vectors to the subspace, or none.
vectors = ((1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,1),(2,0,0),(0,1,1))
@lru_cache(None)
def rank(mask):
    pivots = {}
    for i,row in enumerate(vectors):
        if not (mask>>i)&1:
            continue
        v = row
        for j,a in sorted(pivots.items()):
            if v[j]:
                v = tuple(a[j]*x-v[j]*y for x,y in zip(v,a))
        if any(v):
            pivots[next(k for k,x in enumerate(v) if x)] = v
    return len(pivots)

def union(sets):
    v = 0
    for x in sets:
        v |= x
    return v

def missing(x,v):
    return rank(x|v)>rank(v)

# Test the fair-step potential including dependent, zero and parallel rows.
steps = 0
for w,a,b in product(range(128),range(16),range(16)):
    if not missing(a|b,w):
        continue
    assert F(4,3)*(F(1,2**rank(w|a))+F(1,2**rank(w|b)))/2 <= F(1,2**rank(w))
    steps += 1

def hits(pre,post,s):
    v = union(post[j] for j in s)
    return [j for j in s if missing(pre[j],v)]

def check(p,t,columns):
    all_j = list(range(p))
    out = []
    for path in product(range(1<<t),repeat=p):
        nodes = [[union(columns[j][k] for k in range(1<<t)
                        if (k>>(t-h)) == (path[j]>>(t-h))) for j in all_j] for h in range(t+1)]
        full = max(len(hits(nodes[h-1],nodes[h],all_j)) for h in range(1,t+1))
        total = 0
        for mask in range(1<<p):
            tr = [j for j in all_j if (mask>>j)&1]
            held = [j for j in all_j if not (mask>>j)&1]
            dims = [rank(union(node[j] for j in tr)) for node in nodes]
            drops = [h for h in range(1,t+1) if dims[h-1]>dims[h]]
            assert len(drops) <= dims[0]
            val = max([0]+[len(hits(nodes[h-1],nodes[h],held)) for h in drops])
            total += val
        assert full*(1<<p) <= (1<<p)+4*total
        out.append(full)
    d = rank(union(union(row) for row in columns))
    assert sum(out) <= len(out)*25*d
    return len(out)

cases = 0
for z in product((0,1),repeat=8):
    cases += check(2,2,[z[:4],z[4:]])
for seed in range(4):
    cols = [[(1<<((i+3*j+seed)%7)) if (i^j^seed)%3 else 0
             for i in range(8)] for j in range(4)]
    if seed%2:
        cols[0][0] |= 9
    cases += check(4,3,cols)

# The opposite-bit difference has the same sign on all m pivots.
pivots = 0
for mask,selector,control,y in product(product(range(2),repeat=3),range(3),
                                       range(2),product(range(2),repeat=3)):
    delta = tuple(control*v-sum(a*int(i==selector)*v for i,a in enumerate(mask)) for v in y)
    assert delta == tuple((control-mask[selector])*v for v in y)
    pivots += 1
print(steps,"fair steps,",cases,"array and table pairs,",pivots,"selector identities")
