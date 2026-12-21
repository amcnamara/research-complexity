"""Exact finite controls for geometric-gap extrapolation."""
from fractions import Fraction as F
from itertools import product
from math import prod

sgn = (-1, 1)


def edge_chart(t, rho, orient):
    # Hidden stationary X, Y = orient*X*X', with iid refresh probability 1-rho.
    mu = 2*t/(1+t*t)
    sd = (1-t*t)/(1+t*t)
    assert sd*sd+mu*mu == 1
    def pi(x):
        return (1+x*mu)/2
    def f(x):
        return (x-mu)/sd
    def edge(x,z):
        return pi(x)*((1-rho)*pi(z)+rho*(x==z))
    def E(body):
        return sum(edge(x,z)*body(x,z,orient*x*z) for x,z in product(sgn,repeat=2))
    mean = E(lambda x,z,y:y)
    def b(x):
        return orient*(rho+(1-rho)*mu*x)
    def g(x):
        return (b(x)-mean)/(1-rho)
    for x in sgn:
        assert sum(edge(x,z) for z in sgn) == pi(x)
        assert g(x)-sum(edge(x,z)*g(z) for z in sgn)/pi(x) == b(x)-mean
    val = E(lambda x,z,y:(b(x)-mean)*f(x)**2)
    assert val == E(lambda x,z,y:g(z)*(f(z)**2-f(x)**2))
    assert val != 0
    assert E(lambda x,z,y:f(x)*f(z)) == rho
    cross = E(lambda x,z,y:y*f(x)*f(z))
    assert abs(cross)==1-(1-rho)*mu**2
    assert E(lambda x,z,y:(f(z)-orient*y*f(x))**2) == 2*(1-abs(cross))
    assert (rho-orient*mean)**2 <= 4*(1-abs(cross))


def corner(q,sign):
    # q^2 is the block length. Compare true entry and c=0 directly
    # with the normalized coupled second moment recursion.
    T = q*q
    mu = F(1,3)
    s = sign*(1-F(1,T))
    rho = mu*s + F(1,8*q)
    h,c = F(1,3*q), F(1,17*T)
    def pars(y):
        return ((1+mu*y)/2, y/(1+mu*y), (rho+s*y)/(1+mu*y))
    u2 = sum(p*u*u for p,u,v in map(pars,sgn))
    uv = sum(p*u*v for p,u,v in map(pars,sgn))
    v2 = sum(p*v*v for p,u,v in map(pars,sgn))
    assert v2 == s*s+(rho-mu*s)**2/(1-mu*mu)
    A,B,R = F(1), F(0), F(0)
    for _ in range(T):
        A,B,R = (A+h*h*u2*B,
                 c*c*u2*A+2*c*uv*R+v2*B,
                 (rho+c*h*u2)*R+h*uv*B)
    exact = [F(0)]*3
    entry = F(0)
    for w in product(sgn,repeat=T):
        x,z,p = F(1),F(0),F(1)
        for y in w:
            l,u,v=pars(y)
            x,z,p = x+h*u*z,c*u*x+v*z,p*l
        for j,v in enumerate([x*x,z*z,x*z]):
            exact[j]+=p*v
        entry+=p*abs(z)
    assert exact==[A,B,R]
    assert 0 < entry <= 4*q*c
    return 2**T


def mv(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)


def feedback(N, exponent):
    # Coordinate 2 (zero-based) is stable. Downward leakage to later
    # coordinates is tiny. Substantial return paths are present.
    d,j=6,2
    eps=F(1,2**exponent)
    a=[F(1),F(1,N),eps,2*eps,F(1,N),F(1,N)]
    b=[max(v,F(1,N)) for v in a]
    scales=[prod(a[k]/b[k] for k in range(i+1)) for i in range(d)]
    def letters(y):
        def cell(i,k):
            if i==k:
                return F(1,8) if k==j else F(1,4)
            if i<k:
                return F(y*(-1)**i,8)
            return prod(a[k+1:i+1])*F(y,12)
        return tuple(tuple(cell(i,k) for k in range(d)) for i in range(d))
    A={y:letters(y) for y in sgn}
    W={y:tuple(tuple(A[y][i][k]*scales[k]/scales[i] for k in range(d))
          for i in range(d)) for y in sgn}
    def advance(w,M,z):
        for y in w:
            z=mv(M[y],z)
        return z
    init=(F(1),)+(F(0),)*(d-1)
    last=F(0)
    feedback_seen=False
    for w in product(sgn,repeat=N):
        exact=advance(w,W,init)
        unscaled=advance(w,A,init)
        assert tuple(z*s for z,s in zip(exact,scales)) == unscaled
        trunc=init
        err=[F(0)]*d
        for t,y in enumerate(w):
            x=mv(W[y],trunc)
            trunc=x[:j+1]+(F(0),)*(d-j-1)
            discarded=tuple(u-v for u,v in zip(x,trunc))
            err=[u+v for u,v in zip(err,advance(w[t+1:],W,discarded))]
        assert tuple(u+v for u,v in zip(trunc,err)) == exact
        feedback_seen |= any(err[:j+1])
        last+=abs(exact[-1])
    assert feedback_seen and 0 < last <= N*b[j]*b[j+1]
    return 2**N


if __name__=='__main__':
    for k,rho,orient in product((6,12,40,500),[F(1,2),F(1,3),F(1,16)],sgn):
        edge_chart(F(1,2**k),rho,orient)
    print("nonreset Poisson charts",24)
    print("coupled corner words",sum(corner(q,s) for q,s in product((2,3),sgn)))
    print("feedback words",sum(feedback(n,k) for n,k in product((3,6),(8,80))))
