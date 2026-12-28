"""Exercise the bounded-loss constructions, using pinned graph and signal checks."""
from collections import Counter
from dataclasses import replace
from hashlib import sha256
from itertools import product
from math import isqrt
from random import Random
import sys

from deficits import TICKETS, graph, voters, rule, positions, size, erase_heads
from squares import digits
from integration import Letter
from replay import union

CANON=TICKETS/"l2-clock-canonical"
for name,digest in [
    ("grid","905368dadd5c8b0a79e606c0d1ed760088b9129220048784da51c2ee8d214e4d"),
    ("graphs","d7bd462048f0d6d7a4debc2d777a0f0cabd781fd337790e5dbaf48df259bf240")]:
    assert sha256((CANON/(name+".py")).read_bytes()).hexdigest()==digest
sys.path.insert(0,str(CANON))
import grid
import graphs


def periodic(w):
    """One dyadic tile. Start signal propagation at an active site on each line."""
    assert w>=2 and not w&(w-1)
    sites=list(product(range(w),repeat=2))
    color={(i,j):grid.dyadic(i,j) if i or j else grid.C for i,j in sites}
    signals={key:[] for key in sites}
    for k,(dx,dy,r) in enumerate(grid.STEPS):
        unseen=set(sites)
        while unseen:
            i,j=next(iter(unseen))
            line=[((i+a*dx)%w,(j+a*dy)%w) for a in range(w)]
            assert len(set(line))==w and all(p in unseen for p in line)
            unseen.difference_update(line)
            first=next((a for a,p in enumerate(line) if color[p]!=r),0)
            value=grid.PALETTE[r][0] if k<3 else None
            for p in line[first:]+line[:first]:
                if color[p]!=r:
                    value=color[p]^r if k<3 else color[p]
                signals[p].append(value)
    records={}
    for p in sites:
        u=color[p]
        i,j=[k for k,(dx,dy,r) in enumerate(grid.STEPS) if u==r]
        x,y=signals[p][i],signals[p][j]
        row=(2*u-1+grid.PALETTE[u].index(x),-1 if y is None else grid.PALETTE[u].index(y))
        assert grid.color(row)==u and [grid.signal(row,k) for k in range(6)]==signals[p]
        records[p]=row
    return {(i,j):(d,2,1,a,records[(i+1)%w,j][1]) for (i,j),(d,a) in records.items()}


def ring(w,L,word,carry_symbols):
    layout=periodic(L)
    assert w%L==0 and len(word)==w and w%2==0
    return [Letter(False,False,1,layout[i%L,j%L],
                   (j%2,word[i] if carry_symbols else 0,0,
                    0 if carry_symbols else word[i],0))
            for j in range(w) for i in range(w)]


def square(w,aux,clean):
    assert w%2==1
    data=grid.fill(w) if aux else [t for row in digits(w,w) for t in row]
    row=[Letter(i==0,j==0,(i>j)-(i<j),data[j*w+i],
                (j%2 if j<w-1 else 2,0,0,int(i==0),int(i==0)))
         for j in range(w) for i in range(w)]
    return row if clean else erase_heads(row)


# Blank-preserving wait with an optional stop after each even number of ticks.
stay=((0,0,0),(0,0,0))
table={0:(0,1,stay),1:(1,0,stay),2:(0,None,None)}


def failures(xs,w,aux,tags=table):
    check=graphs.rule(tags) if aux else rule(tags)
    bad=set()
    for j,i in product(range(w),repeat=2):
        def read(path):
            a,b=i,j
            for k in path:
                a+=int(k==4)-int(k==5)
                b+=int(k==7)-int(k==8)
            return xs[b%w*w+a%w]
        try:
            check(read(()),*(read((k,)) for k in (5,4,8,7)))
            if aux:
                grid.local(read)
        except ValueError:
            bad.add((i,j))
    return bad


