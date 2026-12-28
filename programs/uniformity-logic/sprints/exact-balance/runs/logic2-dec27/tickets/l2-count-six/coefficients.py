"""Finite coefficient checks at orders one through eight. Python 3, no packages."""
from collections import Counter
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import comb, factorial
from pathlib import Path
import sys

tickets = Path(__file__).resolve().parents[1]
for f, h in {
    'l2-local-five/controls.py': '153705e7ab909cd9d69c0f5780d104762786da4ea44646ed03ccd269565984cb',
    'l2-count-four/direct.py': '7e7d93933fe69fc8d2ac69059efe01031149f77b3704d3a40ce2642ef0622b3f',
    'l2-count-four/difference.py': '24085df801bf25ac498cc6a0b7acc4aab87da68611fca8f59d0cb8c19d8874f5',
}.items():
    assert sha256((tickets / f).read_bytes()).hexdigest() == h
sys.path[:0] = [str(tickets / 'l2-local-five'), str(tickets / 'l2-count-four')]
from controls import votes, ring, path, union, rows, layers
from direct import canonical


def orders():
    """Largest-label insertion using the pinned exact canonical key."""
    table = {(): ([], 1)}
    for v in range(8):
        nxt = {}
        for g, count in table.values():
            free = [x for x, row in enumerate(g) if len(row) < 3]
            for size in range(4):
                for chosen in combinations(free, size):
                    h = [row.copy() for row in g]+[set(chosen)]
                    for x in chosen:
                        h[x].add(v)
                    key = canonical(h, [list(range(v+1))])
                    nxt[key] = h, count+nxt.get(key, (None, 0))[1]
        table = nxt
        yield v+1, tuple(table.values())


def region(g, r, deg, size):
    """Return the forced set and the number of covers. Exterior points start at size."""
    a = g[r]
    b = set().union(*(g[u] for u in a))-a-{r}
    k = {r} | a | b
    if max(k) >= size:
        return None
    c = set().union(*(g[u] for u in b))-k
    h = {x for x in c if deg[x] > len(g[x] & b)}
    covers = [u for u in b if h and h <= g[u]]
    if not covers:
        return None
    core = k | (c-h) | {x for x in h if len(g[x] & b) == 2}
    if max(core) >= size:
        return None
    assert sum(len(g[v]-core) for v in core) <= len(h) <= 2
    return core, len(covers)


def connected(g):
    seen = {0}
    while True:
        more = set().union(*(g[v] for v in seen))-seen
        if not more:
            return len(seen)==len(g)
        seen |= more


def direct(g):
    deg = list(map(len, g))
    k = doubled = 0
    for r in range(len(g)):
        hit = region(g, r, deg, len(g))
        assert bool(hit) == votes(g, r)[0]
        if hit:
            k += 1
            assert hit[1] in (1,2)
            doubled += hit[1]-1
    return k, doubled


def pieces(size, classes):
    """Independent finite inner table from connected classes, without a layer DP."""
    if size < 3:
        return
    for g, mult in classes:
        if not connected(g):
            continue
        free = [i for i in range(size) if len(g[i]) < 3]
        # Ordered blocks of numbered exits, in order of first occurrence.
        for blocks in ((), (1,), (2,), (1,1)):
            if size+len(blocks)>8:
                continue
            q = sum(blocks)
            for ends in product(free, repeat=q):
                if q==2 and ends[0]==ends[1] and (blocks==(2,) or len(g[ends[0]])>1):
                    continue
                h = [x.copy() for x in g]+[set() for _ in blocks]
                for x,y in zip(ends, (size+i for i,b in enumerate(blocks) for _ in range(b))):
                    h[x].add(y)
                    h[y].add(x)
                for outer in product(*(range(b,4) for b in blocks)):
                    deg = list(map(len,h[:size]))+list(outer)
                    cores = [a[0] for r in range(size) if (a:=region(h,r,deg,size))]
                    if len(set().union(*cores))!=size:
                        continue
                    signature = tuple(zip(blocks,outer))
                    for j in range(1,len(cores)+1):
                        count = sum(len(set().union(*p))==size for p in combinations(cores,j))
                        if count:
                            yield (size,j,signature), Fraction(mult*count,factorial(size)*factorial(q))


