"""Pointwise likelihood tests without logarithms on a singular experiment."""
from fractions import Fraction as F
from itertools import product
from math import prod
from collections import defaultdict

pi = (F(1,3), F(2,3), F(0))
A = ((F(1,2),F(1,2)), (F(0),F(1)), (F(1),F(0)))
B = ((F(1,2), F(0), F(1,2)), (F(0), F(2,3), F(1,3)), (F(0), F(1), F(0)))
xs, ys, zs = range(3), range(2), range(3)
py = [sum(pi[x]*A[x][y] for x in xs) for y in ys]


def marginal(p,*keys):
    q = defaultdict(F)
    for atom,m in p.items():
        q[tuple(atom[i] for i in keys)] += m
    return q


def local(a,i):
    X,Y,J,Z = a
    return X[i], Y[i], (i,J,X[:i],Y[i+1:]), Z[i]


def simulate(n):
    p = defaultdict(F)
    for X,Y,c,m,k in product(product(ys,repeat=n), product(ys,repeat=n), ys,ys,ys):
        # Shared fair bit c, message m is noisy parity, private decoder bit k.
        mass = prod(pi[x]*A[x][y] for x,y in zip(X,Y))/2
        if not mass:
            continue
        mass *= F(3 if (sum(X)+c)%2 == m else 1,4)*F(k+1,3)
        parity = (sum(Y)+c+m+k)%2
        Z = tuple(2 if (y+m+k+i)%3 == 0 else parity ^ y for i,y in enumerate(Y))
        p[X,Y,(c,m),Z] += mass
    assert sum(p.values()) == 1
    return p


def audit(n, restrict):
    p = simulate(n)
    pxz = marginal(p,0,3)
    q = {}
    for a,u in p.items():
        X,Y,(c,m),Z = a
        if restrict and (sum(Y)+c+X[0])%2:
            continue
        target = prod(pi[x]*B[x][z] for x,z in zip(X,Z))
        if target:
            q[a] = u*min(F(1),target/pxz[X,Z])
    alpha = sum(q.values())
    assert 0 < alpha < 1
    q = {a:u/alpha for a,u in q.items()}
    assert all(alpha*u <= p[a] for a,u in q.items())
    assert all(alpha*u <= prod(pi[x]*B[x][z] for x,z in zip(X,Z))
               for (X,Z),u in marginal(q,0,3).items())
    seed = defaultdict(F)
    h = defaultdict(F)
    for a,u in q.items():
        seed[a[0],a[2][0]] += u
        for i in range(n):
            h[local(a,i)] += u/n
    Xq,Yq = (marginal(q,i) for i in range(2))
    total_zero = sum(m for (x,c),m in seed.items() if c == 0)
    assert any(seed[x,0] != total_zero*r for (x,),r in Xq.items())
    XY,XJ,YJ,YJZ = [marginal(q,*t) for t in [(0,1),(0,2),(1,2),(1,2,3)]]
    PX,PXJ,PYJ,PYJZ = [marginal(p,*t) for t in [(0,),(0,2),(1,2),(1,2,3)]]
    hx,hxy,hy,hxu,hyu,hyuz,hxyu = [marginal(h,*t) for t in
        [(0,),(0,1),(1,),(0,2),(1,2),(1,2,3),(0,1,2)]]
    post, prefix = defaultdict(F), defaultdict(F)
    for (X,Y,J,Z),v in q.items():
        for i in range(n+1):
            post[X[:i],J,Y,Z] += v
            prefix[X[:i],J,Y] += v
    XYJ = marginal(q,0,1,2)
    assert any(u*YJ[Y,J] != XYJ[X,Y,J]*YJZ[Y,J,Z] for (X,Y,J,Z),u in q.items())
    for a,v in q.items():
        X,Y,J,Z = a
        lhs = v/p[a]
        extra = (Xq[X,]/prod(hx[x,] for x in X)
                 *XJ[X,J]/Xq[X,]*PX[X,]/PXJ[X,J]
                 *YJZ[Y,J,Z]/YJ[Y,J]*PYJ[Y,J]/PYJZ[Y,J,Z])
        charge = Yq[Y,]/prod(py[y] for y in Y)
        for i in range(n):
            x,y,u,z = local(a,i)
            R = pi[x]*A[x][y]*hxu[x,u]/hx[x,]*hyuz[y,u,z]/hyu[y,u]
            extra *= (h[x,y,u,z]/R) * (post[X[:i+1],J,Y,Z]/post[X[:i],J,Y,Z])
            extra /= h[x,y,u,z]/hyuz[y,u,z]
            charge *= prefix[X[:i+1],J,Y]/prefix[X[:i],J,Y]
            charge *= (hxyu[x,y,u]/hyu[y,u])/(hxy[x,y]/hy[y,])
            charge *= (hxy[x,y]/hy[y,])/(pi[x]*A[x][y]/py[y])
            charge /= hxyu[x,y,u]/hyu[y,u]
        assert extra == lhs
        assert charge == XY[X,Y]/prod(pi[x]*A[x][y] for x,y in zip(X,Y)) * (
            (XYJ[X,Y,J]/XY[X,Y])/(YJ[Y,J]/Yq[Y,]))
    deleted,leak,lam = repair(alpha,hx,hxu,hyu,hyuz)
    print(n, "slice", restrict, "records", len(q), "mass", alpha,
          "removed", float(deleted), "forbidden", float(leak), "mix", float(lam))
    return leak


def repair(alpha,hx,hxu,hyu,hyuz):
    maps = list(product(zs,repeat=2))
    deleted = leak = F(0)
    repaired = {}
    for x in xs:
        dist = defaultdict(F)
        if pi[x]:
            for (a,u),v in hxu.items():
                if a != x:
                    continue
                for f in maps:
                    w = v/hx[x,]
                    for y in ys:
                        # Arbitrary completion at unseen decoder cells.
                        w *= hyuz[y,u,f[y]]/hyu[y,u] if hyu[y,u] else F(f[y]==0)
                    dist[f] += w
        else:
            for z in zs:
                dist[z,z] = B[x][z]
        assert sum(dist.values()) == 1
        for f in maps:
            failure = sum(A[x][y] for y in ys if not B[x][f[y]])
            if failure:
                deleted += pi[x]*dist[f]
                leak += pi[x]*dist[f]*failure
                g = next(z for z in zs if B[x][z])
                dist[g,g] += dist[f]
                dist[f] = F(0)
        repaired[x] = dist
    assert deleted/2 <= leak <= 1-alpha

    def evaluate(x,d):
        return [sum(d[f]*A[x][y] for f in maps for y in ys if f[y]==z)
                for z in zs]

    D = {x:evaluate(x,repaired[x]) for x in xs}
    assert all(not D[x][z] or B[x][z] for x in xs for z in zs)
    lam = max([F(0)]+[1-B[x][z]/D[x][z] for x in xs for z in zs if D[x][z]])
    for x in xs:
        d = {f:(1-lam)*repaired[x][f] for f in maps}
        for z in zs:
            d[z,z] += B[x][z]-(1-lam)*D[x][z]
        assert min(d.values()) >= 0 and sum(d.values()) == 1
        assert evaluate(x,d) == list(B[x])
    return deleted,leak,lam


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    assert sum(audit(n,s) for n in (2,3,4) for s in (False,True)) > 0
