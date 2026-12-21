"""Two separate algorithms for the Gaussian profile. All table choices are
deterministic. The caller supplies a fresh getrandbits(k) function at each end.
The random.Random calls in checks are reproducible tests, not a common seed.
"""
from fractions import Fraction as F
from math import ceil, floor
from functools import lru_cache
from itertools import product
from random import Random


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def mv(A, x):
    return [dot(row,x) for row in A]


def logceil(x):
    return (ceil(x)-1).bit_length()


def frame(A):
    """Rational rows of norms in (1/2,1]. U.T V = A."""
    U=[]
    for col in zip(*A):
        v=list(map(F,col))
        for row in U:
            d=dot(v,row)/dot(row,row)
            v=[x-d*y for x,y in zip(v,row)]
        a=dot(v,v)
        if a:
            shift=F(1)
            while a>1:
                a/=4
                shift/=2
            while a<=F(1,4):
                a*=4
                shift*=2
            U.append([shift*x for x in v])
    V=[[dot(u,col)/dot(u,u) for col in zip(*A)] for u in U]
    return U,V


def frequencies(d,b):
    if not d:
        yield ()
    else:
        for j in range(-b,b+1):
            for u in frequencies(d-1,b-abs(j)):
                yield (j,)+u


@lru_cache(None)
def rule(d,b):
    q=1<<(4*b)
    a=[]
    for i in range(d):
        constraints=[(dot(v[:-1],a)%q,v[-1])
                     for v in frequencies(i+1,b) if v[-1]]
        a.append(next(z for z in range(q)
                      if all((u+w*z)%q for u,w in constraints)))
    return tuple(a)


def expneg(x,p):
    """Integer weight for exp(-x) times 2^p, absolute probability error <=2^(1-p)."""
    assert x>=0
    if x>=p:
        return 0
    l=p+2*logceil(p)+4
    h=p+l+8
    u=(1<<h)-ceil(x*(1<<(h-l)))
    for _ in range(l):
        u=u*u>>h
    return u>>(h-p)


def draw(weights,p,bits):
    z=(bits(p)*sum(weights))>>p
    for i,a in enumerate(weights):
        z-=a
        if z<0:
            return i
    raise AssertionError("zero mass")


def coin(cost,p,bits):
    return bits(p)<expneg(cost,p)


def fair(n,bits):
    return [2*bits(1)-1 for _ in range(n)]


