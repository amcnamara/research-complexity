"""Exact dependence transfer, parity extraction and random active set checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

sign = (-1,1)
alphabet = (-1,0,1)


def p(x,y):
    return F(1,2) if y==0 else F(2+x*y,8)


def flags():
    # Three active sites. The outside report's status copies the first
    # active status; its label uses a crossover from its own input.
    delta = F(1,7)
    n = 3
    patterns = list(product((0,1),repeat=n))
    def mass(i):
        return delta**sum(i)*(1-delta)**(n-sum(i))
    tested = changed = 0
    for x in product(sign,repeat=n+1):
        joint=defaultdict(int)
        marginal=defaultdict(int)
        def row(j,y,b):
            return F(1,3) if b else (p(x[j],y)-delta/3)/(1-delta)
        for i,y,b in product(patterns,product(alphabet,repeat=n),sign):
            w=mass(i)*prod(row(j,a,i[j]) for j,a in enumerate(y))*F(2+b,4)
            z=0 if not y[0] else x[-1]*b
            joint[z,i,b,y[0],y[2]]+=w
            marginal[z,i]+=w
        for (z,i,b,s,t),w in joint.items():
            prior=mass(i)*F(2+b,4)*row(0,s,i[0])*row(2,t,i[2])*p(x[-1],z)
            assert w<=8*prior
            tested+=1
        for z in alphabet:
            assert sum(marginal[z,i] for i in patterns)==p(x[-1],z)
            actual={i:marginal[z,i]/p(x[-1],z) for i in patterns}
            assert actual!=dict((i,mass(i)) for i in patterns)
            # Couple to iid flags with common uniforms.
            def prefix(t):
                return sum(actual[i] for i in patterns if i[:len(t)]==t)
            def step(u,v,h):
                a=prefix(h+(1,))/prefix(h)
                if u and v:
                    return min(a,delta)
                if not u and not v:
                    return 1-max(a,delta)
                return max(0,(a-delta) if u else (delta-a))
            pair={(i,j):prod(step(u,v,i[:k]) for k,(u,v) in enumerate(zip(i,j)))
                  for i,j in product(patterns,repeat=2)}
            for i in patterns:
                assert sum(pair[i,j] for j in patterns)==actual[i]
                assert sum(pair[j,i] for j in patterns)==mass(i)
            assert sum(w*sum(u!=v for u,v in zip(i,j)) for (i,j),w in pair.items())==delta/3
            changed+=1
    return tested,changed


def parity():
    # With 3 active sites even the second moment is a proper projection.
    # The normalized square root is omitted, using the rational factor W-rho X.
    count=0
    for x in product(sign,repeat=4):
        def g(w):
            return F((sum((j+3)*a for j,a in enumerate(w))+x[0]*x[2])%9-4,8)
        base={w:prod(2*p(t,a) for t,a in zip(x,w)) for w in product(sign,repeat=4)}
        def avg(y,fn):
            items=[(w,q) for w,q in base.items() if all(a==0 or a==v for a,v in zip(y,w))]
            return sum(q*fn(w) for w,q in items)/sum(q for _,q in items)
        for z in alphabet:
            h=[avg((0,0,0,z),lambda w:g(w)*(w[i]-F(x[i],2))) for i in range(3)]
            v2=parity_raw=parity_lift=0
            for u in product(alphabet,repeat=3):
                y=(*u,z)
                chi=(-1)**y.count(0)
                w=prod(p(x[j],u[j]) for j in range(3))*(1+chi*avg(y,g))
                raw=sum(h[i]*(2*a-x[i]) for i,a in enumerate(u) if a)
                lift=raw+sum(h[i]*(3 if not a else -3)*x[i] for i,a in enumerate(u))
                v2+=w*raw**2
                parity_raw+=w*raw*chi
                parity_lift+=w*lift*chi
                count+=1
            assert v2==F(3,2)*sum(v*v for v in h)
            assert parity_raw==parity_lift==sum(v*v for v in h)
    return count


def recover(n):
    m=1<<n
    a=[(7*s*s+3*s+11)%23-11 for s in range(m)]
    count=0
    for i,d in product(range(n),range(1,n+1)):
        support=[s for s in range(m) if s&(1<<i) and s.bit_count()==d]
        L=sum(a[s]**2 for s in support)
        acc=0
        for h in range(m):
            f=sum(a[s]**2 for s in support if (h&s)==1<<i)
            assert 0<=f<=L
            acc+=f
            count+=1
        assert acc*(1<<d)==m*L
    return count


if __name__=='__main__':
    print('ball cells, changed flag laws',flags())
    print('conditional parity cells',parity())
    print('active projections',sum(recover(n) for n in range(3,10)))
