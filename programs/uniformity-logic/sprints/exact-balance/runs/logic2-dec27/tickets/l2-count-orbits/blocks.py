"""Exercise the two-block encoding on small, split, subcubic tori.
Tree encodings are decoded without the generating positions. The producer
uses the known identifications only to choose which alignments to send.
"""
from collections import Counter
from itertools import combinations, product
from random import Random
from local import ball

R=2
SIDE=89
rnd=Random(167)
stats=Counter()


def graph():
    g={}
    for i,j,h in product(range(SIDE),range(SIDE),range(2)):
        nbr={(i,j,1-h)}
        for step in (-1,1):
            nbr.add(((i+step*(1-h))%SIDE,(j+step*h)%SIDE,h))
        g[i,j,h]=nbr
    return g


def union(g,centres):
    u={}
    for x in centres:
        for a,nb in ball(g,x,R).items():
            u.setdefault(a,set()).update(nb)
    return u


def delta(a,b):
    def step(x,y):
        return (y-x+1)%SIDE-1
    di,dj=step(a[0],b[0]),step(a[1],b[1])
    assert abs(di)+abs(dj)<=1
    return di,dj,b[2]


def add(a,rec):
    i,j,h=rec
    return a[0]+i,a[1]+j,h


def encode(g,flags):
    """Give each node by its displacement from the DFS parent and slot.
    The fixed number of neighbour fields also includes nontree edges.
    """
    root=rnd.choice(sorted(g))
    walk=[]
    records=[]
    seen=set()
    def visit(x,p):
        seen.add(x)
        walk.append(x)
        around=sorted(g[x])
        rnd.shuffle(around)
        records.append((delta(p,x),flags.get(x,0),[delta(x,y) for y in around]))
        for y in around:
            if y not in seen:
                visit(y,x)
                walk.append(x)
        records.append(None)
    visit(root,root)
    assert len(seen)==len(g) and len(walk)==2*len(g)-1
    return records,walk


def decode(records):
    stack=[(0,0,0)]
    g,marks={},{}
    for item in records:
        if item is None:
            stack.pop()
        else:
            step,flag,arcs=item
            node=add(stack[-1],step)
            assert node not in g
            g[node]={add(node,d) for d in arcs}
            if flag:
                marks[node]=flag
            stack.append(node)
    assert len(stack)==1
    assert all(a in g[b] for a in g for b in g[a])
    return g,marks


def coded(g,flags):
    # Only the encoder retains the correspondence to actual vertices.
    rec,walk=encode(g,flags)
    graph,marks=decode(rec)
    origin=walk[0]
    def actual(v):
        return (v[0]+origin[0])%SIDE,(v[1]+origin[1])%SIDE,v[2]
    witness={v:actual(v) for v in graph}
    assert {witness[a]:{witness[b] for b in nb} for a,nb in graph.items()}==g
    assert {witness[x]:flag for x,flag in marks.items()}==flags
    stats["charts"]+=1
    stats["tree vertices"]+=len(graph)
    return graph,marks,witness,walk


def alignment(left,right,wit):
    # Send a start image and an order of degree at most three per vertex.
    orders={}
    for a,nb in left.items():
        ref=sorted(right[wit[a]])
        orders[a]=[ref.index(wit[v]) for v in sorted(nb)]
    root=min(left)
    out={root:wit[root]}
    queue=[root]
    for a in queue:
        ref=sorted(right[out[a]])
        assert sorted(orders[a])==list(range(len(ref)))
        for b,idx in zip(sorted(left[a]),orders[a],strict=True):
            if b not in out:
                queue.append(b)
                out[b]=ref[idx]
            assert out[b]==ref[idx]
    assert out==wit and set(out.values())==set(right)
    stats["alignments"]+=1
    return out


