"""Integer and rational checks of equal spectra and distinct limiting tasks."""
from fractions import Fraction as F
from math import comb, erf, sqrt
from itertools import product

def check(k):
    ns = 10*k
    d = F(1,2**(3*k))
    r = 1-2*d
    v = 1-r*r
    diag2 = (1-F(1,k**3)-F(2,ns))/k
    assert diag2 > 0
    assert k*diag2 + 2*F(1,ns) + F(1,k**3) == 1
    assert (k*v)**2*diag2 < F(1,4*k**4)
    a,b = ((F(2*h-ns,ns),F(2*j-ns,ns)) for h,j in ((ns,5*k),(8*k,9*k)))
    assert a == (1,0) and b == (F(3,5),F(4,5))
    assert all(r*r*(h*h+j*j) == r*r for h,j in (a,b))
    spec = F(1,k**3) + 2*v/ns + k*v*v*diag2
    assert spec < F(2,k**3)
    # Compare signed distances from both endpoints, with the rigorous
    # upper bound on the small common centering offset.
    mass = [0,0]
    for u,w in product((-1,1),repeat=2):
        for h in range(k+1):
            z = 2*h-k
            for t,(g,j) in enumerate((a,b)):
                y = g*u+j*w+F(z,k*k)
                yes = (u*z < 0 if t == 0 else u != w)
                assert (abs(y) <= 1) == yes
                assert (abs(y+F(1,2*k*k)) <= 1) == yes
                if yes:
                    mass[t] += comb(k,h)
            assert (u*z<0) == (-u*z>0)
    assert mass == [2**(k+1)]*2
    return 8*(k+1)

def projection():
    # Moving affine interval after a noisy centered head projection.
    # Enumerate all words and discrete mean-zero, variance-one noise.
    total = 0
    for z in product((-1,1),repeat=4):
        x,y,u,v = z
        mx,my,mu,mv = F(1,5),F(-2,5),F(1,2),F(3,4)
        drift = x*my+y*mx-2*mx*my+(u*mv+v*mu-2*mu*mv)/7
        val = x*y-mx*my+(u*v-mu*mv)/7
        assert drift+(x-mx)*(y-my)+(u-mu)*(v-mv)/7 == val
        for a,b in product((-1,1),repeat=2):
            head=(x-mx+F(a,2))*(y-my+F(b,2))
            assert (abs(drift+head)<=1) == (-1-head<=drift<=1-head)
            total+=1
    return total

if __name__ == "__main__":
    print("integer threshold tests",sum(check(k) for k in range(5,206,2)))
    print("projection tests",projection())
    gap=erf(1/sqrt(2))-erf(.5/sqrt(2))
    assert .299 < gap < .300
    print("normal gap",gap)
