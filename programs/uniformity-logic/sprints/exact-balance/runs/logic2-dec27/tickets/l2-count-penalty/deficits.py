"""Check the partial-permutation bound and the one-isolate graph cases."""
from collections import Counter
from dataclasses import replace
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations
from math import factorial, isqrt
from pathlib import Path
import sys

TICKETS=Path(__file__).resolve().parents[1]
MASS=TICKETS/"l2-clock-mass"
assert sha256((MASS/"count.py").read_bytes()).hexdigest()==\
    "647a6b0df6eddb49f0591ac92e5eab92d86571fdfb4f78706d0ea524d8f1801d"
sys.path.insert(0,str(MASS))
from count import decorations
from replay import graph, voters, positions, labels, rule, fixture, size, union
from ports import make


def ceildiv(a,b):
    return (a+b-1)//b


def simple(n,q,c):
    return 4+6*(isqrt(n-1)+1)+32*n.bit_length()+ceildiv(q.bit_length()*n,2*c-1)


def permutations_test():
    for m in range(7):
        P=list(permutations(range(m)))
        pairs=Counter()
        for h in P:
            V=Counter()
            for v in P:
                image=[0]*m
                for i in range(m):
                    image[v[i]]=v[h[i]]
                k=sum(a!=b for a,b in zip(h,image))
                assert k==sum(v[h[i]]!=h[v[i]] for i in range(m))
                pairs[k]+=1
                V[tuple(image)]+=1
            assert set(V.values())=={V[h]}
        part=[1]+[0]*m
        for i in range(1,m+1):
            for j in range(i,m+1):
                part[j]+=part[j-i]
        assert pairs[0]==factorial(m)*part[m] and not pairs[1] and not pairs[2]
        for t in range(m+1):
            assert sum(pairs[i] for i in range(t+1))<=pairs[0]*(m+1)**t
        print("maps",m,sorted(pairs.items()))
    # At a voting site store both directions and both orders of the square.
    # Arbitrarily pair all remaining slots, checking every voting square again.
    total=0
    for m in range(1,5):
        for h in permutations(range(m)):
            for v in permutations(range(m)):
                comm=[i for i in range(m) if h[v[i]]==v[h[i]]]
                for mask in range(1<<len(comm)):
                    good={x for i,x in enumerate(comm) if (mask>>i)&1}
                    def options(f,g):
                        src=good|{f.index(i) for i in good}|{g[i] for i in good}
                        free=[i for i in range(m) if i not in src]
                        for order in permutations(free):
                            out=list(f)
                            for a,b in zip(free,order):
                                out[a]=f[b]
                            yield out
                    for a in options(h,v):
                        for b in options(v,h):
                            assert all(a[b[x]]==b[a[x]]==h[v[x]] for x in good)
                            total+=1
    print("partial completions",total)


def erase_heads(row):
    return [replace(site,data=(*site.data[:3],0,0)) for site in row]


def damaged_graphs():
    # In these finite tests restrict the alphabet to letters in the fixtures.
    row=labels(2)
    checked=rule(fixture(1)[1])
    bad=erase_heads(row)
    letters=list(dict.fromkeys(row+bad))
    k=10+len(letters)
    c=size(k)
    h,v=positions(2)
    good,true=graph(row,h,v,letters,1,1,11)
    assert len(good)==8*c and len(true)==4*c
    def check(name,g,want=None):
        assert len(g)%2==0
        got=voters(g,letters,checked,1)
        loss=len(g)//2-len(got)
        if want is not None:
            assert loss==want,(name,loss,want)
        print(name,len(g),len(got),loss)
        return loss
    check("clean",good,0)
    check("one edge",union([good,[{1},{0}]]),1)
    extra=[{1,2,3},{0,2,3},{0,1,3},{0,1,2}]
    check("junk",union([good,extra]),2)
    check("separately added isolate",graph(row,h,v,letters,1,0,17)[0]+[set()],0)
    check("three isolates",good+[set(),set()],2)
    comp=graph(row,h,v,letters,1,0,11)[0]
    check("no isolate pair",union([comp,comp]),len(comp))
    check("three corners",union([comp,comp,good]),1)
    check("one corner tail fails",graph(bad,h,v,letters,1,1,20)[0],c-1)
    arms,blocks=make([letters.index(t) for t in row],h,v,k,99)
    def disconnect(x,y):
        arms[x].remove(y)
        arms[y].remove(x)
    # Keep the spare corner terminal as the unique isolate.
    disconnect(*blocks[0][1][-2:])
    check("restored",arms,0)
    disconnect(blocks[0][2][4],blocks[h[0]][2][5])
    assert check("open seam",arms)>0
    # Relabelled crossed orders with no open end.
    hh=h.copy()
    hh[0],hh[1]=hh[1],hh[0]
    assert check("wrong joins",graph(row,hh,v,letters,1,1,34)[0])>0
    print("test alphabet",len(letters),"c",c)


def budgets():
    for n in range(2,62,2):
        # At these orders there cannot be any checked cell in the original product.
        for q in (192,400,10**8):
            c=3+8*(q+11)
            h=simple(n,q,c)
            assert h>=6*n.bit_length()+4
        for z in range(21):
            for numer in range(16):
                tail=Fraction(numer,120)
                for a in range(max(0,8*z-2),8*z+4):
                    if abs(Fraction(a,8)-z-tail)<=Fraction(1,8):
                        assert (a+4)//8==z
                        assert (a>=4)==bool(z)
    print("integer recovery checked")


def tiny_orders():
    """All graphs fit below one cell, so only an isolated mark can win."""
    letters=labels(2)
    def unreachable(*args):
        raise AssertionError("no checked cell fits")
    for n in (2,4,6):
        counts=Counter()
        edges=list(combinations(range(n),2))
        for mask in range(1<<len(edges)):
            g=[set() for _ in range(n)]
            for i,(x,y) in enumerate(edges):
                if mask>>i&1:
                    g[x].add(y)
                    g[y].add(x)
            if max(map(len,g))>3:
                continue
            hits=voters(g,letters,unreachable,1)
            live=[x for x in range(n) if g[x]]
            permitted=len(live)==n-1 and any(len(g[x])<len(live)-1 for x in live)
            assert hits==(set(range(n))-set(live) if permitted else set())
            counts[len(hits)]+=1
        h=simple(n,192,3+8*(192+11))
        raw=sum(pop<<(h*b) for b,pop in counts.items())
        weighted=sum(Fraction(pop,1<<(h*(n//2-b))) for b,pop in counts.items())
        assert Fraction(raw,factorial(n)<<(h*n//2))==weighted/factorial(n)<=Fraction(1,15)
        print("all graphs",n,sorted(counts.items()))


if __name__=="__main__":
    permutations_test()
    damaged_graphs()
    budgets()
    tiny_orders()