class Code:
    def __init__(self,A,epsilon):
        self.e=F(epsilon)
        assert 0<self.e<=F(1,4)
        self.U,self.V=frame(A)
        self.r=r=len(self.U)
        self.n=n=len(A)
        assert n and r and all(len(row)==n for row in A)
        assert sum(F(v)**2 for row in A for v in row)==1
        self.sigma=s=F(1,1<<logceil(128/self.e))
        self.beta=beta=int(1/(s*s))
        self.b=b=(logceil(2048*r/self.e)+19)//20
        self.q=q=1<<(4*b)
        self.blocks=[rule(min(b,r-i),b) for i in range(0,r,b)]
        self.H=ceil(2048*r/(s*self.e))
        self.pin=[i for i,c in enumerate(zip(*self.U))
                  if dot(c,c)*4*beta**2>1]
        self.free=sorted(set(range(n))-set(self.pin))
        self.B=B=ceil(64/self.e)
        self.L=L=ceil(128/self.e)
        self.R=R=2*logceil(65536*r*B/self.e)
        m=len(self.free)
        self.K=K=1 if m==1 else 2*m*((1+beta)*m+2+logceil(16/self.e))
        self.p=8*logceil(65536*(1+n+r+q+b+R+B+L+K)/self.e)
        self.width=1+len(self.blocks)*4*b+2*r+self.H+len(self.pin)

    def sample_block(self,center,a,bits):
        """Center in lattice units. Sum over the cyclic index first."""
        p,q,R=self.p,self.q,self.R
        def tables(j):
            for c,v in zip(center,a):
                t=c-F(j*v%q,q)
                start=floor(t)-R
                yield start,[expneg((z-t)**2/2,p)
                             for z in range(start,start+2*R+1)]
        weights=[]
        for j in range(q):
            mass=1
            for _,u in tables(j):
                mass*=sum(u)
            weights.append(mass)
        j=draw(weights,p,bits)
        return j,[k+draw(u,p,bits) for k,u in tables(j)]

    def restore(self,js,z):
        d=[F(j*v%self.q,self.q) for j,a in zip(js,self.blocks) for v in a]
        return [self.sigma*(v+h) for v,h in zip(z,d)]

    def pack(self,js,z,pins):
        a='1'+''.join(format(j,'0%db'%(4*self.b)) for j in js)
        a+=''.join(str(int(i<0))+'1'*abs(i)+'0' for i in z)
        a+=''.join(str(int(x>0)) for x in pins)
        assert len(a)<=self.width
        return a  # right zero padding to self.width is implicit

    def unpack(self,a):
        assert len(a)<=self.width and a[0]=='1'
        i=1
        js=[]
        for _ in self.blocks:
            js.append(int(a[i:i+4*self.b],2))
            i+=4*self.b
        z=[]
        for _ in range(self.r):
            neg=int(a[i])
            j=a.index('0',i+1)
            z.append((1-2*neg)*(j-i-1))
            i=j+1
        pins=[2*int(c)-1 for c in a[i:i+len(self.pin)]]
        return self.restore(js,z),pins

    def address(self,bits):
        for _ in range(self.B):
            x=fair(self.n,bits)
            center=[u/self.sigma for u in mv(self.U,x)]
            js,z=[],[]
            for a in self.blocks:
                j,v=self.sample_block(center[len(z):len(z)+len(a)],a,bits)
                js.append(j)
                z.extend(v)
            if sum(map(abs,z))>self.H:
                continue
            w=self.restore(js,z)
            y=fair(self.n,bits)
            if coin(dot(w,mv(self.V,y))**2/2,self.p,bits):
                return self.pack(js,z,[x[i] for i in self.pin])
        return '0'

    def sample_x(self,w,pins,bits):
        x=[0]*self.n
        for i,u in zip(self.pin,pins):
            x[i]=u
        if not self.free:
            return x
        cols=list(zip(*self.U))
        target=[u-v for u,v in zip(w,mv(self.U,x))]
        for i in self.free:
            x[i]=1 if dot(cols[i],target)>=0 else -1
        m=len(self.free)
        for _ in range(self.K):
            i=self.free[(bits(self.p)*m)>>self.p]
            x[i]=0
            h=self.beta*dot(cols[i],[u-v for u,v in zip(w,mv(self.U,x))])
            small=expneg(2*abs(h),self.p)
            rare=draw([1<<self.p,small],self.p,bits)
            x[i]=(1 if h>=0 else -1)*(1-2*rare)
        return x

    def decode(self,a,bits):
        if a[0]=='0':
            return fair(2*self.n,bits)
        w,pins=self.unpack(a)
        x=self.sample_x(w,pins,bits)
        for _ in range(self.L):
            y=fair(self.n,bits)
            if coin(dot(w,mv(self.V,y))**2/2,self.p,bits):
                return x+y
        return x+fair(self.n,bits)

