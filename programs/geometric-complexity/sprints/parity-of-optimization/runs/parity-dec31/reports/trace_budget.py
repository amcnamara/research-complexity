"""Fixed tests of determinant charges, crossings and precision obstructions."""
from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction

def unit(n, i):
    return tuple(int(j == i) for j in range(n))

def add(u, v):
    return tuple(a+b for a, b in zip(u, v))

def mul(c, v):
    return tuple(c*a for a in v)

def sub(u, v):
    return add(u, mul(-1, v))

def dot(u, v):
    return sum(a*b for a, b in zip(u, v))

def norm(u):
    return max(map(abs, u))

def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**i * x * det([r[:i]+r[i+1:] for r in rows[1:]])
               for i, x in enumerate(rows[0]) if x)

def lifted():
    # Zero is node -1. All possible addition sources, including existing sums.
    count = splits = 0
    n, a = 2, 2
    full = [unit(n+a, i) for i in range(n+a)] + [(0,)*(n+a)]
    for old in combinations_with_replacement(range(-1,n), 2):
        for new in combinations_with_replacement(range(-1,n+1), 2):
            slope = {i:unit(n, i) for i in range(-1,n)}
            constraints = []
            for j, (p, q) in enumerate((old,new), n):
                slope[j] = add(slope[p], slope[q])
                constraints.append((sub(full[j], full[p]), mul(-1, full[q])))
            gaps = list(combinations(range(-1,n+a), 2))
            for edges in combinations(gaps, n):
                base = [sub(slope[i], slope[j]) for i,j in edges]
                top = [sub(full[i], full[j]) for i,j in edges]
                expanded = [det(top + list(c)) for c in product(*constraints)]
                assert max(map(abs, expanded)) <= 1
                lift = top + [add(u,v) for u,v in constraints]
                assert sum(expanded) == det(lift) == det(base)
                count += 1
                splits += len(expanded)
    print("lifted minors, incidence terms", count, splits)
    for a in range(17):
        assert det([(2**a,-1),(0,1)]) == 2**a

def cross(u, v, rows):
    gaps = [(dot(h,u),dot(h,v)) for h in rows]
    assert all(g>0 for g,b in gaps)
    a,b = min(((g,-h) for g,h in gaps if h<0), key=lambda ab: Fraction(*ab))
    w = add(mul(b,u),mul(a,v))
    assert min(dot(h,w) for h in rows) == 0
    assert norm(w) <= 2*len(w)*norm(u)*norm(v)
    return w

def crossings():
    # Fixed two-bit fixtures. No unknown graph or search over witnesses.
    c = [(x,y,x*y) for x,y in product(range(2), repeat=2)]
    e = (1,0,0,0)
    apex = [(1,-x,-y,-z) for x,y,z in c]
    count = multi = opposite = 0
    for v in product(range(-3,4),repeat=4):
        if min(dot(h,v) for h in apex) >= 0:
            continue
        w = cross(e, v, apex)
        tight = [i for i,h in enumerate(apex) if not dot(h,w)]
        multi += len(tight)>1
        count += 1
        for i in tight:
            # Break the coexposures without breaking the apex contact.
            t = tuple(2*x-1 for x in c[i])
            y = add(mul(7, w), (dot(t,c[i]),)+t)
            assert [j for j,h in enumerate(apex) if not dot(h,y)] == [i]
            assert min(dot(h,y) for h in apex)==0
        def fixture(z):
            return max(dot(z,(1,0,0,0)), *(dot(z,(0,)+p) for p in c))
        assert fixture(add(w,e))+fixture(sub(w,e))-2*fixture(w)==1
    # Shared facet t+x=0 with x,y,z nonpositive, and an outside ray.
    w = cross((1,-1,-1,-1), (-1,0,0,0), apex)
    assert w == (0,-1,-1,-1) and w[0]+w[1]<0
    # Original parity test. Check both possible parities of any affine column.
    for x in c:
        rows = [sub(x,z) for z in c if z!=x]
        u = tuple(2*j-1 for j in x)
        for v in product(range(-3,4),repeat=3):
            if min(dot(h,v) for h in rows) >= 0:
                continue
            t = cross(u,v,rows)
            active = [z for z in c if dot(z,t)==dot(x,t)]
            for j in range(3):
                if len({z[j] for z in active})==1:
                    continue
                k = unit(3,j)
                high = max(dot(add(t,k),z) for z in c)
                low = max(dot(sub(t,k),z) for z in c)
                assert high-low == 1
                for a,b in product(range(2),repeat=2):
                    assert (a+b-high)%2 or (a-b-low)%2
                opposite += 1
    print("apex crossings, multiple base ties, opposite tests", count,multi,opposite)

def residue():
    # Exact rounding in full rank cones, including negative determinants.
    total = 0
    for u,v in combinations(product(range(-3,4),repeat=2),2):
        d = det([u,v])
        if not d:
            continue
        for j in (0,1):
            f = unit(2,j)
            a = Fraction(det([f,v]),d)%2
            b = Fraction(det([u,f]),d)%2
            w = add(mul(a,u),mul(b,v))
            assert all(t.denominator==1 for t in w)
            assert tuple(int(t)%2 for t in w)==f
            assert norm(w) <= 4*max(norm(u),norm(v))
            total += 1
    print("cone parity representatives", total)

def control():
    tested = 0
    for t in range(13):
        k = 2**t
        vals = list(range(-min(64,k),min(64,k)+1))
        vals += [-k-2,-k-1,-k,k,k+1]
        for x,y in product(vals, repeat=2):
            p,q = max(x,0), max(y,k*x)
            h,g = p+q, max(x+q,p+y)
            assert h-g == min(p-x,q-y)
            assert 0 <= (k+1)*(h-g) <= abs(y)
            if abs(y) <= k:
                assert h == g and (p==x or q==y)
                assert not (h+g)%2
            if (x,y) == (-1,-k-1):
                assert h-g == 1 and (h+g)%2 == 1
            if (x,y) == (-1,-k-2):
                # The three other apex comparisons are strict at pair price -1.
                assert p>x and q>y and x+q>p+y and g<h
                assert max(x,y,x+y-1)<0
            tested += 1
    print("thin-control pairs", tested)

if __name__ == "__main__":
    lifted()
    crossings()
    residue()
    control()
