"""Pay three remaining references at each of two reciprocal lower indices."""
from collections import Counter
from itertools import product
import balanced as c

def build(h,p,mask,first,col,requests):
    m=[line[:c.core] for line in c.build()]
    tag=m[c.S][c.R][0]
    c.put(m,c.S,c.R,tag,c.R,c.AND)
    for i,origin in enumerate((c.R,48,48),48):
        c.both(m,i,origin,c.core+9,c.XOR)
    for i in c.ordinary:
        c.both(m,i,6+(i-32)//2,72+(i-32)//2,c.D)
    for k in range(2):
        i,j,a=32+k,34+k,requests[k]
        base=(68 if p else 18)+2*k
        c.both(m,base,12+k,49+k,c.XOR)
        c.both(m,base+1,28+k,49+k,c.XOR)
        # With p=0 select the failure bit at the lower positive input.
        # With p=1 select the success bit at the upper negative input.
        name=base+(p^a)
        c.put(m,h,i,26+k if p else name,j,c.D)
        c.put(m,1-h,j,i,name if p else 78+k,c.D)
        if p:
            c.put(m,1-h,i,26+k,78+k,c.D)
        c.put(m,mask,36+k,*((14+k,name^1) if p else (name^1,88+k)),c.D)
        # Assume both possible addresses of i need protection.
        for t in range(3):
            row=38+3*k+t
            slot=(col+t)%2
            args=(16+k,i) if slot else (i,90+k)
            c.put(m,(first+t)%2,row,*args,c.D)
    uses=Counter(x for line in m for a,b,_ in line for x in (a,b) if x<c.core)
    m=c.complete(m,uses)
    for k in range(2):
        expected={34+k,38+3*k,39+3*k,40+3*k}
        assert {r for line in m for r,row in enumerate(line) if 32+k in row[:2]}==expected
    return m

def tests():
    sample=None
    counts=Counter()
    for h,p,mask,first,col in product(range(2),repeat=5):
        prints={}
        for a,b in product(range(2),repeat=2):
            m=build(h,p,mask,first,col,(a,1-b))
            if sample is None:
                sample=m
            extra=c.edges(m,sample,witness=True,low_stop=18,ports=[(h,32),(h,33)])
            assert len(extra)==2*int(a!=b)
            for edge in extra:
                for x in edge:
                    assert x[c.R]==a and x[32:34]==(p,p) and not any(x[34:44])
            counts[1+len(extra)]+=1
            prints[a,b]=c.encode(m)
        for (a,b),(x,y) in product(prints,repeat=2):
            assert c.difference(prints[a,b],prints[x,y])==2*((a!=x)+(b!=y))
    n=len(sample[0])
    print(n,"old coordinates,",4*n,"reads,",len(c.encode(sample)),"bits",dict(counts))

if __name__=="__main__":
    tests()
