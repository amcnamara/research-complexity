"""Cross-check the finite selector cases by starting with partitions of edges."""
from collections import Counter
from patterns import all_types, key, arcs


def partitions(t, used):
    if len(t)==9:
        yield t
    else:
        for x in range(-used,used+2):
            if x:
                yield from partitions(t+(x,),max(used,x))


def image(t):
    # Any two roles of the same state share a signed incidence,
    # since each uses >=2 slots out of <=3. Thus the signed
    # edge partition forces the vertex partition completely.
    stars=[set() for _ in range(8)]
    for (u,v),k in zip(arcs,t):
        if k in stars[u] or -k in stars[v]:
            return
        stars[u].add(k)
        stars[v].add(-k)
    names={}
    positions=[]
    for star in stars:
        names_here={names[k] for k in star if k in names}
        if len(names_here)>1:
            # Overlapping two disjoint stars would require >=4 slots.
            return
        j=next(iter(names_here),len(positions)+1)
        if sum(v==j for v in names.values())+sum(k not in names for k in star)>3:
            return
        for k in star:
            names[k]=j
        positions.append(j)
    return key(positions,t)


def nonterminal(p,w):
    # Explicit cyclic lifts of the two-centre cliques, chains and compatible overlaps.
    # For unit translations a step i sends copy j to j+shift[i].
    # A loop consumes two different ports in the lift as in the state graph.
    degree=Counter()
    oriented={}
    for (a,b),k in zip(arcs,w):
        key_ab=(p[a],p[b]) if k>0 else (p[b],p[a])
        oriented[abs(k)]=key_ab
    for x,y in oriented.values():
        degree[x]+=1
        degree[y]+=1
    return oriented,degree


def cyclic_lift(p,w,m,shifts):
    oriented,degree=nonterminal(p,w)
    def move(a,k):
        s,i=a
        x,y=oriented[abs(k)]
        if k<0:
            x,y=y,x
        assert s==x
        return y,(i+(1 if k>0 else -1)*shifts[abs(k)-1])%m
    seen=set()
    parallel=0
    for k,(u,v) in oriented.items():
        for i in range(m):
            a=(u,i)
            b=move(a,k)
            assert a!=b
            parallel+=int(frozenset([a,b]) in seen)
            seen.add(frozenset([a,b]))
    vertices=[]
    middle=[]
    for i in range(m):
        x=(1,i)
        paths=[]
        for j in (0,3,6):
            a=move(x,w[j])
            b=move(a,w[j+1])
            y=move(b,w[j+2])
            paths.append((x,a,b,y))
        assert len({t[-1] for t in paths})==1
        block=set().union(*map(set,paths))
        assert len(block)==8
        vertices.append(block)
        middle.append({frozenset([u,v]) for _,u,v,_ in paths})
    conflicts=[]
    for i in range(1,m):
        common=vertices[0]&vertices[i]
        if common:
            conflicts.append(i)
            if len(set(p))==6:
                assert common==set().union(*(middle[0]&middle[i]))
    return conflicts, all(d==3 for d in degree.values()),parallel


if __name__=='__main__':
    types=all_types()
    observed=set()
    n=0
    for t in partitions((),0):
        n+=1
        h=image(t)
        if h: observed.add(h)
    assert n==609441 and observed==set(types)
    print('signed partitions',n,'codes',len(observed))
    samples={
        2:(13,(0,1,0,1,0,1)),
        3:(2,(0,1,0,1,0)),
        4:(13,(0,1,0,1,0,1)),
        5:(13,(0,0,1,0,2,3)),
        8:(13,(0,1,2)),
        11:(3,(0,1,0,0,1)),
        12:(13,(0,0,1,0,1,2)),
        13:(13,(0,0,0,1,-1,0,0,0)),
        14:(13,(0,0,0,1,-1,0,0,0)),
        15:(13,(0,0,0,0,0,0,0,0,0))
    }
    for i,(m,shifts) in samples.items():
        p,w=types[i-1]
        common,sealed,parallel=cyclic_lift(p,w,m,shifts)
        # The two-copy row 3 example has a repeated edge, so is only
        # an incidence check, not a simple input.
        assert parallel==int(i==3)
        expected={1,m-1}
        if i==15:
            expected=set()
        if i==8:
            expected.update([2,3,m-2,m-3])
        assert set(common)==expected
        assert sealed==(i in {2,4,5,8,12})
        print('row',i,'other overlapping indices',common,'full degree',sealed,'parallel',parallel)
