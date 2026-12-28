"""Finite order-eight test of the inner and outer weights. Run with Python 3."""
from collections import Counter
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import combinations, permutations, product
from math import comb, factorial
from pathlib import Path
import sys

tickets = Path(__file__).resolve().parents[1]
six = tickets / "l2-count-six"
assert sha256((six / "coefficients.py").read_bytes()).hexdigest() == \
    "c620166b5f9b7c219faa64af1f38d62eb9d73c8caef934e0de4dd9c92aac498e"
sys.path.insert(0,str(six))
from coefficients import connected, orders, ring, union, votes

N = 8


def region(g,r):
    """Include all simultaneous covers in the multi-source cases."""
    seen = layer = {r}
    for _ in range(3):
        layer = set().union(*(g[x] for x in layer))-seen
        seen = seen | layer
    if not 1<=len(layer)<=3:
        return None
    covers = set.intersection(*(g[x] for x in layer))-seen
    if not covers:
        return None
    assert len(covers)<=2
    return (seen if len(layer)==1 else seen|covers, len(layer), len(covers))


def pieces(selected):
    """The overlap components, regardless of any adjacency between them."""
    groups = []
    for region_set in selected:
        joined = set(region_set)
        rest = []
        for group in groups:
            if group & region_set:
                joined.update(group)
            else:
                rest.append(group)
        groups = rest+[joined]
    return sorted(map(frozenset,groups),key=min)


def coverage(g,s):
    """A marked whole piece with formal outside vertices numbered from s."""
    cores = [hit[0] for r in range(s) if (hit:=region(g,r)) and max(hit[0])<s]
    if len(set().union(*cores))!=s:
        return
    for j in range(1,len(cores)+1):
        ways = sum(1 for sub in combinations(cores,j)
                   if len(set().union(*sub))==s and len(pieces(sub))==1)
        if ways:
            yield j,ways


def eq(items):
    return tuple(items.index(x) for x in items)


def partitions(q):
    if q==0:
        yield ()
    else:
        for p in partitions(q-1):
            for v in range(max(p,default=-1)+2):
                yield p+(v,)


def names(p):
    return range(max(p,default=-1)+1)


def ports(inner,remote,blocks):
    slots = []
    for b in names(blocks):
        indices = [i for i,x in enumerate(blocks) if x==b]
        slots.append((eq([inner[i] for i in indices]),eq([remote[i] for i in indices])))
    # Sorting is for the memo key. Port positions still count separately.
    return tuple(sorted(slots))


def terms(s, classes):
    """Sum labelled inner graphs directly by their unmarked isomorphism classes."""
    if s in (2,3):
        return
    for g,mass in classes:
        if not connected(g):
            continue
        free = [i for i in range(s) if len(g[i])<3]
        for q in range(4):
            weight = Fraction(mass, factorial(s)*factorial(q))
            for inner in product(free,repeat=q):
                if any(len(g[x])+inner.count(x)>3 for x in inner):
                    continue
                for remote in partitions(q):
                    if len(set(zip(inner,remote)))!=q or s+len(set(remote))>N:
                        continue
                    h = [row.copy() for row in g]+[set() for _ in names(remote)]
                    for v,w in zip(inner,remote):
                        h[v].add(w+s)
                        h[w+s].add(v)
                    rows = [(0,1)] if s==1 else list(coverage(h,s))
                    if not rows:
                        continue
                    # The part partition coarsens the remote-vertex partition.
                    for grouping in partitions(len(set(remote))):
                        signature = ports(inner,remote,[grouping[w] for w in remote])
                        for j,ways in rows:
                            yield (s,j,signature),weight*ways


@cache
def choices(first,second):
    a,b = first
    c,d = second
    if len(a)!=len(c):
        return 0
    return sum(eq([c[i] for i in p])==b and eq([d[i] for i in p])==a
               for p in permutations(range(len(a))))


@cache
def match(state):
    if not state:
        return 1
    source = state[-1]
    targets = list(state[:-1])
    used = set()

    def visit(i):
        if i==len(source):
            return match(tuple(sorted(t for t in targets if t)))
        count = 0
        for v, ports_left in enumerate(targets):
            if v in used:
                continue
            for j,p in enumerate(ports_left):
                if (w:=choices(source[i],p)):
                    targets[v] = ports_left[:j]+ports_left[j+1:]
                    used.add(v)
                    count += w*visit(i+1)
                    used.remove(v)
                    targets[v] = ports_left
        return count

    return visit(0)


def assemble(table):
    # After the quotient multinomial, divide by each term multiplicity factorial.
    ans = Counter()
    terms_list = sorted(table.items())
    def extend(start,s,j,lists,weight,copies):
        if s:
            ans[s,j] += weight*factorial(s)*match(tuple(sorted(p for p in lists if p)))
        for i in range(start,len(terms_list)):
            (size,k,ls),factor = terms_list[i]
            if s+size>N:
                break
            c = copies+1 if i==start else 1
            extend(i,s+size,j+k,lists+(ls,),weight*factor/c,c)
    extend(0,0,0,(),Fraction(1),0)
    return ans


def direct(g):
    b=d=0
    for r in range(len(g)):
        hit = region(g,r)
        assert bool(hit)==votes(g,r)[2]
        if hit:
            b+=1
            d+=hit[2]-1
    return b,d


def compare():
    table,exact,wrong = Counter(),Counter(),Counter()
    for n,classes in orders():
        for g,mass in classes:
            b,d = direct(g)
            exact[n,b] += mass
            for i in range(d+1):
                wrong[n,b-d+i] += mass*comb(d,i)*2**i*(-1)**(d-i)
        for row,value in terms(n,classes):
            table[row] += value
    sel = assemble(table)
    print("inner terms",len(table),"residual tables",match.cache_info().currsize)
    for n in range(1,N+1):
        for k in range(n+1):
            assert sel[n,k]==sum(comb(j,k)*exact[n,j] for j in range(k,n+1))
            assert exact[n,k]==sum((-1)**(j-k)*comb(j,k)*sel[n,j] for j in range(k,n+1))
        print(n,"labelled",sum(exact[n,k] for k in range(n+1)),
              "distribution",[exact[n,k] for k in range(n+1)])
        if n%2==0:
            print("middle",exact[n,n//2],"counting witnesses",wrong[n,n//2])
    print("order eight selected",[int(sel[N,k]) for k in range(N+1)])
    assert exact[N,4]!=wrong[N,4]
    double=tuple(range(2))
    triple=tuple(range(3))
    assert choices((double,double),(double,double))==2
    assert choices((triple,triple),(triple,triple))==6
    assert choices(((0,0),double),(double,(0,0)))==2
    assert choices(((0,0),double),((0,0),double))==0


if __name__=="__main__":
    arms=[0,0,0,0,1,0,0,0]
    side=ring(arms)
    print("paired",direct(union(side,side)),direct(ring(arms*2)))
    compare()
