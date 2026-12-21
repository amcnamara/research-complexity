"""Short-cap audit. Decimal controls are numerical, finite-population identities exact."""
from decimal import Decimal as D, getcontext
from itertools import combinations
from fractions import Fraction as F
from math import comb
getcontext().prec = 62

def response(d,p,g):
    # omega = 4 asin(sqrt(p))^2
    z = sum(2*(4*p)**i/(i*i*comb(2*i,i)) for i in range(1,29))
    r = 2*z/(g+(g*g-4*z).sqrt())
    return (1-((-r*d).exp()*(g-r)-r*((r-g)*d).exp())/(g-2*r))/2

def ratio(d,p,g):
    return response(d,p,g)/response(1,p,g)

def test():
    masks = 0
    for n in (4,6,8,10,12):
        for k in range(1,n+1):
            sums = [sum(1 if i<n//2 else -1 for i in subset)
                    for subset in combinations(range(n),k)]
            assert sum(sums)==0 and F(sum(s*s for s in sums),len(sums))==F(k*(n-k),n-1)
            masks += len(sums)
    dets = means = aliases = 0
    g0 = D('1.5')
    h = D('1e-14')
    for n in (10**4,10**6,10**10):
        u = 1/D(n)
        goal = ratio(2,u,g0)
        for a in (D('.85'),D('1.15')):
            lo,hi = D(1),D(2)
            assert ratio(2,a*u,lo)>goal>ratio(2,a*u,hi)
            for _ in range(130):
                g = (lo+hi)/2
                if ratio(2,a*u,g)>goal:
                    lo = g
                else:
                    hi = g
            eta = D('.625')*response(1,u,g0)/response(1,a*u,g)
            assert D('.5')<eta<D('.75')
            gaps = [abs(eta*response(t,a*u,g)-D('.625')*response(t,u,g0)) for t in (1,2,3)]
            assert max(gaps[:2]) < u*D('1e-34') and gaps[2]>D('.001')*u*u
            aliases += 1
        for j in range(11):
            g = 1+D(j)/10
            for d in (3,5,10,100,int(D(n).sqrt())):
                def slopes(t):
                    return ((ratio(t,u+h,g)-ratio(t,u-h,g))/(2*h*t*d),
                            (ratio(t,u,g+h)-ratio(t,u,g-h))/(2*h*t))
                x,y = slopes(2)
                z,w = slopes(d)
                assert abs(x*w-y*z)>D('.0001')
                dets += 1
                q = [response(d,u*a,g)/a for a in (D('.85'),D('1.15'),D(1))]
                tau = d*u
                assert abs(q[0]+q[1]-2*q[2])<5*tau**3
                assert abs(q[0]-q[1])<5*tau**2
                means += 1
    print('masks, aliases, determinants, paired cancellations',masks,aliases,dets,means)

if __name__=='__main__':
    test()
