"""Check cyclic two-orbit graphs directly, with integer fixed-graph multiplicities."""
from itertools import combinations
from scores import flags, edge, witnesses

SIX=((-3,1),(4,1),(-1,3),(4,3),(1,4),(3,4))


def graph(p,shifts,left=0,right=0):
    g=[set() for _ in range(2*p)]
    for i in range(p):
        if left:
            edge(g,i,(i+left)%p)
        if right:
            edge(g,p+i,p+(i+right)%p)
        for t in shifts:
            edge(g,i,p+(i+t)%p)
    return g


def bits(g,p):
    return tuple((bool(witnesses(g,r)),bool(flags(g,r)[1])) for r in (0,p))


def normalized(p):
    want={s*pow(t,-1,p)%p for s,t in SIX}
    found=set()
    for a in range(2,p):
        g=graph(p,(0,1,a))
        w=bits(g,p)
        if all(x for x,y in w):
            assert all(not y for x,y in w)
            found.add(a)
        if a==4:
            for r in range(2*p):
                assert len(witnesses(g,r))==1 and not flags(g,r)[1]
    assert found==want
    for a in range(1,p):
        g=graph(p,(0,),1,a)
        assert not all(x for x,y in bits(g,p))
    for steps in [(0,1),(1,0)]:
        g=graph(p,(0,),*steps)
        assert all(any(len(g[x])==1 for x in witnesses(g,r)) for r in range(2*p))
    return len(found)*p*(p-1)//6


def raw(p):
    # Count triples containing zero and undo the 3/p incidence factor.
    triples=0
    for i,j in combinations(range(1,p),2):
        g=graph(p,(0,i,j))
        triples+=int(all(x and not y for x,y in bits(g,p)))
    assert triples%3==0
    assert all(not any(witnesses(graph(p,(0,i)),r) for r in (0,p)) for i in range(1,p))
    half=range(1,(p+1)//2)
    for i in half:
        for j in half:
            assert not all(x for x,y in bits(graph(p,(0,),i,j),p))
    return p*triples//3


def run():
    for p in (67,71,73,83,101,127,193):
        new=normalized(p)
        assert new==p*(p-1)
        if p<=73:
            assert raw(p)==new
        # Choose the two active blocks and the nonzero relative rotation.
        outer=6*(p-1)*((p+1)//2)**2
        retained=outer*(p-1)%p
        restored=outer*(new//p)%p
        assert (2*restored)%p==(2*retained)%p==3
        assert (retained+restored)%p==3
        print(p,"three shifts",new,"retained and restored units",retained,restored)


if __name__=="__main__":
    run()
