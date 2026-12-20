"""Exact small common-word experiments, including an impossible observation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations
from math import comb, prod


def tv(a,b):
    return sum(abs(a[k]-b[k]) for k in a.keys() | b.keys())/2


def square(a):
    return Counter({(i,j): p*q for i,p in a.items() for j,q in a.items()})


def run(n):
    pi = (F(1,3),F(2,3))
    obs = ((F(1,2),0,F(1,2),0),(0,F(2,3),F(1,3),0))
    base = {(x,y): pi[x]*obs[x][y] for x,y in product(range(2),range(4))}
    q = [sum(base[x,y] for x in range(2)) for y in range(4)]
    actual,mix = Counter(),Counter()
    signed = Counter()
    cost = F(0)
    cases = 0
    for word in product([k for k,p in base.items() if p], repeat=n):
        x,y = zip(*word)
        for tape in range(2):
            w = prod(base[k] for k in word)/2
            msg = (sum(x) > n//2) ^ tape
            v = tuple((msg+sum(y)+y[i]+i+tape*i)%2 for i in range(n))
            p = Counter({k:F(t,n) for k,t in Counter(zip(x,v)).items()})
            yz = Counter(zip(y,v))
            def k(a,b):
                return F(yz[a,b],y.count(a)) if a in y else F(b==0)
            target,post = Counter(),Counter()
            for a,b in product(range(2),repeat=2):
                target[a,b] = sum(base[a,h]*k(h,b) for h in range(4))
                post[a,b] = sum(base[a,h]*yz[h,b]/(q[h]*n) for h in range(4) if q[h])
            sign = tuple(1 if p[t]>=post[t] else -1 for t in post)
            signed[y,v,sign] += w*tv(p,post)
            assert sum(s*(p[t]-post[t]) for t,s in zip(post,sign)) == 2*tv(p,post)
            assert tv(p,target) <= tv(p,post)+sum(abs(F(y.count(h),n)-q[h]) for h in range(4))/2
            a = Counter()
            for i,j in permutations(range(n),2):
                a[(x[i],v[i]),(x[j],v[j])] += F(1,n*(n-1))
            z = square(target)
            assert tv(a,square(p)) <= F(1,n)
            assert tv(a,z) <= F(1,n)+2*tv(p,target)
            cost += w*tv(p,target)
            for t in a:
                actual[t] += w*a[t]
            for t in z:
                mix[t] += w*z[t]
            cases += 1
    assert sum(signed.values())**2 <= F(5*7,20*n)  # ln 2 < 7/10
    assert 0 < tv(actual,mix) <= F(1,n)+2*cost
    for i,j in product(range(2),repeat=2):
        def row(d):
            return Counter({t:p/(pi[i]*pi[j]) for t,p in d.items() if t[0][0]==i and t[1][0]==j})
        assert sum(row(actual).values()) == sum(row(mix).values()) == 1
        assert tv(row(actual),row(mix))*pi[i]*pi[j] <= tv(actual,mix)
    print(n,cases,len(signed),tv(actual,mix))


if __name__ == '__main__':
    for n in (2,3,4):
        run(n)
    n = 101
    tail = sum(comb(n-2,i)*3**(n-2-i) for i in range(n//2-1,n-1))
    assert F(tail,4**(n-2)) < F(1,100000)
    print('majority worst conditional error below 1/100000')
