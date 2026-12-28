"""Finite tests for the extra contraction, the boundary data and the joint substitution."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
import sys

from coefficients import canonical, layers, orders, region, ring, tickets, union, votes

script = tickets / "l2-count-contacts" / "records.py"
assert sha256(script.read_bytes()).hexdigest()=="8839afb99b354be16551a5647370a9f335b2d81d273654137f213de82eeef98b"
sys.path.insert(0,str(script.parent))
import records as old  # Also checks the digests of its inputs.


def ball(g, seed, allowed, distance):
    seen = set(seed)
    for _ in range(distance):
        seen |= set().union(*(g[u] for u in seen)) & allowed
    return seen


def letter(g, r):
    k, rows = old.record(g, r)
    vs = [r]+sorted(k-{r}, key=lambda v: len(g[v]))
    pos = {v:i for i,v in enumerate(vs)}
    inner = [{pos[w] for w in g[v]&k} for v in vs]
    degrees = tuple(len(g[v]) for v in vs)
    cells = [[0]]+[[i for i in range(1,len(vs)) if degrees[i]==j]
                  for j in sorted(set(degrees[1:]))]
    return degrees, canonical(inner,cells), tuple(sorted(rows))


def check(g, covered, log):
    """Compare every positive and negative query on the projected boundary."""
    universe = set(range(len(g)))
    parts = list(old.components(covered,g))
    live = universe-covered
    slots = dict.fromkeys(live,0)
    for part in parts:
        cut = [(v,w) for v in part for w in g[v]-part]
        assert len(cut)<=2
        ends = {v for v,_ in cut}
        front = ball(g,ends,part,2)
        keep = ball(g,ends,part,5)
        live |= front
        slots.update((v,i) for i,v in enumerate(sorted(keep)))
        for v in part-front:
            assert ball(g,[v],universe,3)<=part
        log["deep"] += len(part-front)
        log["retained"] += len(keep)
        if len(cut)==2:
            log["common outer"] += cut[0][1]==cut[1][1]
            log["common inner"] += cut[0][0]==cut[1][0]
    q,m = old.collapse(g,parts,len(g))
    h,m2,sl = old.quotient(q)
    ids = [m2[v] for v in m]
    fullslots = {v: (slots[v],sl[m[v]]) for v in slots}
    assert len({(ids[v],fullslots[v]) for v in slots})==len(slots)
    log["quotients"]+=1
    for r in live:
        log["front and outside"]+=1
        assert ball(g,[r],universe,3)<=slots.keys()
        a,b,c,_ = layers(g,r)
        k = a | b | {r}
        active = {x for x in a if len(g[x])>1}
        p = {x for x in b if g[x]-a and not active<=g[x]}
        out = {(x,y) for x in b for y in g[x]-k}
        # Direct short tests, with original vertex equality as the oracle.
        reach = {x:ball(g,[x],k,3) for x in b}
        adj = {(x,y):{(v,z) for v,z in out if z==y and v in reach[x]}
               for x,y in out}
        blocks = list(old.components(out,adj))
        accepted = []
        used = set()
        for count in (2,3):
            for choice in combinations(range(len(blocks)),count):
                group = set.union(*(blocks[i] for i in choice))
                src = {x for x,_ in group}
                deg = {len(g[y]) for _,y in group}
                if len(src)!=len(group) or not src<=p or len(deg)!=1:
                    continue
                d, = deg
                if len(src)!=d and not (len(src)==len(p)==2 and d==3):
                    continue
                want = len({y for x,y in group})==1
                paths = [[(r,u,x,y) for u in a & g[x]] for x,y in sorted(group)]
                for arms in product(*paths):
                    how,yes = old.answer(h,ids,fullslots,arms)
                    assert yes==want,(g,covered,r,arms,how,yes,want)
                    log[how,yes]+=1
                    if yes:
                        log["positive",len(src),d]+=1
                if want:
                    assert used.isdisjoint(choice)
                    used.update(choice)
                    accepted.append(group)
        accepted += [v for i,v in enumerate(blocks) if i not in used]
        u = {x for x in b if g[x]-a}-p
        rows = set()
        for group in accepted:
            src = {x for x,_ in group}
            y = next(iter(group))[1]
            rows.add((bool(src&u),bool(u-src),bool(src&p),bool(p-src),len(src)<len(g[y])))
        assert rows==old.record(g,r)[1]


def covers(g):
    deg = list(map(len,g))
    return {v:hit[0] for v in range(len(g))
            if (hit:=region(g,v,deg,len(g)))}


def powerset(vs):
    for i in range(len(vs)+1):
        yield from combinations(vs,i)


def joint():
    log,extra=Counter(),Counter()
    for n,classes in orders():
        exact,selected,recovered=Counter(),Counter(),Counter()
        ids={}
        for g, mass in classes:
            letters=[]
            for r in range(n):
                letters.append(ids.setdefault(letter(g,r),len(ids)))
            hist = tuple(sorted(letters))
            exact[hist,tuple(sorted(letters[r] for r in range(n) if votes(g,r)[0]))]+=mass
            parts = set()
            success = covers(g)
            for sub in powerset(success):
                parts.add(frozenset().union(*(success[r] for r in sub)))
                selected[hist,tuple(sorted(letters[r] for r in sub))]+=mass
                log["selections"]+=1
            for case in parts:
                check(g,case,log)
            # Adverse extension: all other possible covered sets whose
            # nonsingleton connected components have cuts at most two.
            for sub in powerset(range(n)):
                u = frozenset(sub)
                if u in parts:
                    continue
                if all(len(p)>1 and sum(len(g[v]-p) for v in p)<=2
                       for p in old.components(u,g)):
                    check(g,u,extra)
        for (hist,sub),count in selected.items():
            for keep in powerset(sub):
                recovered[hist,keep]+=(-1)**(len(sub)-len(keep))*count
        assert exact==recovered
        print(n,"classes",len(classes),"letters",len(ids),"selected rows",len(selected),
              "true rows",len(exact),"total",sum(exact.values()))
    print("selected", dict(log))
    print("other cuts",dict(extra))


def comb_piece(n, shared=False):
    # A path of centres with a two-edge arm at every centre.
    # The tip of every arm sees at most two continuations via its centre.
    edges = [(3*i,3*i+3) for i in range(n-1)]
    edges += [(3*i+j,3*i+j+1) for i in range(n) for j in (0,1)]
    # Close the path through one or two outside points of degree two.
    edges += [(0,3*n),(3*n-3,3*n if shared else 3*n+1)]
    if not shared:
        edges.append((3*n,3*n+1))
    return old.graph(3*n+1+int(not shared),edges)


def adversarial():
    log=Counter()
    arms=[2,2,1,3,1,2]
    for g in [union(ring(arms),ring(arms)),ring(2*arms)]:
        hit=covers(g)
        parts={frozenset().union(*(hit[r] for r in sub)) for sub in powerset(hit)}
        for p in parts:
            check(g,p,log)
        print("paired",len(hit),"selected unions",len(parts))
    for n in (4,7,25,150):
        for shared in (False,True):
            g=comb_piece(n,shared)
            hit=covers(g)
            selected = set(range(2,3*n,3))
            assert selected<=hit.keys()
            p=set.union(*(hit[r] for r in selected))
            assert p==set(range(3*n))
            check(g,p,log)
            check(g,set.union(*(hit[r] for r in selected if r%2)),log)
    # Arms of an actual link in an unbounded strip, with a covered piece
    # attached across its two ends. All tests use a single connected graph.
    before = log["link",True]
    for m,n in product((6,7,12,40),(4,17)):
        strip=old.strip(m)
        tail=comb_piece(n)
        g=union(tail,strip)
        for a,b in [(3*n,len(tail)+1),(3*n+1,len(g)-1)]:
            g[a].add(b)
            g[b].add(a)
        hit=covers(g)
        p=set.union(*(hit[r] for r in range(2,3*n,3)))
        assert p==set(range(3*n))
        check(g,p,log)
    assert log["link",True]>before
    # Cubic covering pair r,a,b,x,b',a' with v=6,w=7.
    # Vary the extra points over the triangle, two-neighbour, leaf
    # and complete bipartite cases, then try every admissible cut off-cycle.
    before=log["positive",2,3]
    for extra in ([(1,6),(5,7)],[(1,7),(7,5),(6,8)],[(1,7),(7,6),(5,8)],
                  [(1,7),(7,5),(7,6)],[(1,7),(5,8),(6,9)]):
        edges=[(i,(i+1)%6) for i in range(6)]+[(0,6),(2,10),(3,11),(4,12)]+extra
        g=old.graph(13,edges)
        for sub in powerset(range(6,10)):
            if all(len(p)>1 and sum(len(g[v]-p) for v in p)<=2
                   for p in old.components(sub,g)):
                check(g,set(sub),log)
    assert log["positive",2,3]>before
    print("targeted",dict(log))


if __name__=="__main__":
    joint()
    adversarial()
