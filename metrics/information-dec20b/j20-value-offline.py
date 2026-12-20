"""Finite controls for independent fits. Python 3.13, no dependencies."""
from itertools import combinations, product, chain


def partitions(A, d):
    if not A:
        yield ()
        return
    i = min(A)
    for tail in combinations(sorted(A-{i}),d-1):
        B=(i,)+tail
        for rest in partitions(A-set(B),d):
            yield (B,)+rest


def involutions(g):
    """Cycle reflections, composed left to right."""
    rem=set(range(len(g)))
    out=[[],[]]
    while rem:
        i=min(rem)
        cycle=[]
        while i in rem:
            rem.remove(i)
            cycle.append(i)
            i=g[i]
        for c in range(2):
            for j,x in enumerate(cycle):
                y=cycle[(c-j)%len(cycle)]
                if x<y:
                    out[c].append((x,y))
    return out


def move(P,Q,g):
    d=len(P[0])
    N=len(g)
    m=len(set(Q)-set(P))
    seeds=[]
    used=set()
    for B in Q:
        z=next(((x,y) for x,y in combinations(B,2) if x//d!=y//d),None)
        if z and not used.intersection(x//d for x in z):
            seeds.append(z)
            used.update(x//d for x in z)
    assert m<=2*d*len(seeds)
    pos=list(range(N))
    steps=0
    for edges in involutions(g):
        colors=[[] for _ in range(2*d)]
        for x,y in edges:
            if x//d==y//d:
                pos[x],pos[y]=pos[y],pos[x]
            else:
                for c in colors:
                    if all(t//d not in (x//d,y//d) for e in c for t in e):
                        c.append((x,y))
                        break
                else:
                    raise AssertionError("no color")
        for c in colors:
            for k in range(0,len(c),max(1,len(seeds))):
                chunk=c[k:k+len(seeds)]
                src=list(chain.from_iterable(seeds[:len(chunk)]))
                dst=list(chain.from_iterable(chunk))
                assert len(set(x//d for x in src))==len(src)
                assert len(set(x//d for x in dst))==len(dst)
                # Partial block matching extends to an automorphism of P.
                phi=dict(zip(src,dst))
                assert all((phi[x],phi[y])==e
                           for (x,y),e in zip(seeds,chunk))
                for x,y in chunk:
                    pos[x],pos[y]=pos[y],pos[x]
                steps+=1
    assert all(pos[g[x]]==x for x in range(N))
    assert steps<=4*d+64*d*d
    return steps


def transport(n,d):
    P=tuple(tuple(range(i*d,(i+1)*d)) for i in range(n))
    A=set(range(n*d))
    cases=0
    for Q in partitions(A,d):
        if Q==P:
            continue
        g=list(range(n*d))
        for old,new in zip(sorted(set(Q)-set(P)),sorted(set(P)-set(Q))):
            for i,j in zip(old,new):
                g[i]=j
        assert {tuple(sorted(g[i] for i in B)) for B in Q}==set(P)
        assert move(P,Q,g)<=4*d+2*d*d
        move(P,Q,[(i+1)%(n*d) for i in range(n*d)])
        cases+=2
    return cases


def gray(k):
    size=1<<k
    G=[x^(x>>1) for x in range(size)]
    for x,y in product(range(size),repeat=2):
        z=G[x]^G[y]
        delta=sum(abs((x^((2<<b)-1))-x) for b in range(k) if z>>b&1)
        assert abs(x-y)<=delta<=6*abs(x-y)
    # A distribution straddling a carry: ordinary bitwise assembly has
    # expected error size/4, Gray assembly is exact on either neighbor.
    x,y=size//2-1,size//2
    assert (G[x]^G[y]).bit_count()==1
    assert sum(abs(t-x) for t in range(size))==size*size//4
    return size*size


def selects():
    # Universe labels 0..5, set size two, three independent output rows
    # of a random affine binary map. Selection probability 1/8.
    subsets=[set(s) for s in combinations(range(6),2)]
    freq={}
    for a,b,c,t in product(range(8),repeat=4):
        hit=frozenset(i for i in range(6) if
             sum((((z&i).bit_count()&1)<<l) for l,z in enumerate((a,b,c)))==t)
        freq[hit]=freq.get(hit,0)+1
    for left,right in product(subsets,repeat=2):
        count=sum(mult for hit,mult in freq.items() if bool(left&hit)!=bool(right&hit))
        assert 4096*len(left^right)<=32*count<=4096*4*len(left^right)
    return len(subsets)**2


if __name__=="__main__":
    print("selectors", selects())
    print("partition transports",sum(transport(n,d) for n,d in [(3,2),(4,2),(3,3)]))
    print("Gray ordered pairs",gray(9))
