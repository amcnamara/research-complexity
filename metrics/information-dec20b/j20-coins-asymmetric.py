"""Finite checks for the asymmetric report lower bounds. Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import prod, sqrt, cos, sin, atan, tan
from random import Random

rng=Random(7)
alphabet=(0,1,-1)


def exact(n,p,q):
    r=p/(1-p)
    signs=list(product((1,-1),repeat=n))
    words=list(product(alphabet,repeat=n))
    sets=list(product((0,1),repeat=n))
    status={0:-r,1:F(1),-1:F(1)}
    norm2=(r*r+2)/3
    rows={}
    tests=0
    for x in signs:
        P=[{0:1-p,x[i]:p*(1-q),-x[i]:p*q} for i in range(n)]
        f={w:F(rng.randrange(-13,14)) for w in signs}
        for y in sorted(words,key=lambda y:y.count(0)):
            if 0 not in y:
                continue
            i=y.index(0)
            f[y]=-sum(P[i][w]*f[y[:i]+(w,)+y[i+1:]] for w in (1,-1))/(1-p)
        scale=max(map(abs,f.values()))
        f={y:v/scale for y,v in f.items()}
        for i in range(n):
            for y in words:
                if y[i]==0:
                    assert not sum(P[i][w]*f[y[:i]+(w,)+y[i+1:]] for w in alphabet)
        rows[x]=f
        for uniform in (False,True):
            obs=[dict.fromkeys(alphabet,F(1,3))]*n if uniform else P
            basis=[]
            for i in range(n):
                y={w:w-(1-2*q)*x[i] if w else F(0) for w in alphabet}
                if uniform:
                    d=sum(status[w]*y[w] for w in alphabet)/(3*norm2)
                    y={w:y[w]-d*status[w] for w in alphabet}
                basis.append((status,y))
            a={}
            for S in sets:
                U=[basis[i][S[i]] for i in range(n)]
                coeff=sum(f[y]*prod(obs[i][w]*U[i][w] for i,w in enumerate(y))
                          for y in words)
                weight=prod(sum(obs[i][w]*U[i][w]**2 for w in alphabet)
                            for i in range(n))
                a[S]=coeff**2/weight
            assert sum(a.values())==sum(f[y]**2*prod(obs[i][w] for i,w in enumerate(y))
                                         for y in words)
            for D in sets:
                k=sum(D)
                hit=lambda S:sum(i*j for i,j in zip(S,D))
                avoid=sum(a[S] for S in sets if not hit(S))
                if uniform:
                    # Subtract (1/8)*P before normalizing the common vector.
                    sub={w:status[w]/3-P[0][w]/8 for w in alphabet}
                    assert sub[0]<0<min(sub[1],sub[-1])
                    base=sum(map(abs,sub.values()))**2/norm2
                    assert base<1 and avoid<=base**k
                else:
                    assert avoid<=r**(-k)
                    assert sum(a[S]*(1-p)**(-hit(S)) for S in sets)<=r**k
                tests+=1
    # Different inputs have tensor inner product bounded by weighted avoidance.
    d={}
    for x in (1,-1):
        y={w:w-(1-2*q)*x if w else F(0) for w in alphabet}
        c=sum(status[w]*y[w] for w in alphabet)/(3*norm2)
        d[x]={w:y[w]-c*status[w] for w in alphabet}
    cosine2=sum(d[1][w]*d[-1][w] for w in alphabet)**2/prod(
        sum(a*a for a in u.values()) for u in d.values())
    assert cosine2<1
    gamma=(1+cosine2)/2  # rational upper bound by AM-GM
    for x,f in rows.items():
        for xp,g in rows.items():
            j=sum(u!=v for u,v in zip(x,xp))
            inner=sum(f[y]*g[y] for y in words)/len(words)
            assert abs(inner)<=(gamma+(1-gamma)*base)**j
    return tests,len(rows)**2


def rounding():
    tests=0
    for q,delta in product((.1,.25,.375),(1e-5,1e-6,1e-7)):
        eta=1e-5
        rho=1-2*q
        r=(.5+delta)/(.5-delta)
        radius=4*sqrt(eta*delta)
        for x,s in product((1,-1),repeat=2):
            a=(1+rho*x)/2
            for _ in range(48):
                h,u,v=[1-rng.random()*eta*delta for _ in range(3)]
                # Locate each endpoint by projecting on the mean.
                mean=h/r
                diff2=(a*u*u+(1-a)*v*v-mean**2)/(a*(1-a))
                dx=(u*u-v*v-(1-2*a)*diff2)/(2*mean)
                dy=s*sqrt(diff2-dx*dx)
                for w,t in ((1,u),(-1,v)):
                    c=1-a if w==1 else -a
                    ang=atan(c*dy/(mean+c*dx))
                    err=abs(ang-s*c*sqrt(8*delta/(a*(1-a))))
                    assert err<radius/32
                    rad=t/(1+eta*delta)
                    assert cos(radius)/cos(err)<=rad<=cos(radius/2)/cos(radius/2-err)
                    tests+=1
    return tests


def square():
    tests=valid=0
    for x,y in product((1,-1),repeat=2):
        q=.25
        theta=.12
        psi=atan((1-2*q)*tan(theta))
        for signs in product((1,-1),repeat=6):
            a,b=signs[:3],signs[3:]
            step=lambda v,w,s: -complex(cos(theta*w-psi*v),s*sin(theta*w-psi*v))
            consistent=all(abs(step(x,u,a[0])*step(y,v,b[u])-
                               step(y,v,b[0])*step(x,u,a[v]))<1e-10
                           for u,v in product((1,-1),repeat=2))
            assert consistent==(len(set(a))==len(set(b))==1)
            tests+=1
            valid+=consistent
    return tests,valid


if __name__=="__main__":
    out=[exact(n,p,q) for n in (2,3,4) for p,q in
         ((F(51,100),F(1,4)),(F(11,20),F(1,5)))]
    print("exact support and pair tests",*map(sum,zip(*out)))
    print("rounding endpoints",rounding(),"orientation squares",square())
