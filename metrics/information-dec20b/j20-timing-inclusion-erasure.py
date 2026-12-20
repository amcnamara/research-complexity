"""Finite diagnostics for the fixed-weight erasure comparison."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2, comb

def entropy(data, key):
    freq = defaultdict(F)
    for k, mass in data.items():
        freq[key(*k)] += mass
    return -sum(float(p)*log2(float(p)) for p in freq.values() if p)

def cond(data, var, base):
    return entropy(data,lambda *k:(var(*k),base(*k)))-entropy(data,base)

def div(q,p):
    return sum(float(x)*log2(float(x/y)) for x,y in ((q,p),(1-q,1-p)) if x)

def ref():
    count = 0
    for b in range(1,8):
        t = F(b,8)
        for j in range(4,13):
            u = F(j,16)
            for k in range(17):
                v = F(k,16)
                fresh = lambda p: (1-t)/2+t*p
                assert div(fresh(v),fresh(u))/2+1e-13 >= t*t*F(3,16)*div(v,u)
                count += 1
    # A strictly positive observation fails to dominate even a small
    # reveal probability when the reference approaches an endpoint.
    u = F(1,2**64)
    assert div(F(3,4),F(1,4)+u/2) < div(1,u)/32
    return count

def reference_concentration():
    # For the hybrid reference with n-l hidden non-current positions
    # seen only by independent fair erasures, V is the exact variance.
    count = 0
    for n in range(2,33):
        for k in range(1,n):
            V = F()
            for h in range(1,n+1):
                # After averaging the singled-out site the hidden set is uniform.
                prob = F(comb(n-1,h-1),2**(n-1))
                variance = F(k*(n-k)*(n-h),n*n*(n-1)*h)
                V += prob*variance
            assert V <= F(1,2*n)
            count += 1
    return count

def checks(n,count,a,r0,r1):
    bits = list(product(range(2),repeat=n))
    masks = [s for s in bits if sum(s)==count]
    weak, strong, trial = defaultdict(F),defaultdict(F),defaultdict(F)
    for s in masks:
        for reveals in bits:
            y = tuple(u if d else None for u,d in zip(s,reveals))
            t = sum(reveals)
            for coin in range(2):
                j = (sum(s[::2])%2,coin)
                base = F(1,2*len(masks))
                strong[s,y,j] += base*(2*a)**t*(1-2*a)**(n-t)
                base *= a**t*(1-a)**(n-t)
                weak[s,y,j] += base
                for x in bits:
                    # Retention has constant mass at each (s,x).
                    if (sum(x)+s[0]+coin)%2:
                        continue
                    w = 2*base
                    for b,m in zip(x,y):
                        r = r1 if m==1 else r0
                        w *= r if b else 1-r
                    reply = (sum(x[1:])%2,x[0]^j[0])
                    trial[s,y,j,x,reply] += w
    assert sum(trial.values())==1
    left = entropy(strong,lambda s,y,j:j)-cond(strong,lambda s,y,j:j,lambda s,y,j:y)
    right = 0.
    for i in range(n):
        right += entropy(weak,lambda s,y,j:s[i])-cond(weak,lambda s,y,j:s[i],
                                   lambda s,y,j:(y[:i]+y[i+1:],j))
    # Use the actual membership total correlation for a sharper test.
    loss = n*entropy(weak,lambda s,y,j:s[0])-log2(len(masks))
    assert left+loss+1e-12 >= float(a)*right
    # Check both sides of the entropy and cross entropy telescope.
    def outside(s,y,j,x,m):
        return (s,j,m)
    def logprob(b,p):
        return -log2(float(p if b else 1-p))
    for use in [False,True]:
        base = lambda s,y,j,x,m:(s,j,m if use else None)
        one = 0.
        charged = 0.
        target = 0.
        for i in range(n):
            rx = lambda s,y,j,x,m:x[i]
            site = lambda s,y,j,x,m:(base(s,y,j,x,m),y,x[:i])
            power = sum(float(w)*logprob(x[i],r1 if y[i]==1 else r0)
                         for (s,y,j,x,m),w in trial.items())
            one += power-cond(trial,rx,site)
            if use:
                given = lambda s,y,j,x,m:(s[i],y,j)
                plus = lambda s,y,j,x,m:(s[i],y,j,x[:i],m)
                charged += cond(trial,rx,given)-cond(trial,rx,plus)
            for (s,y,j,x,m),w in trial.items():
                p = r0+(r1-r0)*a*s[i]
                target += float(w)*(logprob(x[i],p)-logprob(y[i]!=None,a))
        block = target-cond(trial,lambda s,y,j,x,m:x,base)+cond(
            trial,lambda s,y,j,x,m:y,base)
        assert abs(one-block)<1e-10
        assert one+1e-10>=charged
    return len(trial)

if __name__ == "__main__":
    print("reference profiles",ref(),"fixed-weight variances",reference_concentration())
    print("selected atoms",sum(checks(n,k,a,r0,r1)
         for n in range(2,5) for k in range(1,n)
         for a in [F(1,16),F(1,4)]
         for r0,r1 in [(F(1,100),F(99,100)),(F(2,3),F(1,3))]))
