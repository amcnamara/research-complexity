"""Independent row/column construction. Work in doubled price units."""
from itertools import product
from fractions import Fraction

def words(n):
    return list(product((0, 1), repeat=n))

def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))

def dist(a, b):
    return sum(x != y for x, y in zip(a, b, strict=True))

def elementary(mask, x, y, u):
    q = dot(mask, x)-u
    return q*(q+1)//2 - q*y

def prices(path, m, L, h, A, j):
    # j zero based, terminal step of this row, G is not a terminal step
    d = len(A)
    U = (1 << d.bit_length())-1
    M = d+U+2
    R = d*(2*M+2*U)
    kappa = 2*d+2*U+1
    lam = [[L**((h-g)*(m+1)+j-v) if g < h or v <= j else 0
            for v in range(m)] for g in range(h+1)]
    mu = [L**((h-g)*(m+1)+j-m) if g < h else 0 for g in range(h+1)]
    twice = [sum(lam[g])+2*mu[g] for g in range(h+1)]
    c = twice[h]
    dev = A != path[h]
    row = {}
    for g in range(h+1):
        if g == h and dev:
            break
        for v in range(m):
            row['known',g,v] = 2*lam[g][v]
        row['close',g] = 2*mu[g]
        for i in range(d):
            row['box',g,i] = 2*M*twice[g]
        row['earliest',g] = R*(twice[g]-dev*c)
        row['other',g] = R*twice[g]
    if dev:
        gap = 2*dist(A, path[h])-1
        row['early',h] = R*c*gap
        row['late',h] = R*c*(gap-1)
        for v in range(m):
            row['base',h,v] = 2*lam[h][v]
        for i, p in enumerate(A):
            row['refund',h,i,p] = c
            row['reserve',i,p] = (2*M-kappa)*c
            for v in range(d):
                row['data',i,p,v,A[v]] = c
            row['mask',i,p] = c
            row['register',i,p] = 2*c
            row['empty',i,p] = c
            for v in range(m):
                row['payload',i,p,v] = lam[h][v]
    assert min(row.values()) >= 0
    # Direct evaluation at all columns, with no reference to product labels.
    branch = path[:h] + (A,)
    def actual(B, flags, x, y, u):
        total = 0
        for g, target in enumerate(branch):
            q = dot(target, x)-u[g]
            total += sum(a*(q*(q+1)-2*q*b) for a,b in zip(lam[g],y,strict=True))
            total += 2*mu[g]*q*q
            total += 2*M*twice[g]*dist(target,B[g])
            delta = 2*dist(target,path[g])-1
            total += R*twice[g]*(delta*flags[g]-min(delta,0))
        return total
    return row, c, actual

def column(path, B, flags, x, y, u):
    d = len(x)
    n = len(path)
    U = (1 << d.bit_length())-1
    M = d+U+2
    first = next((g for g in range(n) if not flags[g]), n)
    V = B[first] if first < n else (0,)*d
    star = u[first] if first < n else 0
    b = dot(V, x)
    col = {}
    for h, mask in enumerate(path):
        for v, bit in enumerate(y):
            col['known',h,v] = elementary(mask, x, bit, u[h])
            col['base',h,v] = elementary(V, x, bit, u[h])
        col['close',h] = (dot(mask, x)-u[h])**2
        for i in range(d):
            col['box',h,i] = mask[i] != B[h][i]
            for p in (0, 1):
                col['refund',h,i,p] = (h != first)*(
                    2*M+2*U+2*M*(int(B[h][i] != p)-int(V[i] != p))
                    +2*(p-V[i])*x[i]*(star-u[h]))
        col['earliest',h] = first == h
        col['other',h] = not flags[h] and first != h
        col['early',h] = flags[h] and first < h
        col['late',h] = first > h
    for i, val in enumerate(V):
        p = 1-val
        s = (p-val)*x[i]
        col['reserve',i,p] = 1
        for v in range(d):
            for e in (0, 1):
                col['data',i,p,v,e] = 1+s*e*x[v]
        col['mask',i,p] = d-s*b
        col['register',i,p] = U+s*(b-star)
        col['empty',i,p] = (not any(y))*(1+s)
        for v, bit in enumerate(y):
            col['payload',i,p,v] = any(y)*(1+s*(1-2*bit))
    assert min(col.values()) >= 0
    return col

