"""Exact moment recovery when the leaf anchor misses a direction."""
from fractions import Fraction as F
from itertools import product


def sign(s):
    return (1,s[0],s[1],s[0]*s[1])


def dual(k):
    # A and B are independent prefix signs. Then A is repeated and
    # B is repeated with a tiny positive chance of flipping.
    t = F(1,2**k)
    lam = t
    points = list(product((-1,1),repeat=2))
    def row(u,s):
        return (u[0]==s[0])*((1-t) if u[1]==s[1] else t)
    assert min(row(u,s)*4 for u,s in product(points, repeat=2)
               if row(u,s)>0)==4*t
    # Four original leaf columns (one, first sign, zero, zero).
    # Add a small spurious coordinate and rotate the first pair.
    def anchor(s):
        return (1,s[0],0,0)
    r = [(F(3,5),F(-4,5),0,0),(F(4,5),F(3,5),0,0),
         (0,0,t*t,0),(0,0,0,0)]
    true_gram = (1,1,0,0)
    vals = (1,1,t**4,0)
    assert max(abs(a-b) for a,b in zip(true_gram,vals)) <= lam
    def gram(f,g,i,j):
        return sum(row(u,s)*row(u,b)*f(s)[i]*g(b)[j]
                   for u,s,b in product(points,repeat=3))/4

    def future(s):
        _,a,b,ab = sign(s)
        return (b, b+t*a, 1-ab, a)
    def mean(i,j):
        return sum(sign(u)[i]*row(u,s)*future(s)[j]
                   for u,s in product(points,repeat=2))/4
    # The estimator has arbitrary first coordinates outside the true image.
    est = [(1,0,1,0), (0,1,-1,1), (1,2,-2,1), (0,1,0,1)]
    def mixed(i,j):
        return sum(r[i][l]*gram(anchor,future,l,j)
                   for l in range(4))/(vals[i]+lam)
    def projected(i,j):
        return (r[i][0]*mean(0,j)+r[i][1]*mean(1,j))/(1+lam)
    assert all(gram(anchor, future,i,0)==0 for i in range(4))
    assert gram(future, future,0,0)==(1-2*t)**2
    for j,l in product(range(4),repeat=2):
        observed = gram(future,future,j,l)+sum(
            est[i][j]*est[i][l]-est[i][j]*mixed(i,l)-est[i][l]*mixed(i,j)
            for i in range(4))
        direct = sum((projected(i,j)-est[i][j])*(projected(i,l)-est[i][l])
                     for i in range(4))+sum(
            mean(i,j)*mean(i,l)*(1-(1+lam)**-2 if i<2 else 1)
            for i in range(4))
        assert observed==direct


def progress():
    # Compare the exact multiplicative step to a rational tangent lower bound.
    cnt = 0
    for m in (3,10,10**3,10**12):
        step = F(1,m**50)
        for z in (0,F(1,4),1,10,m**16):
            ratio = 1-step+step*z
            assert step*(F(z,2)-2) <= 1-1/ratio
            cnt += 1
    return cnt


if __name__ == "__main__":
    for j in (3,17,127,511):
        dual(j)
    print("exact matrix entries",4*16,"progress controls",progress())
