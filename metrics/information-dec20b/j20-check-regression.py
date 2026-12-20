"""Exact binary regression with duplicate probes and missing suffixes."""
from collections import Counter
from fractions import Fraction as F
from random import Random

rng = Random(20261220)
counts = Counter()
n = 4
one = F(1)


def check(raw, copies, cap):
    p = [F(x,sum(raw)) for x in raw]
    data = []
    for t in range(n+1):
        width = 2**(n-t)
        pi = [sum(p[i:i+width]) for i in range(0,len(p),width)]
        mu = [sum(p[w::width]) for w in range(width)]
        phi = [F(rng.choice((-1,0,1))) if 0<t<n else F(0) for w in range(width)]
        # Ridge penalty for a total coefficient spread over identical columns.
        mean = sum(a*b for a,b in zip(phi,mu))
        moment = sum(a*a*b for a,b in zip(phi,mu))
        fitted, exact, exceptional = {},{},set()
        for u,b in enumerate(pi):
            if not b:
                continue
            row = [x/b for x in p[u*width:(u+1)*width]]
            column = sum(x*y for x,y in zip(row,phi))-mean
            slope = column/(moment+one/copies)
            for w in range(width):
                fitted[u,w] = 1+slope*phi[w]
                exact[u,w] = row[w]/mu[w] if mu[w] else one
            # Evaluate defect of another bounded test, both directly and
            # via the conditional expectation of a residualized test.
            h = [F((w%3)-1) for w in range(width)]
            v = sum(mu[w]*h[w]*(exact[u,w]-fitted[u,w]) for w in range(width))
            a = sum(x*y*z for x,y,z in zip(phi,h,mu))/(moment+one/copies)
            assert v == sum((x-y)*(z-a*l) for x,y,z,l in zip(row,mu,h,phi))
        for w in range(width):
            norm = sum(b*fitted[u,w]**2 for u,b in enumerate(pi) if b)
            if norm > cap**2:
                exceptional.add(w)
        data.append((pi,mu,fitted,exact,exceptional))
    nu = [one]
    active = [True]
    bound = discrepancy = bad = F(0)
    for t in reversed(range(n)):
        pi,mu,g,x,exc = data[t]
        pp,mp,gp,xp,_ = data[t+1]
        new = [F(0)]*len(mu)
        for w in range(len(mp)):
            signed,rows = [],[]
            for a in (0,1):
                child = a*len(mp)+w
                d = mu[child]/mp[w] if mp[w] else 0
                vectors = []
                for u,f in enumerate(pi):
                    if not f:
                        continue
                    j = 2*u+a
                    z = pp[j]/f*gp.get((j,w),0)
                    diff = pp[j]/f*(xp.get((j,w),0)-gp.get((j,w),0))
                    c = one if child in exc else g[u,child]
                    vectors.append((f,z,c,diff,x[u,child]))
                b = sum(f*z for f,z,*_ in vectors)
                signed.append(b)
                rows.append(vectors)
                counts['negative'] += b<0
                if mp[w]:
                    l = sum(f*e for f,z,c,e,h in vectors)
                    assert d-b == l
                    for f,z,c,e,h in vectors:
                        assert b*c-z == d*(c-h)+e-c*l
                        counts['projection'] += 1
            assert sum(signed)==1
            norm = sum(max(0,b) for b in signed)
            for a,b in enumerate(signed):
                k = max(F(0),b)/norm
                new[a*len(mp)+w] = k*nu[w]
                bound += 2*mp[w]*sum(f*abs(k*c-z) for f,z,c,*_ in rows[a])
        active = active*2
        for w,b in enumerate(new):
            if active[w] and (w in exc or b>2*mu[w] or not t):
                discrepancy += abs(b-mu[w])
                if w in exc:
                    bad += mu[w]
                    counts['exceptional'] += 1
                counts['zero true'] += b>0 and not mu[w]
                counts['zero model'] += not b and mu[w]>0
                counts['tiny true'] += 0<mu[w]<F(1,10**30)
                active[w] = False
        nu = new
    assert discrepancy <= bound
    assert sum(max(0,a-b) for a,b in zip(p,nu)) <= discrepancy+bad


for _ in range(80):
    x = [rng.choice((0,0,0,1,7,100)) for _ in range(2**n)]
    x[rng.randrange(len(x))] = rng.choice((10**45,15))
    for cap in (F(11,10),F(16)):
        check(x,10000,cap)
print(counts)
assert all(counts[key]>0 for key in ('tiny true','zero true','zero model','negative','exceptional'))