def graph_check(xs,w,aux,isolates,loss):
    alphabet=list(dict.fromkeys(xs))
    c=size(10+len(alphabet))
    g,eligible=graph(xs,*positions(w),alphabet,1,isolates,108+w)
    seen=graphs.voters(g,alphabet,graphs.rule(table),1) if aux else voters(g,alphabet,rule(table),1)
    assert seen<=eligible
    assert len(g)%2==0 and len(g)//2-len(seen)==loss(c)
    print("labelled",w,"changed",aux,"isolates",isolates,"order",len(g),"c",c,
          "deficit",len(g)//2-len(seen))


def small_graphs():
    for changed in (False,True):
        graph_check(square(3,changed,True),3,changed,1,lambda c:0)
        graph_check(square(3,changed,False),3,changed,1,lambda c:c-1)
    for kind in (False,True):
        for w,L in ((2,2),(4,2),(4,4)):
            xs=ring(w,L,[i%2 for i in range(w)],kind)
            graph_check(xs,w,True,2,lambda c:1+c*(w//L)**2)


def combined(changed):
    # Eight identical headless cut components, path, isolate and optional torus.
    r=11
    path=[{j for j in [i-1,i+1] if 0<=j<r} for i in range(r)]
    parts=[square(1,changed,False)]*8
    if changed:
        parts.append(ring(4,2,[1,1,0,0],True))
    letters=list(dict.fromkeys(x for part in parts for x in part))
    c=size(10+len(letters))
    gs=[graph(xs,*positions(isqrt(len(xs))),letters,1,0,319+i)[0]
        for i,xs in enumerate(parts)]
    g=union([*gs,path,[set()]])
    assert len(g)==2*c*sum(map(len,parts))-8+r+1
    hit=graphs.voters(g,letters,graphs.rule(table),1) if changed else voters(g,letters,rule(table),1)
    assert len(g)-1 in hit and all(x==len(g)-1 or x<len(g)-r-1 for x in hit)
    loss=len(g)//2-len(hit)
    assert loss==(7+r)//2+8*(c-1)+4*c*int(changed)
    print("combined",changed,"order",len(g),"c",c,"deficit",loss)


def moving():
    # Two-step cycle with net displacement one. Repeating a half-word twice
    # makes the head pattern agree at the vertical wrap.
    tags={0:(0,1,((0,0,1),(0,0,0))),1:(1,0,stay)}
    trials=0
    for L in [2,4]:
        w=2*L
        xs=ring(w,L,[0]*w,False)
        for word in product([0,1],repeat=L):
            ys=[replace(x,data=(j%2,0,0,word[(i-(j+1)//2)%L],0))
                for k,x in enumerate(xs) for j,i in [divmod(k,w)]]
            assert failures(ys,w,True,tags)==set(product(range(0,w,L),repeat=2))
            trials+=1
    print("moving words",trials)


def signal_test():
    rnd=Random(17)
    trials=bad=0
    for w in (1,3,5,9,15,31):
        for changed in (False,True):
            assert failures(square(w,changed,True),w,changed)==set()
            assert failures(square(w,changed,False),w,changed)=={(0,0)}
    for k in range(1,8):
        L=2**k
        for p in (1,2,3):
            w=p*L
            for kind in (False,True):
                xs=ring(w,L,[rnd.randrange(2) for _ in range(w)],kind)
                exceptional=failures(xs,w,True)
                assert exceptional==set(product(range(0,w,L),repeat=2))
                trials+=w*w
                bad+=len(exceptional)
    print("periodic cells and failures",trials,bad)


def account(w,L):
    # Translation group on the directed torus. Each distinct labelling of one
    # unlabelled graph comes from all possible choices of its origin.
    words=list(product((0,1),repeat=w))
    sites=[(i,j) for j in range(w) for i in range(w)]
    def views(word):
        xs=ring(w,L,word,True)
        return Counter(tuple(xs[(j+y)%w*w+(i+x)%w] for i,j in sites) for x,y in sites)
    unseen=set(words)
    mass=0
    from fractions import Fraction
    classes=0
    while unseen:
        v=unseen.pop()
        orbit=views(v)
        aut=orbit[tuple(ring(w,L,v,True))]
        assert set(orbit.values())=={aut} and aut*len(orbit)==w*w
        equivalents={u for u in unseen if tuple(ring(w,L,u,True)) in orbit}
        unseen-=equivalents
        assert (len(equivalents)+1)*aut<=w*w
        mass+=Fraction(1,aut)
        classes+=1
    assert mass>=Fraction(2**w,w*w)
    print("translation check",w,L,classes,mass)


def squares4(z):
    pairs={i*i+j*j:(i,j) for i in range(isqrt(z)+1) for j in range(isqrt(z-i*i)+1)}
    for u in pairs:
        if z-u in pairs:
            return pairs[u]+pairs[z-u]
    raise AssertionError


def pad(M,b,D):
    t=(isqrt(M//8)-b)//D
    assert t>=32+(b+D-1)//D
    u=b+D*t
    z,e=divmod(M-8*u*u,2*D*D)
    roots=squares4(z)
    ws=[u+d*D*k for k in roots for d in (-1,1)]
    assert max(roots)<t and min(ws)>=b and all((x-b)%D==0 for x in ws)
    assert M==e+sum(x*x for x in ws)
    return ws,e


def sizes():
    rnd=Random(121)
    trials=0
    for b,D,c in ((1,2,147),(3,2,193),(722,13,615),(2,1,315),(12,17,3301)):
        bound=8*(b+D*(32+(b+D-1)//D))**2
        for a in range(60):
            Q=2*bound if not a else rnd.randrange(2*bound,6*bound)
            n=2*c*Q+2*rnd.randrange(c)
            for canonical in (False,True):
                w=0
                if canonical:
                    u=isqrt(Q//2)//D
                    w=D*(1<<(u.bit_length()-1))
                    assert 8*w*w>Q>=2*w*w
                ws,e=pad(Q-w*w,b,D)
                r=7+n-2*c*Q+2*c*e
                cells=sum(x*x for x in ws)+w*w
                assert 2*c*cells-8+r+1==n
                missing=8*(c-1)+(c*D*D if canonical else 0)
                loss=n//2-(c*cells-8+1-missing)
                assert loss==(7+r)//2+missing
                assert loss<=c*(8+(2+int(canonical))*D**2)
                trials+=1
    print("size fittings",trials)


if __name__=="__main__":
    small_graphs()
    for changed in (False,True):
        combined(changed)
    moving()
    signal_test()
    for w,L in [(2,2),(4,2),(4,4),(6,2),(8,4)]:
        account(w,L)
    sizes()
