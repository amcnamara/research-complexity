"""Stationary boundary and rank checks, standard Python 3.13 only."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod

LAM = F(99,100)


def nodes(k,b):
    return {j:F(comb(k,j),2**k) for j in range(b,k+1,2)}


def laws(n,r,b):
    m = r-2
    k = 2*m-1
    p = F(1,n)
    a = 1-p
    c = nodes(k,b)
    start = (F(1,2), F(1,2), *(p*w/2 for w in c.values()))
    def update(state,s):
        u,v,*z = state
        e = int(s==1)
        return (a*u/2+e*p*v, e*a*v+p*(u+s*sum(z))/2,
                *(s*a**(j+1)*t/2 + e*p*c[j]*v for j,t in zip(c,z)))
    def profile(t):
        return sum(w*a**(j*t) for j,w in c.items())
    return start,update,profile


def complete(schedule):
    """The window omits the first and last schedule symbols."""
    starts = []
    for i in range(1,len(schedule)-1):
        if not schedule[i] or schedule[i-1]:
            continue
        j = i
        while j<len(schedule) and schedule[j]:
            j += 1
        if j<len(schedule):
            starts.append((i-1,j-i))
    return starts


def recurrent(word,start,update,lam):
    x = start
    for s in word:
        x = tuple(((1+lam)*a+(1-lam)*b)/2
                  for a,b in zip(update(x,s),update(x,-s)))
    return sum(x[:2])


def enumerate_schedules(n,r):
    p = F(1,n)
    k = 2*(r-2)-1
    pairs = [laws(n,r,b) for b in (0,1)]
    f = [[law[2](t) for t in range(n)] for law in pairs]
    schedules = []
    counts = [[0]*(n-i) for i in range(n)]
    partials = 0
    for h in product((0,1),repeat=n+2):
        w = F(1,2)*prod(p if u!=v else 1-p for u,v in zip(h,h[1:]))
        runs = complete(h)
        for i,length in runs:
            counts[i][length-1] += w
        if sum(h[1:-1]) > sum(t for _,t in runs):
            partials += 1
        schedules.append((w,h[1:-1],runs))
    assert sum(w for w,_,_ in schedules) == 1
    for row in counts:
        for t,x in enumerate(row):
            assert x == p**2*(1-p)**t/2
            u,v = [LAM**(t+1)*g[t] for g in f]
            assert u-v == (LAM**(t+1)*(1-(1-p)**t)**k)/2**k
            chi = (u-v)**2/(1-v*v)
            assert chi <= 2*(u-v)**2
    # Compute the expectation difference via all words as well as via
    # schedules. The latter vanishes on partial segments by construction.
    difference = 0
    for word in product((-1,1),repeat=n):
        for lam in (1,LAM):
            probs = [0,0]
            for w,h,runs in schedules:
                base = w/F(2**n)
                for v,s in zip(h,word):
                    if not v:
                        base *= 1+lam*s
                if not base:
                    continue
                for b in (0,1):
                    probs[b] += base*prod(1+f[b][t-1]*lam**t*prod(word[i:i+t])
                                          for i,t in runs)
            for b in (0,1):
                start,update,_ = pairs[b]
                assert probs[b] == recurrent(word,start,update,lam)
            if lam==1:
                difference += prod(word)*(probs[0]-probs[1])
    expected = 0
    for w,h,runs in schedules:
        if sum(h) == sum(t for _,t in runs):
            a,b = [prod(g[t-1] for _,t in runs) for g in f]
            assert a >= b
            expected += w*(a-b)
    assert expected == difference > 0
    return partials


def span(v, maps):
    basis = {}
    todo = [v]
    while todo:
        row = todo.pop()
        for i in range(len(row)):
            x = row[i]
            if x and i in basis:
                row = tuple(a-x*b for a,b in zip(row,basis[i]))
            elif x:
                basis[i] = tuple(a/x for a in row)
                todo.extend(tuple(sum(a*b for a,b in zip(col,basis[i]))
                                  for col in mat) for mat in maps)
                break
    return len(basis)


def ranks():
    trials = 0
    for n,r,b in product((16,49,256),range(5,10),range(2)):
        state,update,_ = laws(n,r,b)
        assert tuple(u+v for u,v in zip(update(state,1),update(state,-1))) == state
        eye = [tuple(F(i==j) for j in range(r)) for i in range(r)]
        adj = [tuple(update(col,s) for col in eye) for s in (-1,1)]
        forward = [tuple(zip(*matrix)) for matrix in adj]
        assert span(state,forward) == r
        assert span(tuple(F(i<2) for i in range(r)),adj) == r
        trials += 1
    return trials


if __name__ == "__main__":
    cases = list(product(range(2,6),(5,6)))
    print("partial schedules",sum(enumerate_schedules(n,r) for n,r in cases))
    print("word comparisons",sum(4*2**n for n,r in cases))
    print("full spans in both directions",ranks())
