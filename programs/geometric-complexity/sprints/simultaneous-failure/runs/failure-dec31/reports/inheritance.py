"""Exact row spaces on nested faces, including constant positive slacks."""
from itertools import product

def basis(rows):
    # Integer elimination without division. Input rows have payload first.
    pivots = {}
    for w in rows:
        v = tuple(w)
        for j in sorted(pivots):
            if v[j]:
                u = pivots[j]
                v = tuple(u[j]*a - v[j]*b for a,b in zip(v,u))
        if any(v):
            pivots[next(i for i,a in enumerate(v) if a)] = v
    return list(pivots.values())

def readings(rows):
    # Put the nuisance columns first, so the remaining pivots read Y alone.
    shifted = basis(v[2:]+v[:2] for v in rows)
    return [v[-2:] for v in shifted if not any(v[:-2])]

def select(rows, mask):
    return [v for i,v in enumerate(rows) if mask >> i & 1]

def copied(rows, live, L):
    n = len(rows)*(L-1)
    out = []
    for i,v in enumerate(rows):
        extra = [tuple(int(i*(L-1)+j == k and live >> i & 1) for k in range(n))
                 for j in range(L-1)]
        out.extend((0,)*len(v)+x for x in extra)
        out.append(v+tuple(-sum(x) for x in zip(*extra)))
    return out

def same(x,y):
    return len(x) == len(y) == len(basis(x+y))

# Three levels. Two independent hidden directions disappear in succession.
# One surviving slot has positive constant slack on every face.
root = [(1,0,1,0),(0,1,-1,0),(0,0,1,0),(1,1,0,1),(0,0,0,1),(0,0,0,0)]
def face(h):
    return [v[:4-h] for v in root]

cases = joins = 0
for n,L in [(6,2),(4,3)]:
    for h in range(3):
        rows = face(h)[:n]
        live = sum(1<<i for i,v in enumerate(rows) if any(v) or i == 5)
        tested = copied(rows,live,L)
        block = (1<<L)-1
        for mask in range(1<<(n*L)):
            done = sum(1<<i for i in range(n) if mask>>(i*L)&block == block)
            a = readings(select(tested,mask))
            b = readings(select(rows,done))
            assert same(a,b)
            cases += 1

# Two disjoint early groups, two later ones, then a common group.
# Their inherited images can overlap even when their supports do not.
terminal = face(2)
for n in range(1,7):
    for placement in product(range(5),repeat=n):
        early = [sum(1<<j for j,u in enumerate(placement) if u == i) for i in range(4)]
        mid = [early[0]|early[1],early[2]|early[3]]
        groups = [early,mid,[(1<<n)-1]]
        charge = 0
        old = []
        for h,level in enumerate(groups):
            now = []
            for i,g in enumerate(level):
                out = readings(select(face(h),g))
                inherited = basis(sum(old[2*i:2*i+2],[]))
                assert len(basis(out+inherited)) == len(out)
                charge += len(out) - len(inherited)
                now.append(out)
            old = now
        assert charge <= sum(any(v) or i == 5 for i,v in enumerate(terminal[:n]))
        joins += 1

# A terminal with nonzero hidden rank, arbitrary sibling shapes.
for code in product(range(4),repeat=6):
    masks = [sum(1<<j for j,x in enumerate(code) if x == i) for i in range(3)]
    rows = face(1)
    kids = [readings(select(root,g)) for g in masks]
    hidden = len(basis(v[2:] for v in rows))
    charge = sum(map(len,kids)) + len(readings(rows)) - len(basis(sum(kids,[])))
    assert charge + hidden + 1 <= len(root)
    joins += 1
print(cases, "split groups and", joins, "group hierarchies")
