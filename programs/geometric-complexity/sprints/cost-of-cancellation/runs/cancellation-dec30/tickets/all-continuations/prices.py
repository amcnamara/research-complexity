"""Finite exact checks on the three- and four-label fractional bodies."""
from itertools import combinations, product
from readout import data, vertices, slacks, read, rank


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def strip(y, rows, vs, fs, order):
    """Two calls per row to the finite support table. Entries are scaled."""
    h = M = max(dot(v,y) for v in vs)
    costs = [h-dot(v,y) for v in vs]
    lam = [0]*len(rows)
    for l in order:
        def probe(t):
            return max(t*f[l]-c for c,f in zip(costs,fs))
        a = 1 if len(rows[l]) == 1 else 2
        d = probe(M)
        assert d % (2*a) == 0
        u = M - d//(2*a)
        r = probe(u)
        assert r % a == 0
        lam[l] = u-r//a
        assert lam[l] >= 0
        new = [c-lam[l]*f[l] for c,f in zip(costs,fs)]
        assert min(new) == 0
        assert all(d == 0 for c,d in zip(costs,new) if not c)
        assert any(f[l] and not c for f,c in zip(fs,new))
        costs = new
    assert set(costs) == {0} and sum(lam) == h
    assert all(x+sum(m*r.get(i,0) for m,r in zip(lam,rows)) == 0
               for i,x in enumerate(y))
    return lam


def signals(b, lam):
    """Positive tag means that an equality is proved by positive weights."""
    edges, rows = data(b)
    signs = (-1, 1)
    literals = list(product(range(b+1),signs))
    cap = {(i,j):0 for i in literals for j in literals}

    def edge(i,j,s,w):  # t_i = s*t_j, with the last extra coordinate fixed to 1
        for a in signs:
            u, v = (i,a), (j,s*a)
            cap[u,v] = cap[v,u] = max(cap[u,v], w)
    for l in range(2*b):
        i, a = next(iter(rows[l].items()))
        edge(i,b,-a,lam[l])
    for k,(i,j) in enumerate(edges):
        first = 2*b+4*k
        for l,r in combinations(range(first,first+4),2):
            a,c = rows[l][i],rows[l][j]
            w = min(lam[l],lam[r])
            if a == rows[r][i]:
                edge(i,b,-a,w)
            elif c == rows[r][j]:
                edge(j,b,-c,w)
            else:
                edge(i,j,-a*c,w)
    for k in literals:
        for i in literals:
            for j in literals:
                cap[i,j] = max(cap[i,j],min(cap[i,k],cap[k,j]))
    tags = []
    for i in range(b):
        tags.append({-1:cap[(i,1),(b,-1)], 0:cap[(i,1),(i,-1)], 1:cap[(i,1),(b,1)]})
    for k,(i,j) in enumerate(edges):
        vals = {-1:0,0:0,1:0}
        for l in range(2*b+4*k,2*b+4*k+4):
            a,c = rows[l][i],rows[l][j]
            for x,z in product((-1,0,1),repeat=2):
                value = -a*c*(1+a*x+c*z)
                if value in vals:
                    vals[value] = max(vals[value], min(lam[l],tags[i][x],tags[j][z]))
        tags.append(vals)
    assert all(sum(x>0 for x in t.values()) == 1 for t in tags)
    decoded = tuple(next(a for a,x in t.items() if x) for t in tags)
    P = []
    for r in rows:
        P.append(max([0]+[min(tags[i][x] for i,x in zip(r,word))
                   for word in product((-1,0,1),repeat=len(r)) if 1+dot(r.values(),word)>0]))
    nodes = [max(t[1],t[-1])-t[0] for t in tags[:b]]
    controls = [t[1]-t[-1] for t in tags[:b]]
    for k,(i,j) in enumerate(edges,b):
        controls.append(max(min(tags[k][s], tags[i][a], tags[j][c])
                        for a,c,s in product((-1,0,1),repeat=3) if s*(abs(a)+abs(c)-1)>0)
                      - max(min(tags[k][s], tags[i][a], tags[j][c])
                        for a,c,s in product((-1,0,1),repeat=3) if s*(abs(a)+abs(c)-1)<0))
    return decoded,P,nodes,controls


def literal_check(b, y, h):
    """Exhaust all doubled cuts to compare the scalar value, no flow routine."""
    edges, _ = data(b)
    u = [2*y[i]-2*sum(y[k] for k,e in enumerate(edges,b) if i in e) for i in range(b)]
    shift = sum(y[b:])-sum(y[:b])
    arcs = []
    for k,(i,j) in enumerate(edges,b):
        p,n = max(0,4*y[k]),max(0,-4*y[k])
        u[i] += p
        arcs += [(i,j,p//2),(b+j,b+i,p//2),(i,b+j,n//2),(j,b+i,n//2)]
    shift += sum(max(0,x) for x in u)
    def cost(a):
        terms = sum(abs(x)//2*((1-a[i]+a[b+i]) if x>0 else (a[i]+1-a[b+i]))
                    for i,x in enumerate(u))
        return terms+sum(w*a[i]*(1-a[j]) for i,j,w in arcs)
    assert shift-min(map(cost,product((0,1),repeat=2*b))) == h


def check(b):
    edges, rows = data(b)
    vs = list(vertices(b))
    fs = [slacks(rows,v) for v in vs]
    prices = list(product((-1,0,1),repeat=6)) if b == 3 else vs
    d = b + len(edges)
    # A small generic perturbation of each objective, on an integer scale.
    base = 1024
    extra = [tuple(base**d*x+base**k for k,x in enumerate(v)) for v in prices]
    unique = n = skipped = 0
    for idx,price in enumerate(prices + extra):
        y = [x*8**len(rows) for x in price]
        scores = [dot(v,y) for v in vs]
        h = max(scores)
        literal_check(b,y,h)
        win = scores.count(h) == 1
        unique += win
        assert win or idx < len(prices)
        for order in [range(len(rows)),reversed(range(len(rows)))]:
            lam = strip(y,rows,vs,fs,order)
            if rank([[r.get(i,0) for i in range(d)] for r,m in zip(rows,lam) if m]) < d:
                assert idx < len(prices)
                skipped += win
                continue
            assert win
            v, tag, node, g = signals(b, lam)
            assert v == vs[scores.index(h)]
            assert all(bool(p)==bool(f) for p,f in zip(tag,slacks(rows,v)))
            for bit in (0,1):
                read(b, v, y, lam, tag, node, g, lambda _: bit)
                n += 1
    print(b, "prices", 2*len(prices), "unique", unique, "deficient unique certificates", skipped, "tapes", n,
          "doubled cuts", 2*len(prices)*4**b)


if __name__ == "__main__":
    check(3)
    check(4)
