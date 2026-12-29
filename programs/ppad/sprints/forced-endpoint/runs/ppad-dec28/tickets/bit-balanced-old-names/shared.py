"""Two balanced controls imposing opposite requirements on a common witness."""
from collections import Counter
from itertools import product
import balanced as c

def shared(h,col,level,settings):
    m=[line[:c.core] for line in c.build()]
    z=c.core+9                    # fresh occurrence assigned by complete()
    tag=m[c.S][c.R][0]
    c.put(m,c.S,c.R,tag,c.R,c.AND)
    for i,x in enumerate([c.R,48,48,*range(c.core-5,c.core)],48):
        c.both(m,i,x,z,c.XOR)
    for i in range(4):
        j=(i>>(1-level))&1
        on=(i>>level)&1
        a=51+i if (col^(j and on)) else c.high+13+i
        b=49+j if on else c.high+17
        c.both(m,c.bank+i,a,b,c.XOR)
    # Clear all positive and negative mentions from neighbours of the test rows.
    for i in range(33,43):
        c.both(m,i,c.low+1+i-c.ord0,c.high+1+i-c.ord0,c.D)
    for k in range(4):
        i=34+2*k
        ask=settings[k//2]
        change=int(ask is not None and ask==k%2)
        a=c.bank+((k%2)<<(1-level))+(change<<level)
        b=a^(1<<level)
        pre=(a,c.high+1+i-c.ord0) if not col else (26+k,a)
        mask=(b,88+k) if not col else (c.low+1+i+1-c.ord0,b)
        c.put(m,h,i,*pre,c.D)
        c.put(m,1-h,i,i,c.high+1+i-c.ord0,c.D)
        c.put(m,h,i+1,*mask,c.D)
    for i in range(2):
        c.put(m,c.S,60+i,34+4*i,36+4*i,c.XOR)
    c.put(m,c.S,64,60,61,c.OR)
    c.put(m,c.S,c.F,c.core-7,64,c.XOR)
    uses=Counter(x for line in m for a,b,_ in line for x in (a,b))
    return c.complete(m,uses)

def tests():
    template=shared(0,0,0,(None,None))
    counts=Counter()
    for h,col,level in product(range(2),repeat=3):
        prior={}
        for a,b in product((None,0,1),repeat=2):
            m=shared(h,col,level,(a,b))
            passing={r for r in (0,1) if all(x is None or r==x for x in (a,b))}
            extra=c.edges(m,template,witness=True)
            assert len(extra)==len(passing)*2
            assert {x[c.R] for x,y in extra}==passing
            counts[len(extra)+1]+=1
            prior[a,b]=c.encode(m)
        for (a,b),(x,y) in product(prior,repeat=2):
            def dist(t,u):
                return 0 if t==u else 2 if None in (t,u) else 4
            assert c.difference(prior[a,b],prior[x,y])==dist(a,x)+dist(b,y)
    n=len(template[0])
    print(n,"old coordinates,",4*n,"uses,",len(c.encode(template)),"bits")
    print("edge counts",dict(counts))

if __name__=="__main__":
    tests()
