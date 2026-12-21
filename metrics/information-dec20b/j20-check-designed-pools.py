"""Exact finite smoothing and group-overlap controls for designed pools."""
from fractions import Fraction as F
from math import comb


def fair(n, j):
    return F(comb(n,j),2**n) if 0<=j<=n else F(0)


def difference(n,j,h):
    return sum((-1)**(h-k)*comb(h,k)*fair(n,j-k) for k in range(h+1))


def gram(n):
    eta=F(1,n**10)
    mats=[[F(0) for j in range(7)] for i in range(7)]
    direct=[F(0)]*7
    for j in range(n+7):
        rho=(1-eta)*fair(n,j)+eta*fair(n+6,j)
        col=[difference(n,j,h) for h in range(7)]
        for h in range(7):
            if j<=n+h:
                direct[h]+=col[h]**2/fair(n+h,j)
            for k in range(7):
                mats[h][k]+=col[h]*col[k]/rho
    for h in range(7):
        assert direct[h]==F(4**h,comb(n+h,h))
        for k in range(7):
            mats[h][k]=-mats[h][k]
        mats[h][h]+=F(128,n)**h if h else 1+4*eta
    # Strict positivity of the remaining quadratic form by Schur complements.
    for h in range(7):
        if mats[h][h]<=0:
            return False
        for j in range(h+1,7):
            for k in range(h+1,7):
                mats[j][k]-=mats[h][j]*mats[h][k]/mats[h][h]

    return True


def moments(k):
    return F(99,100*112*4)*(F(48,2**(k-1))+F(64,4**(k-1))-4-F(108,3**(k-1)))


def group(k):
    n,s,G=16*k**3,16*k,k**2
    M=4*G
    lam=F(100*M,n)
    assert M**3<=n**2
    assert F(4,s)+F(4*(G-1),n-s)==F(1,2*k)<=lam
    active=99*s//100
    assert active*100==99*s
    # All active rows in one group see the same four small records.
    # Count one degree-four collision per group, dropping the common C^4.
    square=G*(active*moments(4)/4)**2/s**4
    assert square==(F(99,100)*moments(4)/64)**2
    assert square<M*lam**2
    # Axis one alone: repeats r^2 u v and r^2 u v w.
    # The latter has three four-term precursors (omit u, v or w)
    # plus the square-free precursor with coefficient 0.
    u4=-moments(4)/4
    u5=-moments(5)/5
    p5=u5-3*u4/4
    assert p5!=u5 and p5+3*u4/4==u5
    # Compare common reference cost on all small and large counts.
    assert (12*G*(F(1,(s//600)**10)+F(1,((n-s)//600)**10)))<F(1,k**3)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    assert all(moments(j)==0 for j in (1,2,3))
    assert moments(4)==-F(99,44800)
    assert not gram(8)  # A trial constant need not work at very short lengths.
    for n in (96,100,120,128,140,160):
        assert gram(n)
    for k in (3000,30000,300000):
        group(k)
    print("6 positive Gram differences, 3 compressed repeated designs")
