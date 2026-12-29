"""Two opposite address banks, dual zero supplies, and a fixed-read forest."""
from collections import Counter
from itertools import product, combinations
import balanced as c

def build(h,mask,settings,avoid):
    m=[line[:c.core] for line in c.build()]
    z=c.core+9
    tag=m[c.S][c.R][0]
    c.put(m,c.S,c.R,tag,c.R,c.AND)
    for i,origin in enumerate((c.R,48,48),48):
        c.both(m,i,origin,z,c.XOR)
    for i in c.ordinary:
        c.both(m,i,7+(i-32)//2,c.high+1+i-32,c.D)
    for i in range(60,67):
        c.put(m,c.S,i,6 if i<64 else 17,*m[c.S][i][1:])
    arrows=set()
    for a in range(4):
        # At tag one the lower positive address supplies zero if idle,
        # otherwise the indicator that the current witness violates the request.
        base=18+2*a
        c.both(m,base,13+a,c.high+13+a,c.XOR)
        c.both(m,base+1,26+a if a%2 else 13+a,49+a//2,c.XOR)
        switch=int(settings[a//2]==a%2)
        i,j,k=32+a,36+a,40+a
        c.put(m,h,i,base+switch,j,c.D)
        c.put(m,1-h,j,i,c.high+5+a,c.D)
        c.put(m,mask,k,base+1-switch,88+a,c.D)
        arrows.update([(h,i,j),(1-h,j,i)])
    uses=Counter(x for line in m for a,b,_ in line for x in (a,b) if x<c.core)
    m=c.complete(m,uses)
    # Choose the same number of triples in each direction on all prints.
    todo=[[],[]]
    rest=[]
    for i in range(c.core):
        dest=todo[1-avoid[i]] if i in avoid else rest
        dest.extend([i]*(4-uses[i]))
    quota=(len(m[0])-c.core)//6
    assert len(todo[c.S])<=quota and len(todo[c.P])<=quota
    while len(todo[c.S])<quota:
        todo[c.S].append(rest.pop())
    todo[c.P].extend(rest)
    for a,u in enumerate(range(c.core,len(m[0]),3)):
        direction=c.S if a<quota else c.P
        if direction==c.S:
            for v in range(u,u+3):
                m[0][v],m[1][v]=m[1][v],m[0][v]
        c.put(m,direction,u+2,todo[direction].pop(),u+1,c.AND)
    assert not any(todo)
    # No address in the protected bank occurs outside the reciprocal ports.
    for d,line in enumerate(m):
        for i,(a,b,_) in enumerate(line):
            for x in (a,b):
                if avoid.get(x)==d:
                    assert (d,i,x) in arrows
    return m

def test_prints():
    sample=None
    counts=Counter()
    for h,mask,j in product(range(2),range(2),range(4)):
        avoid={i:(j if j<2 else (i+j)%2) for i in c.ordinary}
        prints={}
        for a,b in product((None,0,1),repeat=2):
            m=build(h,mask,(a,b),avoid)
            if sample is None:
                sample=m
            # Enumerate one free bit per reciprocal feedback pair.
            extra=c.edges(m,sample,witness=True,low_stop=18,
                          ports=[(h,i) for i in range(32,36)])
            allow={r for r in (0,1) if all(x is None or r==x for x in (a,b))}
            assert len(extra)==2*len(allow)
            assert {x[c.R] for x,y in extra}==allow
            assert not any(x[i] or y[i] for x,y in extra for i in c.ordinary)
            counts[1+len(extra)]+=1
            prints[a,b]=c.encode(m)
        for (a,b),(x,y) in product(prints,repeat=2):
            def delta(t,u):
                return 0 if t==u else 2 if None in (t,u) else 4
            assert c.difference(prints[a,b],prints[x,y])==delta(a,x)+delta(b,y)
    n=len(sample[0])
    print(n,"old coordinates,",4*n,"reads,",len(c.encode(sample)),"bits",dict(counts))

def pairings(vertices):
    if not vertices:
        yield ()
        return
    a,*rest=vertices
    yield from pairings(rest)
    for i,b in enumerate(rest):
        for pairs in pairings(rest[:i]+rest[i+1:]):
            yield ((a,b),)+pairs

def extremal(r):
    # r copied rows, then r-1 sink additions. Keep all orders with a tree.
    roots=[1<<i for i in range(r)]
    def rec(components,ancestors):
        if len(components)==1:
            yield ancestors
            return
        for i,j in combinations(range(len(ancestors)),2):
            x=next(z for z in components if i in z)
            y=next(z for z in components if j in z)
            if x==y:
                continue
            fresh=(x|y|{len(ancestors)})
            others=[z for z in components if z!=x and z!=y]
            yield from rec(others+[fresh],ancestors+[ancestors[i]|ancestors[j]])
    yield from rec([{i} for i in range(r)],roots)

def test_trees():
    trials=tight=0
    for r in range(1,5):
        products=list(pairings(list(range(2*r-1))))
        for ancestors in extremal(r):
            for pairs in products:
                bad=0
                for x,y in pairs:
                    bad|=ancestors[x]&ancestors[y]
                assert bad.bit_count()<r
                trials+=1
                tight+=int(bad.bit_count()==r-1)
    print(trials,"ordered trees with partial pairings,",tight,"with just one survivor")

if __name__=="__main__":
    test_trees()
    test_prints()
