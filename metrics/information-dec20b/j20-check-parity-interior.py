"""CHECK of the two-flip entropy difference. Integer arithmetic only."""
from functools import lru_cache
from math import isqrt

S = 10**19
H = 10**28


def atanh2(a, b, n):
    """Return 2*atanh(a/b) rounded down termwise at scale H."""
    assert 0 <= 3*a <= b
    t = a*H//b
    square = t*t//H
    y = t
    acc = 0
    for k in range(n):
        acc += y//(2*k+1)
        y = y*square//H
    return 2*acc


# For 0 <= t <= 1/3 the error in each scaled power is < 5 units:
# rounding t^2 costs <= 3, and the induction gives 1+3+5/9 < 5.
# With n=32 at 1/3, or n=6 at 1/257, tail < 1/H.
table = [atanh2(i, 256+i, 32) for i in range(129)]
assert 3*H < 3**65 and 3*H < 257**13


@lru_cache(maxsize=262144)
def logfloor(x):
    """Integer lower bound for S*ln(x/S) with error < 3."""
    assert x > 0
    k = x.bit_length()-S.bit_length()
    if x << max(0, -k) < S << max(0, k):
        k -= 1
    assert abs(k) <= 100
    u, v = x << max(0, -k), S << max(0, k)
    i = (128*u)//v
    assert 128 <= i < 256
    a, b = 128*u-i*v, 128*u+i*v
    assert 257*a <= b
    return (k*table[-1]+table[i-128]+atanh2(a,b,6))*S//H - 1