def all_columns():
    d = m = t = 2
    U = 3
    masks = words(d)
    n = 0
    for path, L in [(((1,0),(0,1)), 2), (((0,0),(1,1)), 5)]:
        rows = [prices(path,m,L,h,A,j)
                for h,A,j in product(range(t),masks,range(m))]
        keys = set().union(*(r.keys() for r, _, _ in rows))
        assert len(keys) <= t*(2*m+3*d+5)+2*d*(2*d+4+m)
        for B, flags, x, y, u in product(product(masks, repeat=t),words(t),
                                         masks,words(m),product(range(U+1),repeat=t)):
            col = column(path,B,flags,x,y,u)
            for row, _, actual in rows:
                z = sum(val * col.get(key,0) for key,val in row.items())
                assert z == actual(B,flags,x,y,u)
                n += 1
    print(n, "full entries with independently varying flags, box labels and words")

def matched_columns():
    d, m, t = 3, 2, 3
    masks = words(d)
    points = [x for x in masks if sum(x) <= 2]
    empty = (0,)*d
    vectors = {}
    tables = 0
    for path, L in [(((0,0,0),(1,1,0),(1,0,1)),2), (((1,1,1),(0,0,1),(0,1,0)),7)]:
        for h, A, Y, j in product(range(t), masks, masks, range(m)):
            if A == path[h] or Y == path[h] or A == Y:
                continue
            row, c, actual = prices(path,m,L,h,A,j)
            for suffix in (empty, (1,)*d):
                B = path[:h]+(Y,)+(suffix,)*(t-h-1)
                flags = tuple(u == v for u,v in zip(path,B,strict=True))
                differences = {}
                for x in points:
                    y = (0,)*m
                    u = tuple(dot(v,x) for v in B)
                    col = column(path,B,flags,x,y,u)
                    pay = {k:r*col[k] for k,r in row.items() if r and col.get(k,0)}
                    assert sum(pay.values()) == actual(B,flags,x,y,u)
                    assert set(k[0] for k in pay) <= {'reserve','data','mask','register','empty'}
                    assert any(k[0] == 'reserve' and val >= 2 for k,val in pay.items())
                    normalized = {k:Fraction(val,c) for k,val in pay.items()}
                    assert vectors.setdefault((A,Y,x), normalized) == normalized
                    differences[x] = sum(pay.values())
                for i,jj in ((0,1),(0,2),(1,2)):
                    e = tuple(int(v == i) for v in range(d))
                    f = tuple(int(v == jj) for v in range(d))
                    ef = tuple(a+b for a,b in zip(e,f,strict=True))
                    value = differences[ef]-differences[e]-differences[f]+differences[empty]
                    assert value == 2*c*(A[i]-Y[i])*(A[jj]-Y[jj])
                tables += 1
    print(tables, "off-path tests with identical normalized payments for identical mask pairs")

def segments():
    # Read singletons and pairs by Boolean differences at zero.
    cases = 0
    for d in range(1,7):
        for P, A in product(words(d),repeat=2):
            for y in (0,1):
                for close in (False,True):
                    def coef(z):
                        return z*z if close else z*(z+1)//2 - y*z
                    hi, lo = coef(-2), coef(-1)
                    pairs = [coef(i-2)-hi-coef(i) for i in A]
                    basic = hi-2*lo
                    scale = 2 if close else 1
                    assert basic == scale
                    assert all(basic+v == scale*(1-2*a)
                               for v,a in zip(pairs,A,strict=True))
                    twice_flag = (2*sum(P)-1)*basic + sum((2*p-1)*v
                                     for p,v in zip(P,pairs,strict=True))
                    assert twice_flag == scale*(2*dist(P,A)-1)
                    cases += 1
    print(cases, "flag and balanced bit readings including closing prices")