def compatible(a,b):
    # Each port tuple gives piece bit, edge multiplicity, outside degree.
    u,x,i = a
    v,y,j = b
    if u and v:
        return False
    if not u and not v:
        return x==y==1
    return x==y and i==j


@cache
def join(state):
    """Fixed labelled vertices with port lists. Sorted residual lists merge states."""
    if not state:
        return 1
    source = state[-1]
    target = list(state[:-1])
    used = set()
    def visit(i):
        if i==len(source):
            return join(tuple(sorted(x for x in target if x)))
        total = 0
        for k, ports in enumerate(target):
            if k in used:
                continue
            for j, port in enumerate(ports):
                if compatible(source[i], port):
                    used.add(k)
                    target[k] = ports[:j]+ports[j+1:]
                    total += visit(i+1)
                    target[k] = ports
                    used.remove(k)
        return total
    return visit(0)


def positive(inner):
    # Combining quotient assignments and division by m! gives 1/prod population!.
    items = []
    for weights in ((), (1,), (1,1), (1,1,1), (2,), (1,2), (2,1)):
        ports = tuple((0,b,sum(weights)) for b in weights)
        items.append((1,0,ports,Fraction(1,factorial(len(ports)))))
    for (s,j,signature), val in sorted(inner.items()):
        items.append((s,j,tuple((1,b,i) for b,i in signature),val))
    ans = Counter()
    def add(start,n,k,ports,val,last):
        if n:
            ways = join(tuple(sorted(p for p in ports if p)))
            ans[n,k] += val*ways*factorial(n)
        for i in range(start,len(items)):
            s,j,p,c = items[i]
            if n+s>8:
                break
            copies = last+1 if i==start else 1
            add(i,n+s,k+j,ports+(p,),val*c/copies,copies)
    add(0,0,0,(),Fraction(1),0)
    return ans


def controls():
    arms = [2,2,1,3,1,2]
    base = ring(arms)
    left, right = union(base,base), ring(2*arms)
    for g in (left,right):
        a,b,c,_ = layers(g,0)
        h = sorted(x for x in c if g[x]-b)
        print("site 0",h,"parents",[sorted(g[x]&b) for x in h],"votes and double covers",direct(g))
    assert [direct(g)[0] for g in (left,right)]==[12,10]
    assert all(rows(left,r)==rows(right,r) for r in range(34))
    # Short padding makes the first graph balanced.
    pad = union(path(8),path(8),path(2),path(2),path(2))
    for g in (left,right):
        f = union(g,pad)
        b,d = direct(f)
        print("padded",len(f),b,d,"true middle",int(b==len(f)//2),
              "counting witnesses",2**d if b==len(f)//2 else 0)
        assert b<=len(f)//2


def replay():
    table = Counter()
    truth, wrong = Counter(), Counter()
    for n, classes in orders():
        for g, count in classes:
            b,d = direct(g)
            truth[n,b] += count
            # Per root the wrong factor is z or 2z-1.
            for i in range(d+1):
                wrong[n,b-d+i] += count*comb(d,i)*2**i*(-1)**(d-i)
        for key,val in pieces(n,classes):
            table[key] += val
    a = positive(table)
    print("piece rows",len(table),"residual states",join.cache_info().currsize)
    for n in range(1,9):
        for j in range(n+1):
            assert a[n,j]==sum(truth[n,b]*comb(b,j) for b in range(j,n+1))
            assert truth[n,j]==sum(a[n,k]*comb(k,j)*(-1)**(k-j) for k in range(j,n+1))
        print(n, "distribution", [truth[n,j] for j in range(n+1)],
              "wrong middle" if n%2==0 else "",wrong[n,n//2] if n%2==0 else "")
    print("order 8 selected",[int(a[8,j]) for j in range(9)])
    assert sum(truth[8,j] for j in range(9))==5651384
    assert wrong[8,4]!=truth[8,4]


if __name__=="__main__":
    controls()
    replay()
