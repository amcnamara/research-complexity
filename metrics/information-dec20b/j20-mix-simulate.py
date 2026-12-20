"""Finite tests for the grouped rejection sampler. Python standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, exp, gcd, isqrt, log, sqrt


def reserved(r, bound):
    # Complete either parity with two products. Use selected coprime leaves
    # rather than scanning every pair of possible left sums.
    q,c,d = (1,1,2) if r%2 else (2,0,1)
    lo = isqrt(r)
    count = 0
    for a,b in product(range(lo|1,2*lo,2),repeat=2):
        if gcd(a,b)!=1:
            continue
        inv = pow(a,-1,b)
        for z in (-bound*r,-r,-12,-4,0,4,12,r,bound*r):
            z -= z%(q*q*d)
            y = (z//(q*q)-c*(a+b))//d
            u = (inv*y)%b
            v = (y-a*u)//b
            x1,x2,y1,y2=q*a,q*b,q*(c+d*u),q*(c+d*v)
            assert x1*y1+x2*y2==z
            assert all(abs(t)<=r and (t-r)%2==0 for t in (x1,x2,y1,y2))
            count += 1
    return count


def short_moves():
    cases=0
    for r in range(1,13):
        vals = (-1,1) if r%2 else (-4,0,4)
        targets={0}
        for l in range(1,32):
            targets = {x+y for x in targets for y in vals}
            desired = set(range(-l,l+1,2)) if r%2 else set(range(-4*l,4*l+1,4))
            assert targets==desired
            cases+=len(targets)
    return cases


def cancel():
    # Formal exponential tilts with exp(t/r) a rational number.
    # The original dense background has arbitrary signed cross edges.
    m,r=2,2
    words = list(product((-1,1),repeat=2*m*r))
    hist = Counter()
    for x in words:
        e=sum((1-2*((i*j+j)%3==1))*x[i]*x[j]
              for j in range(len(x)) for i in range(j))
        t=(x[0]+x[1])*(x[4]+x[5])+(x[2]+x[3])*(x[6]+x[7])
        hist[t,e]+=1
    prior={k:n*Q(4097,4096)**k[1] for k,n in hist.items()}
    checked = 0
    for w in (1,3,4,6,8):
        mask={k:a for k,a in prior.items() if abs(k[0])<=w}
        target={k:p/sum(mask.values()) for k,p in mask.items()}
        live=Q(1)
        output=Counter()
        for b in (Q(25,24),Q(1),Q(27,28)):
            prop={k:p*b**(-k[0]) for k,p in prior.items()}
            z=sum(prop.values())
            hit=0
            for k in mask:
                prob=prop[k]/z*b**k[0]/max(b,1/b)**w
                output[k]+=live*prob
                hit+=prob
            live*=1-hit
            assert all(output[k]==(1-live)*p for k,p in target.items())
            checked+=len(target)
    return checked


def grid():
    # Integer fair counts weighted by exp(beta*T/r).
    m,r=4,5
    atom=Counter()
    for i,j in product(range(r+1),repeat=2):
        atom[(2*i-r)*(2*j-r)]+=comb(r,i)*comb(r,j)
    counts=Counter({0:1})
    for _ in range(m):
        out=Counter()
        for k,n in counts.items():
            for a,t in atom.items():
                out[k+a]+=n*t
        counts=out
    cases=0
    for beta in (-1/128,0,1/128):
        for w in (1,3,7,10):
            goal={k:n*exp(beta*k/r) for k,n in counts.items() if abs(k)<=w}
            g=sum(goal.values())
            for j in range(-2,3):
                t=j/16
                proposal={k:n*exp((beta-t)*k/r) for k,n in counts.items()}
                z=sum(proposal.values())
                output={k:proposal[k]/z*exp((t*k-abs(t)*w)/r) for k in goal}
                hit=sum(output.values())
                assert 0<hit<=1
                assert sum(abs(output[k]/hit-goal[k]/g) for k in goal)<1e-12
                cases+=1
    return cases


if __name__=="__main__":
    print("reserved",sum(reserved(r,8) for r in (1024,1025,4096,4097)))
    print("short",short_moves(),"accepted cells",cancel(),"grid controls",grid())
    for m in (10**5,10**6,10**7):
        print("unit band, m=r, log direct upper",m,1/(128*m)-m*log(1+1/(2*128**2)))