def checks():
    from math import exp, pi
    from decimal import Decimal, localcontext
    freq=errors=0
    for b in range(1,7):
        q=1<<(4*b)
        for d in range(1,b+1):
            a=rule(d,b)
            for v in frequencies(d,b):
                if any(v):
                    assert dot(a,v)%q
                    freq+=1
    with localcontext() as ctx:
        ctx.prec=155
        for p in (8,20,128,256):
            for i in range(101):
                x=F(i*p,99)
                val=Decimal(expneg(x,p))/Decimal(1<<p)
                target=(-Decimal(x.numerator)/x.denominator).exp()
                assert abs(val-target)<=Decimal(2)/Decimal(1<<p)
                errors+=1
    print("dual exclusions",freq,"exponential checks",errors)

    # Actual finite block mass and translated first and second moments.
    # b=2 suffices for this grid probe. Sum all cyclic shifts.
    a=rule(2,2)
    q=256
    worst=0
    for m in range(17):
        center=[m/17,(m*m%17)/17]
        mass=first=second=0.
        for j in range(q):
            def moments(k):
                t=center[k]-(j*a[k]%q)/q
                return [sum((z-t)**i*exp(-.5*(z-t)**2) for z in range(-12,13))
                        for i in range(3)]
            u,v=moments(0),moments(1)
            mass+=u[0]*v[0]
            first+=u[1]*v[0]+v[1]*u[0]
            second+=u[2]*v[0]+v[2]*u[0]+2*u[1]*v[1]
        worst=max(worst,abs(mass/(2*pi*q)-1),abs(first/mass),abs(second/mass-2))
    assert worst<1.e-12
    print("grid probe max numerical error",worst)

    # Rebuild the code from A between address selection and decoding.
    # Both shared matrices and lookups are deterministic.
    e=F(1,4)
    aseed=Random(71)
    dseed=Random(592)
    m=2**22
    skinny=[[F(m*m-1,m*m+1),0],[F(2*m,m*m+1),0]]
    def dense(n,r,s):
        def sign(i,j):
            return (-1)**((i&j).bit_count())
        return [[F(sum(sign(i,k)*sign(j,k) for k in range(r)),n*s)
                 for j in range(n)] for i in range(n)]
    for A in (skinny,dense(4,1,1),dense(16,9,3)):
        enc=Code(A,e)
        assert [[dot(u,v) for v in zip(*enc.V)] for u in zip(*enc.U)]==A
        assert all(F(1,4)<dot(u,u)<=1 for u in enc.U)
        assert all(dot(u,v)==0 for i,u in enumerate(enc.U) for v in enc.U[:i])
        if A==skinny:
            assert enc.pin==[0] and enc.K==1
        else:
            assert all(t for row in A for t in row)
        address=enc.address(aseed.getrandbits)
        assert address[0]=='1'
        dec=Code(A,e)
        out=dec.decode(address,dseed.getrandbits)
        w,pins=dec.unpack(address)
        assert [out[i] for i in enc.pin]==pins
        assert len(out)==2*len(A) and all(abs(x)==1 for x in out)
        print("separate interfaces",enc.n,enc.r,"free",len(enc.free),"bits",len(address))

    # Compressed check of an unpinned dense Walsh family. Do not
    # allocate the exponentially large matrices. The diagonal of U.T U
    # is at most the diagonal r/n of the orthogonal projection.
    e0=F(1,20)
    beta=1<<(2*logceil(128/e0))
    for j in range(30,46):
        n=2**(4*j)
        r=(2**j-1)**2
        assert r%2 and 4*beta**2*r<=n
        delta=F(r,n)
        assert beta*delta+beta**3*delta**2<=F(5,16)
        b=(logceil(2048*r/e0)+19)//20
        assert 4*b*ceil(F(r,b))<=8*r
    print("unpinned compressed Walsh inequalities",16)

    # Exact small model for the unnormalized accepted-label identity,
    # including labels of arbitrarily small mass.
    mass=online=bad=F(0)
    for j in range(1,61):
        a=[F(1,2**(j+1)),F(1,2**(2*j+1))]
        b=[F(1,3**j),F(1,5**j)]
        p=sum(a)*sum(b)/4
        mass+=p
        success=sum(b)/2
        bad+=p*(1-success)**512
        for u,v in product(a,b):
            assert p*u/sum(a)*v/sum(b)==u*v/4
            online+=u*v/4
    assert mass==online and bad<=F(1,513)
    print("exact toy label identities",240)


if __name__ == "__main__":
    checks()