def scaled_physical_blocks():
    # Actual layout. Compare all nine entries of repeated physical minors.
    n = 24
    d = 2*(n//6)
    r = d.bit_length()
    m, t, scale = n//3, n//(3*r), n**9
    points = [x for x in words(d) if sum(x) <= 2]
    N = len(points)
    pairs = [(0,1),(0,2),(1,2)]
    path = ((0,)*d, (1,)*d)
    cases = 0
    tables = 0
    for tag in (1, 3, 7):
        Y = tuple(int(i >= 4 and (tag >> (i-4)) & 1) for i in range(d))
        for h, j in product(range(t), range(m)):
            B = path[:h]+(Y,)+path[h+1:]
            flags = tuple(int(v == p) for v,p in zip(B,path,strict=True))
            cols = [column(path,B,flags,x,(0,)*m,tuple(dot(q,x) for q in B))
                    for x in points]
            for pair in pairs:
                A = tuple(int(Y[i] or i == 3 or i in pair) for i in range(d))
                row, c, _ = prices(path,m,3,h,A,j)
                assert sum(A[i] and not Y[i] for i in range(d)) == 3
                for a,b in pairs:
                    k = ('data',a,1,b,1)
                    val = scale * row.get(k,0)*sum(z.get(k,0) for z in cols)
                    assert val == scale*c*(N+1)*(pair == (a,b))
                    cases += 1
                for x,col in zip(points,cols,strict=True):
                    u = tuple(dot(q,x) for q in B)
                    report = sum(v*col.get(k,0) for k,v in row.items())
                    gap = dot(A,x)-u[h]
                    whole = c*(scale*(gap*(gap+1)+6*(d+(1 << r)-1+2))+3)
                    toggle = c*sum(A[i] and not B[h][i] for i in range(d))
                    assert scale*report + toggle == whole
                    reserve = ('reserve',3,1)
                    assert row[reserve]*col[reserve]*scale >= 2
            tables += 1
    print(tables, "scaled common minors,", cases, "entries in doubled units times sample count")

def toggles():
    # Compare the complete changed target point with the additive displacement.
    from itertools import combinations
    cases = 0
    d, r, m = 3, 2, 2
    y0 = d
    low = d+m+r
    for P, A, x, j in product(words(d), words(d), words(d), range(m)):
        if dot(A,x):
            continue
        earlier = [d+m+i for i in range(r) if dot(P,x) >> i & 1]
        data = [i for i,v in enumerate(x) if v]
        old = data+earlier+[y0+j]
        new = old+[low]
        def coords(on):
            return {(i,) for i in on} | {tuple(sorted(k)) for k in combinations(on,2)}
        D = {(low,), (y0+j,low)}
        turned_off = {(i,low) for i in data+earlier}
        assert coords(new)-coords(old) == D | turned_off
        assert not coords(old)-coords(new)
        for v in range(m):
            for start in words(d):
                def f(on):
                    z = sum(start[i] for i in range(d) if i in on)-int(low in on)
                    return z*(z+1)//2-z*int(y0+v in on)
                def mixed(i):
                    return f({i,low})-f({i})-f({low})+f(set())
                assert f({low})+mixed(y0+j) == (v == j)
                assert all(-mixed(i) == start[i] for i in range(d))
                assert all(mixed(i) == 0 for i in earlier)
                cases += 1
    print(cases, "probe shifts and segment readings")

if __name__ == '__main__':
    segments()
    all_columns()
    matched_columns()
    scaled_physical_blocks()
    toggles()
