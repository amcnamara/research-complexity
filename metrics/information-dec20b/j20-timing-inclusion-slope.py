"""Check the small-displacement argument on channels with a null direction."""
from fractions import Fraction as F
from itertools import product
from math import log2

def rows(t, z, a):
    return [[(t if i%2==j else 1-t)*(1+(-1)**k*z)/2
             + (-1)**(i+j)*a
             for j,k in product(range(2),repeat=2)] for i in range(4)]

def residual(p, K, D):
    return [[d-k*sum(p[i]*D[i][j] for i in range(4))/F(1,4)
             for j,(d,k) in enumerate(zip(dx,kx))]
            for dx,kx in zip(D,K)]

def info(p,D):
    return sum(w*v*log2(float(v/sum(pi*r[j] for pi,r in zip(p,D))))
               for w,row in zip(p,D) for j,v in enumerate(row) if w*v)

def check_atoms():
    n = 0
    for t,z,a,m,u in product([F(3,4),F(5,8)], [F(0), F(1,4), F(7,8)],
                              [F(i,2**14) for i in range(-4,5)],
                              [F(1,4),F(1,128),F(1,1024)], [2,4,8]):
        p = [m,F(1,8),F(1,2)-m,F(3,8)]
        K = rows(t,0,0)
        D = rows(t,z,a)
        E = rows(t,z,u*a)
        assert all(sum(r)==1 and min(r)>0 for r in E)
        old,new = residual(p,K,D),residual(p,K,E)
        assert [[u*v for v in r] for r in old]==new
        # The null variation alone does not change channel information.
        assert abs(info(p,rows(t,z,0))-info(p,K))<1e-13
        def variation(D):
            return sum(w*(d-k)*log2(4*k) for w,x,y in zip(p,D,K)
                       for d,k in zip(x,y))
        assert abs(variation(E)-u*variation(D))<1e-13
        before = info(p,D)-info(p,K)-variation(D)
        after = info(p,E)-info(p,K)-variation(E)
        scale = min(f/e for r,s in zip(D,E) for e,f in zip(r,s))
        assert min(after,before)>-1e-13 and after*scale<=u*u*before+1e-12
        n += 1
    return n

def backup():
    n = 0
    for rho,q,mass,k,d in product([F(i,8) for i in range(1,8)],
        [F(i,16) for i in range(17)], [F(1,128),F(1,1024)],
        [F(i,8) for i in range(9)], [F(i,4) for i in range(5)]):
        if q and ((k==0 and d) or (k==1 and d!=1)):
            continue
        other = (rho-mass*q)/(1-mass)
        residual = k-mass*q*(d-k)/(rho-mass*q)
        assert 0<=residual<=1 and 0<other<1
        assert mass*q*d+(1-mass)*other*residual==rho*k
        n += 1
    return n

if __name__=='__main__':
    print('positive rows',check_atoms(),'moment controls',backup())
    for l in [200**j for j in range(60)]:
        assert 100*l-32*(l+1)>=36
