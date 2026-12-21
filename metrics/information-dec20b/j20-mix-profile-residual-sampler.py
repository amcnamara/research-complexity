"""Residual sampler. Only the standard library and the adjacent address code are needed.
The caller supplies separate fresh functions bits(k) for each phase.
The diagnostics use short deterministic streams and do not certify mixing.
"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
from importlib.util import spec_from_file_location, module_from_spec

spec=spec_from_file_location("head",Path(__file__).with_name("j20-mix-profile-deployment.py"))
head=module_from_spec(spec)
spec.loader.exec_module(head)
dot,mv,logceil=head.dot,head.mv,head.logceil
b=F(12,7)
alpha=F(60,49)


def tr(A):
    return [list(v) for v in zip(*A)]


def mm(A,B):
    return [[dot(row,col) for col in zip(*B)] for row in A]


def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def diff(A,B):
    return [[a-b for a,b in zip(u,v)] for u,v in zip(A,B)]


def inverse(A):
    n=len(A)
    C=[list(v)+e for v,e in zip(A,eye(n))]
    for i in range(n):
        j=next(j for j in range(i,n) if C[j][i])
        C[i],C[j]=C[j],C[i]
        C[i]=[a/C[i][i] for a in C[i]]
        for k in range(n):
            if k!=i:
                C[k]=[a-C[k][i]*z for a,z in zip(C[k],C[i])]
    return [v[n:] for v in C]


def split(A,r):
    n=len(A)
    I=eye(n)
    D=[[16*r*t for t in row] for row in mm(A,tr(A))]
    Q=I
    s=(n+6)*logceil(2*n)
    while s:
        if s%2:
            Q=mm(D,Q)
        D=mm(D,D)
        s//=2
    T=inverse([[x+y for x,y in zip(u,v)] for u,v in zip(I,Q)])
    cols=tr(diff(I,T))
    basis=[]
    for _ in range(r):
        v=max(cols,key=lambda c:dot(c,c))
        t=dot(v,v)
        if not t:
            raise ValueError("promised rank missing")
        basis.append(v)
        nxt=[]
        for u in cols:
            z=dot(u,v)/t
            nxt.append([x-z*y for x,y in zip(u,v)])
        cols=nxt
    # Rational orthogonal frame normalization as in head.frame.
    U,_=head.frame(tr(basis))
    L=[[dot(u,v)/dot(u,u) for v in zip(*A)] for u in U]
    C=mm(tr(U),L)
    V,S=head.frame(tr(L))
    return U,V,tr(S),diff(A,C)


def accept_weight(taper,g,M,p):
    """Return 2^p times a rounded taper * min(exp(g),M)/M."""
    den=1<<p
    y=head.expneg(abs(g),p)
    val=F(y,den*M) if g<=0 else F(den,max(den,M*y))
    return int(taper*val*den)


class Residual(head.Code):
    def __init__(self,A,r,epsilon):
        A=[list(map(F,row)) for row in A]
        n=self.n=len(A)
        self.e=e=F(epsilon)
        assert 0<e<=F(1,4) and 1<=r<=n
        assert all(len(u)==n for u in A) and sum(dot(u,u) for u in A)==1
        self.rank=r
        self.r=2*r
        U,V,S,B=split(A,r)
        self.S,self.tail=S,B
        self.U=[u+[0]*n for u in U]+[[0]*n+v for v in V]
        self.radius=1+logceil(1024/e)
        self.sigma=s=F(1,1<<logceil(65536/e))
        self.beta=beta=int(1/(s*s))
        self.b=k=(logceil(16384*r/e)+19)//20
        self.q=q=1<<(4*k)
        self.blocks=[head.rule(min(k,r-i),k) for i in range(0,r,k)]*2
        self.H=ceil(2**24*r/(s*e**2))
        self.pin=[i for i,c in enumerate(zip(*self.U)) if dot(c,c)*4*beta**2>1]
        self.free=sorted(set(range(2*n))-set(self.pin))
        self.M=M=ceil(4096/e)
        self.B=trials=ceil(128*M/e)
        self.R=R=2*logceil(2**20*r*trials/e)
        m=len(self.free)
        self.K=K=1 if m==1 else 2*m*((2+beta)*m+2+logceil(32/e))
        self.p=8*logceil(2**20*(1+2*n+2*r+q+k+R+trials+M+K)/e)
        self.width=1+len(self.blocks)*4*k+4*r+self.H+len(self.pin)

    def score(self,w):
        return dot(w[:self.rank],mv(self.S,w[self.rank:]))

    def trial(self,bits):
        raw=head.fair(2*self.n,bits)
        t=[u/self.sigma for u in mv(self.U,raw)]
        js,z=[],[]
        for a in self.blocks:
            j,v=self.sample_block(t[len(z):len(z)+len(a)],a,bits)
            js.append(j)
            z.extend(v)
        if sum(map(abs,z))>self.H:
            return None
        h=self.score(self.restore(js,z))
        w=min(1,max(0,self.radius-abs(h)))
        residual=dot(raw[:self.n],mv(self.tail,raw[self.n:]))
        if bits(self.p)<accept_weight(w,-alpha*h*h-b*h*residual,self.M,self.p):
            return self.pack(js,z,[raw[i] for i in self.pin])
        return None

    def address(self,bits):
        for _ in range(self.B):
            label=self.trial(bits)
            if label is not None:
                return label
        return '0'

    def field(self,x,i,w,cols,h):
        # Requires x[i]=0. Half log odds.
        base=self.beta*dot(cols[i],[u-v for u,v in zip(w,mv(self.U,x))])
        if i<self.n:
            cross=dot(self.tail[i],x[self.n:])
        else:
            cross=dot([v[i-self.n] for v in self.tail],x[:self.n])
        return base-b*h*cross

    def decode(self,a,bits):
        if a[0]=='0':
            return head.fair(2*self.n,bits)
        w,pins=self.unpack(a)
        h=self.score(w)
        x=[0]*(2*self.n)
        for i,u in zip(self.pin,pins):
            x[i]=u
        cols=tr(self.U)
        start=[self.field(x,i,w,cols,h) for i in self.free]
        for i,v in zip(self.free,start):
            x[i]=1 if v>=0 else -1
        m=len(self.free)
        for _ in range(self.K):
            i=self.free[(bits(self.p)*m)>>self.p]
            x[i]=0
            u=self.field(x,i,w,cols,h)
            rare=head.draw([1<<self.p,head.expneg(2*abs(u),self.p)],self.p,bits)
            x[i]=(1 if u>=0 else -1)*(1-2*rare)
        return x

def checks():
    from decimal import Decimal,localcontext
    from itertools import product
    def n2(A):
        return sum(dot(v,v) for v in A)
    def scaled(A,q):
        return [[t*q for t in u] for u in A]
    # Scalar rational family. Exact singular values a,d,d,d.
    n=4
    signs=[1,-1,1,-1]
    Proj=[[F(x*y,4) for x in signs] for y in signs]
    I=eye(n)
    t=F(1,4096)
    a=(1-3*t*t)/(1+3*t*t)
    d=2*t/(1+3*t*t)
    target=scaled(Proj,a)
    A=diff(target,scaled(diff(Proj,I),d))
    assert n2(A)==1 and all(v!=0 for row in A for v in row)
    e=F(1,4)
    enc=Residual(A,1,e)
    dec=Residual(A,1,e)
    U,V,S,B=split(A,1)
    C=mm(tr(U),mm(S,V))
    assert C==diff(A,B)
    assert n2(diff(C,target))<F(1,n**8)
    assert n2(B)<F(1,(16*enc.radius)**2)
    # Deterministic arithmetic probe of one valid accepting branch.
    invocations=[]
    def coins(k):
        if k==1:
            return 1
        invocations.append(k)
        return 1<<(k-1) if len(invocations)<=4 else 0
    label=enc.address(coins)
    assert len(invocations)==5 and label!='0'
    assert dec.decode(label,lambda k:0)==[1]*8
    print("interface",len(label),"bits, conditioning input n",n)
    # Check exact local field agrees with the joint signed score,
    # even before high-leverage spins are pinned.
    def score(x,w,h):
        u=mv(enc.U,x)
        return -F(enc.beta,2)*sum((a-c)**2 for a,c in zip(u,w))-b*h*dot(x[:n],mv(B,x[n:]))
    cases=0
    for w in ((F(1,4),F(-1,3)),(F(2,3),F(3,4))):
        h=enc.score(w)
        for i in range(2*n):
            for z in product((-1,1),repeat=2*n-1):
                def fill(v):
                    return z[:i]+(v,)+z[i:]
                odds=score(fill(1),w,h)-score(fill(-1),w,h)
                assert odds==2*dec.field(fill(0),i,w,tr(enc.U),h)
                cases+=1
    print("posterior fields",cases)
    # Check the clipping coin at both signs of the log tilt.
    count=0
    with localcontext() as ctx:
        ctx.prec=120
        for p in (64,128,256):
            for m in (1,37,2**16):
                for num in range(-50,51):
                    g=F(num,3)
                    est=Decimal(accept_weight(F(2,3),g,m,p))/(1<<p)
                    true=Decimal(2)/3*min(1,(Decimal(num)/3).exp()/m)
                    assert abs(est-true)<=Decimal(2*m+1)/(1<<p)
                    count+=1
    print("clip comparisons",count)
    # Exact growing-rank promises with rational spectral projectors.
    # A has head rank r=3u² and tail rank (u²−1)², n their sum.
    # Head σ=1/(2u), tail σ=1/(2(u²−1)). Dense rational frames
    # are possible via Householder conjugation.
    for u in range(16,81):
        r=3*u*u
        n=r+(u*u-1)**2
        x,y=F(1,2*u),F(1,2*(u*u-1))
        assert r*x*x==F(3,4) and (n-r)*y*y==F(1,4)
        assert 16*r*x*x>=2 and 16*r*y*y<=F(1,2)
        assert n*y*y<1 and 2*enc.radius*y<=F(1,8)
    print("promised spectra",65)


if __name__=="__main__":
    checks()