def check(g,blocks):
    all_centres=set().union(*blocks)
    assert len(all_centres)==sum(map(len,blocks))
    actual=union(g,all_centres)
    rows=sorted({j for i,j,h in all_centres if not h})
    r=len(rows)
    ranks={x:rows.index(x[1]) for x in all_centres if not x[2]}
    encoded=[]
    ids={}
    initial=[]
    seen_ranks={}
    for b,centres in enumerate(blocks):
        ag,flags,wit,walk=coded(union(g,centres),dict.fromkeys(centres,1))
        encoded.append((ag,flags,wit))
        inv={y:x for x,y in wit.items()}
        ids.update({(b,x):y for x,y in wit.items()})
        last=None
        seen=set()
        for step,x in enumerate(walk):
            if x not in ranks or x in seen or x not in centres:
                continue
            seen.add(x)
            if last is None:
                val=ranks[x]
                initial.append(val+1)
            else:
                change=(ranks[x]-val+r//2)%r-r//2
                assert abs(change)<=step-last
                stats["rank travel"]+=abs(change)
                if abs(ranks[x]-val)>abs(change):
                    stats["rank wraps"]+=1
                val=(val+change)%r
            seen_ranks[b,inv[x]]=val
            last=step
        if last is None:
            initial.append(0)
    counts=[initial.count(i) for i in range(r+1)]
    assert [i for i,z in enumerate(counts) for _ in range(z)]==sorted(initial)
    assert {ids[key]:v for key,v in seen_ranks.items()}==ranks
    parent={i:i for i in ids}
    def find(x):
        while parent[x]!=x:
            x=parent[x]
        return x
    for b,c in combinations(range(len(blocks)),2):
        if not set(encoded[b][2].values())&set(encoded[c][2].values()):
            continue
        marks=dict.fromkeys(blocks[b],1)|dict.fromkeys(blocks[c],2)
        pair,colors,wit,_=coded(union(g,marks),marks)
        inv={y:x for x,y in wit.items()}
        maps=[]
        for tag,i in [(1,b),(2,c)]:
            sub=union(pair,[x for x in colors if colors[x]==tag])
            bg,f,z=encoded[i]
            phi=alignment(bg,sub,{v:inv[value] for v,value in z.items()})
            assert {phi[v] for v in f}=={x for x in colors if colors[x]==tag}
            maps.append({w:(i,v) for v,w in phi.items()})
        p,q=maps
        for x in p.keys()&q.keys():
            parent[find(p[x])]=find(q[x])
        stats["pairs"]+=1
    assert len({find(x) for x in ids})==len(actual)
    assert all(ids[find(x)]==ids[x] for x in ids)
    rebuilt={}
    for i,(bg,flags,wit) in enumerate(encoded):
        for x,nb in bg.items():
            key=ids[find((i,x))]
            rebuilt.setdefault(key,set()).update(ids[find((i,y))] for y in nb)
    assert rebuilt==actual
    stats["observations"]+=1
    stats["centres"]+=len(all_centres)


def tests():
    g=graph()
    # Wrap a whole vertical ring. Each one- or two-block restriction can
    # still be encoded in integer coordinates with an independent origin.
    for col in [0,23]:
        blocks=[{(col,j,0) for j in range(a,min(a+5,SIDE))}
                for a in range(0,SIDE,5)]
        check(g,blocks)
    for trial in range(110):
        roots=[(i%SIDE,j%SIDE,rnd.randrange(2)) for i,j in
               [(-1,-1),(0,0),(1,1),(3,-1),(-1,3),(17,3),(20,5),(40,40)]]
        blocks=[]
        used=set()
        for x in roots:
            if x in used:
                continue
            group={x}
            for _ in range(rnd.randrange(5)):
                pool=set().union(*(g[z] for z in group))-group-used
                if not pool:
                    break
                group.add(rnd.choice(sorted(pool)))
            used.update(group)
            blocks.append(group)
        check(g,blocks)
    assert stats["rank wraps"]>0 and stats["pairs"]>400
    print(sorted(stats.items()))


if __name__=="__main__":
    tests()
