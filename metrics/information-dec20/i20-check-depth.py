"""Test mixed pasts, singular priors and unrelated list responses by enumeration."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import prod

letters = range(3)
binary = range(2)
pi = [F(1,3),F(2,3),F(0)]
A = [(F(1,2),0,F(1,2)),(0,F(1,4),F(3,4)),(0,0,1)]
B = [(F(4,5),0,F(1,5)),(0,F(2,3),F(1,3)),(0,0,1)]
sets = tuple(combinations(letters,2))


def marginal(d,key):
    out = defaultdict(F)
    for record,p in d.items():
        out[key(*record)] += p
    return dict(out)


def original():
    rows = defaultdict(F)
    for x,y in product(product(binary,repeat=3),product(letters,repeat=3)):
        p = prod(pi[i]*A[i][j] for i,j in zip(x,y))
        if not p:
            continue
        for c,r,s,h in product(binary,binary,sets,letters):
            # shared seed c, private message noise r, joint decoder mode h
            m = (x[0] if c else sum(x)%2) ^ r
            z = tuple(2 if h==2 else (h ^ (y[i] if y[i]!=2 else
                      m ^ int(s==(1,2)))) for i in s)
            rows[x,y,(c,m),s,z] += p*F(1,6)*[F(7,8),F(1,8)][r]*[F(1,2),F(1,4),F(1,4)][h]
    assert sum(rows.values()) == 1
    return rows


def tilt(rows):
    def key(x,y,t,s,z):
        return s,tuple(x[i] for i in s),z
    actual = marginal(rows,key)
    ideal = {k:prod(pi[a]*B[a][b] for a,b in zip(k[1],k[2]))/3 for k in actual}
    selected = {}
    for rec,p in rows.items():
        k = key(*rec)
        u = p*min(F(1),ideal[k]/actual[k])
        if u:
            selected[rec] = u
    mass = sum(selected.values())
    assert all(m == min(actual[k],ideal[k]) for k,m in marginal(selected,key).items())
    S = marginal(selected,lambda x,y,t,s,z:s)
    assert len(set(S.values())) > 1
    print("mass and selected set distribution",mass,[p/mass for p in S.values()])
    return {k:p/mass for k,p in selected.items()}


def densities(rows):
    # Compare exact posterior products to the full likelihood ratio.
    xy = marginal(rows,lambda x,y,t,s,z:(x,y))
    y0 = marginal(rows,lambda x,y,t,s,z:y)
    xyt = marginal(rows,lambda x,y,t,s,z:(x,y,t))
    yt = marginal(rows,lambda x,y,t,s,z:(y,t))
    ratio = {k:F(1) for k in xyt}
    for i in letters:
        h = marginal(rows,lambda x,y,t,s,z:(x[:i],y,t))
        hh = marginal(rows,lambda x,y,t,s,z:(x[:i+1],y,t))
        g = marginal(rows,lambda x,y,t,s,z:(x[:i],y[i:],t))
        gg = marginal(rows,lambda x,y,t,s,z:(x[:i+1],y[i:],t))
        for x,y,t in xyt:
            v = pi[x[i]]*A[x[i]][y[i]]/sum(pi[a]*A[a][y[i]] for a in letters)
            p = hh[x[:i+1],y,t]/h[x[:i],y,t]
            assert p == gg[x[:i+1],y[i:],t]/g[x[:i],y[i:],t]
            ratio[x,y,t] *= p/v
    assert all(ratio[x,y,t]*xy[x,y]*yt[y,t] == p*y0[y] for (x,y,t),p in xyt.items())


def maps(Q):
    pool = defaultdict(F)
    for (x,y,t,s,z),p in Q.items():
        for i,b in zip(s,z):
            u = s,i,t,x[:i],y[i+1:]
            pool[x[i],u,y[i],b] += p/2
    xu = marginal(pool,lambda x,u,y,b:(x,u))
    uy = marginal(pool,lambda x,u,y,b:(u,y))
    uyb = marginal(pool,lambda x,u,y,b:(u,y,b))
    px = marginal(pool,lambda x,u,y,b:x)
    assert all(B[x][b] for x,u,y,b in pool)
    before = [defaultdict(F) for _ in letters]
    for (x,u),p in xu.items():
        for f in product(letters,repeat=3):
            val = p/px[x]
            for y in letters:
                val *= uyb.get((u,y,f[y]),0)/uy[u,y] if (u,y) in uy else int(f[y]==0)
            if val:
                before[x][f] += val
    before[2][(2,2,2)] = F(1)
    after = [defaultdict(F) for _ in letters]
    bad = leak = F(0)
    for x in letters:
        for f,p in before[x].items():
            forbidden = sum(A[x][y] for y in letters if not B[x][f[y]])
            if forbidden:
                bad += pi[x]*p
                leak += pi[x]*p*forbidden
                after[x][(x,x,x)] += p
            else:
                after[x][f] += p
    assert 0 < bad <= 4*leak
    def report(law,x,z):
        return sum(p*A[x][y] for f,p in law.items() for y in letters if f[y]==z)
    rho = max(1-B[x][z]/v for x,z in product(letters,repeat=2)
              if (v:=report(after[x],x,z)))
    assert 0 < rho < 1
    for x in letters:
        row = after[x]
        correction = [B[x][z]-(1-rho)*report(row,x,z) for z in letters]
        assert min(correction) >= 0 and sum(correction) == rho
        fixed = defaultdict(F,{f:(1-rho)*p for f,p in row.items()})
        for z,a in enumerate(correction):
            fixed[z,z,z] += a
        assert all(report(fixed,x,z)==B[x][z] for z in letters)
    print("pooled cells, leakage, discarded maps, mixture",len(pool),float(leak),float(bad),float(rho))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    rows = original()
    densities(rows)
    maps(tilt(rows))