class Box:
    __slots__ = ("lo", "hi")

    def __init__(self, a, b=None):
        self.lo = a
        self.hi = a if b is None else b
        assert self.lo <= self.hi

    def __add__(self, x):
        if type(x) is int:
            return Box(self.lo+S*x,self.hi+S*x)
        return Box(self.lo+x.lo,self.hi+x.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi,-self.lo)

    def __sub__(self, x):
        return self+(-x)

    def __rsub__(self, x):
        return x+(-self)

    def __mul__(self, x):
        if type(x) is int:
            return Box(self.lo*x,self.hi*x) if x>=0 else -self*(-x)
        vals = (self.lo*x.lo,self.lo*x.hi,self.hi*x.lo,self.hi*x.hi)
        return Box(min(vals)//S,-(-max(vals)//S))

    __rmul__ = __mul__

    def __truediv__(self, x):
        if type(x) is int:
            assert x>0
            return Box(self.lo//x,-(-self.hi//x))
        return self*x.inv()

    def inv(self):
        assert self.lo > 0
        return Box(S*S//self.hi,-(-S*S//self.lo))

    def __rtruediv__(self, x):
        return x*self.inv()

    def sqrt(self):
        return Box(isqrt(self.lo*S),1+isqrt(self.hi*S))

    def ln(self):
        return Box(logfloor(self.lo),logfloor(self.hi)+3)

    def mid(self):
        return Box((self.lo+self.hi)//2)

    def split(self):
        p=self.mid().lo
        return Box(self.lo,p), Box(p,self.hi)

    def __repr__(self):
        return f"[{self.lo},{self.hi}]/{S}"


def h(x):
    if not x.lo:
        assert x.hi <= S//4
        return Box(0,h(Box(x.hi)).hi) if x.hi else x
    return -x*x.ln()


def B(x):
    return h(x)+h(1-x)


one = Box(S)
C = (2*one).ln()
p = one/8
cap = 455*one/1000
# Direct bracket with opposite signs, scaled by S.
lo, hi = 107*S//1000, 108*S//1000
while hi-lo>1:
    r = (lo+hi)//2
    if 28*r*S**3 < 3*S**4+r**4:
        lo=r
    else:
        hi=r
z=Box(lo,hi)
m0=z*z*z/32
u=1/(32*z)
a=-z.ln()*(1+4*z*z*z*(1+z)/(1-z*z*z*z))/2
v=h(m0)+3*h(u)+4*h(p/4)+3*a/4


def prelim():
    rate=(2*C+B(p)+3*a/4-v)/C
    print("bits",rate)
    assert 36260687094*S < rate.lo*10**11 <= rate.hi*10**11 < 36260687095*S
    alpha, beta, gamma=1+u.ln()-a+v, 1+(p/4).ln()+a+v, a-v-m0.ln()-1
    assert min(alpha.lo,beta.lo,gamma.lo,(16*alpha-15*beta).lo,(8*beta-gamma).lo)>0
    assert ((292*one/1000).ln()-a+v).lo>0 and ((31*one/1000).ln()+a+v).lo>0
    b=37*one/100
    assert (2*C+B(b)+a*(1-2*b)-v).hi<0
    for j in range(740):
        b=Box(j*S//2000,(j+1)*S//2000)
        e=1-b
        def Z(x):
            return -4*x.ln()-4-2*(8/(b*b+e*e)).ln()+Box(max(0,(cap-2*b).hi))/x
        assert (2*Z(e/4)+Z(177*one/1000-b/4)).hi<0


def price(b,m):
    if b.lo < S//500:
        return Box(0)
    e=1-b
    # Subtracting h(x+y) loses accuracy. Use positive relative logs.
    L=2*e*b*C
    x,y=e*e/4,b*b
    g=x*(1+y/x).ln()+y*(1+x/y).ln()
    G=Box(min(g.lo,L.lo//2))
    assert G.lo>0
    # Any smaller common-parity floor works. Bound B(r) from below.
    r=(G/C)/(1+(1-2*G/C).sqrt())
    Bmax=B(Box(b.hi))
    difference=Bmax-B(r)
    assert difference.lo>0
    Y=Box(4*max(2*m.lo,354*S//1000-b.hi//2-(b.hi%2)))
    rmin=Box((m/e).lo)
    assert 0<rmin.lo<=S//4
    X=Box(e.lo)*C*(1-2*rmin)/(1/rmin-1).ln()
    t=Box(2*b.lo)
    # min(Y,(X+t)Y/(Y+t)) increases separately in X,Y,t.
    return Box(min(cap.lo, Y.lo, ((X+t)*Y/(Y+t)).lo,
                   ((L+G/3)/Bmax).lo, ((L-G)/difference).lo))


def terms(b,m):
    t=(1-b-m)/3
    A,U,W=6*m*t,6*t*t,3*b*b/8
    T=A+U+2*W
    s=2*W/T
    if 2*s.hi>=S:
        return None
    y=(1-2*s).sqrt()
    r=s/(1+y)
    return t,A,U,W,T,s,y,r


def value(b,m,c):
    t,A,U,W,T,s,y,r=terms(b,m)
    d=h(b)+2*b*C+h(m)+3*h(t)+a*(1-2*b)-v
    return (2-c)*d+2*T*B(r)+h(T)-h(A)-h(U)-2*h(W)


def gradient(b,m,c):
    t,A,U,W,T,s,y,r=terms(b,m)
    gp=((1-r)/r).ln()/y
    k=-2*(1-r).ln()-2*r*r*gp
    ca,cu,cw=k+(A/T).ln(),k+(U/T).ln(),s*gp
    dt=-2*m*ca-4*t*cu
    return ((2-c)*((4*t/b).ln()-2*a)+dt+3*b*cw/2,
            (2-c)*(t/m).ln()+dt+6*t*ca)


def main():
    prelim()
    cut=one/10**7
    b=p+cut*Box(-5*S,32*S)
    m=m0+Box(0,cut.hi)
    c=price(b,m)
    db,dm=gradient(b,m,c)
    assert max((dm-5*db).hi,(dm+32*db).hi)<0
    print("corner",c,dm-5*db,dm+32*db)
    # The weaker scalar test using only the opposite-parity order fails.
    b=18*one/100
    m=(1-b)/4
    w=b/4
    assert (m*(a-v-m.ln())+w*(-a-v-w.ln())).lo>0
    weak=value(b,m,2*b*(1-b)*C/B(b))
    full=value(b,m,price(b,m))
    print("control",weak,full)
    assert weak.lo>S//1000 and full.hi<0
    counts=[0,0,0]
    stack=[(Box(0,37*S//100),Box((m0+cut).lo,S//4),0)]
    while stack:
        b,m,d=stack.pop()
        assert d<90,(b,m)
        bl=max(b.lo,(p-5*(m-m0)).lo)
        bh=min(b.hi,(p+32*(m-m0)).hi,(1-4*m).hi)
        if bl>bh:
            counts[0]+=1
            continue
        b=Box(bl,bh)
        if terms(b,m) and b.lo>0:
            c=price(b,m)
            db,dm=gradient(b,m,c)
            bc,mc=b.mid(),m.mid()
            if (value(bc,mc,c)+(b-bc)*db+(m-mc)*dm).hi<0:
                counts[1]+=1
                continue
        elif b.hi<S//20 and terms(b,m) and value(b,m,Box(0)).hi<0:
            counts[2]+=1
            continue
        if b.hi-b.lo>m.hi-m.lo:
            stack.extend((z,m,d+1) for z in b.split())
        else:
            stack.extend((b,z,d+1) for z in m.split())
    print("empty, positive, touching zero",counts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    main()
