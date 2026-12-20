"""Ordered matrix test. Pure Python. Exact signs and numeric two-by-two matrices."""
from itertools import product
from math import sin, cos, atan, asin, tan, sqrt, ceil
from cmath import exp

I=(1,0,0,1)
A=(0,1,1,0)
B=(1,0,0,-1)
C=(0,-1j,1j,0)
axes=(A,B,C)
letters=(0,1,-1)
signs=(1,-1)


def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))
                 for i,j in product(range(2),repeat=2))


def lin(a,b,x,y):
    return tuple(x*r+y*s for r,s in zip(a,b))


def dist(a,b):
    return max(abs(x-y) for x,y in zip(a,b))


def adj(a):
    return tuple(a[j].conjugate() for j in (0,2,1,3))


def rotate(h,t):
    return lin(I,h,cos(t),1j*sin(t))


def angles(q,delta,x):
    r=(.5+delta)/(.5-delta)
    rho=1-2*q
    theta=asin(sqrt((1-r**(-2))/(1-rho*rho)))
    psi=atan(rho*tan(theta))
    return {w:theta*w-psi*x for w in signs}


def columns(q,delta,x,h):
    t=angles(q,delta,x)
    return {0:(-1,0,0,-1),1:rotate(h,t[1]),-1:rotate(h,t[-1])}


def local():
    count=0
    for q,delta in product((.15,.25,.35),(.01,.001,.0001,.00001)):
        p=.5+delta
        ell=ceil(2/delta)
        for x,h in product(signs,axes):
            col=columns(q,delta,x,h)
            mean=lin(col[x],col[-x],1-q,q)
            assert dist(lin(mean,col[0],p,1-p),(0,)*4)<1e-10
            t=angles(q,delta,x)
            phi=1-p+p*((1-q)*exp(2j*t[x])+q*exp(2j*t[-x]))
            assert abs(phi)**ell<.2
            eps=.03
            for w in signs:
                c=cos(t[w])
                s=sin(t[w])/(1-eps)
                plus,minus=lin(I,h,c,1j*s),lin(I,h,c,-1j*s)
                assert dist(lin(plus,minus,1-eps/2,eps/2),col[w])<1e-10
                assert dist(mul(adj(plus),plus),tuple((c*c+s*s)*x for x in I))<1e-10
                count+=1
    return count


def skipped():
    count=0
    for x in product(signs,repeat=4):
        cols=[columns(.25,.012,x[i],axes[(x[(i+1)%4]+i)%3]) for i in range(4)]
        for y in product(letters,repeat=4):
            original=I
            for m,w in zip(cols,y):
                original=mul(m[w],original)
            for marked in product((0,1),repeat=4):
                prefix=active=I
                for j in range(4):
                    m=cols[j][y[j]]
                    if marked[j]:
                        active=mul(mul(mul(adj(prefix),m),prefix),active)
                    else:
                        prefix=mul(m,prefix)
                assert dist(original,mul(prefix,active))<1e-10
                count+=1
    return count


def parity(g,s,t):
    return (-1)**sum(((t>>i)&1)*(s%(1<<(i+1))).bit_count() for i in range(g))


def signs_test():
    pairs=0
    for g in range(1,8):
        width=2**g
        M=[[parity(g,s,t) for t in range(width)] for s in range(width)]
        for s,row in enumerate(M):
            for v,other in enumerate(M):
                assert sum(a*b for a,b in zip(row,other))==width*(s==v)
                pairs+=1
            for t,sig in enumerate(row):
                a=I
                for j in range(g):
                    if s&(1<<j):
                        a=mul(A,a)
                    if t&(1<<j):
                        a=mul(B,a)
                assert (a[0],a[2])==((0,sig) if s.bit_count()%2 else (sig,0))
    return pairs


def mixed():
    trials=0
    for q,delta,c in product((.15,.25,.35),(.001,.0001,.00001),(.01,.1,.5)):
        p=.5+delta
        r=p/(1-p)
        v=ceil(1/delta)
        factor=(1-c*delta)**v
        slack=r**(-v)
        mu0=((1+2*slack)/(3*factor)-slack)/(1-slack)
        mu1=1/(3*factor)-(r*(1-q))**v
        assert mu0+2*mu1>1
        trials+=1
    return trials


if __name__=="__main__":
    print("rounded displays",local(),"subsequences",skipped())
    print("exact sign comparisons",signs_test(),"mixed-norm contradictions",mixed())
