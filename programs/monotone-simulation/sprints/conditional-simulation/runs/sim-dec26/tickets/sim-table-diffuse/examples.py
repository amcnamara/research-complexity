"""Reproduce the two HC gadgets and a rounding control using exact arithmetic."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt, prod
from random import Random
from prefix import harm

def edges(vertices):
    return set(combinations(sorted(vertices), 2))

def pick(s, n):
    assert 0 <= n <= len(s)
    return set(sorted(s)[:n])

def subsets(s):
    for n in range(len(s)+1):
        for t in combinations(s, n):
            yield set(t)

def gadget_controls():
    # A positive base using all triangles. Every subchoice of valid negatives
    # is tested, including the fallback. High layer uses arbitrary indicators.
    v = 6
    graph = edges(range(v))
    order = sorted(graph)
    base = [edges(t) for t in combinations(range(v), 3)]
    exemption = [set(order[i:i+5]) for i in (0,5,10)]
    low = high = masks = 0
    for w in (5,6):
        for y0 in combinations(order, w):
            y = set(y0)
            yes = any(c <= y for c in base)
            missing = graph-y
            if w == 6:
                high += 1
                for q in (set(), y, graph):
                    on = all(e in q or e in missing for e in graph)
                    fallback = all(e in y or e in missing for e in graph)
                    assert (yes and (on or fallback)) == yes
                continue
            if not yes:
                continue
            low += 1
            b = len(y & edges(range(3))) % 3
            options = [missing-e for i,e in enumerate(exemption) if i != b]
            request = set(sorted(missing)[::4])
            for z in subsets(missing):
                masks += 1
                fallback = y | z == graph
                sharp = fallback or (graph-request) | z == graph
                assert sharp == (request <= z)
                veto = fallback or any(y | z | e == graph
                                       for i,e in enumerate(exemption) if i != b)
                assert veto == any(t <= z for t in options)
            adaptive = sum(min(len(t & e) for t in options)
                           for e in exemption)
            assert adaptive <= 5
    print('two-layer controls: low yes, high graphs, genuine submasks',low,high,masks)

def encode():
    v = 64
    colors = [set(range(i, v, 8)) for i in range(8)]
    graph = edges(range(v))
    n = len(graph)
    blocks = {}
    for u,w in sorted(graph):
        key = tuple(sorted((u%8,w%8)))
        blocks.setdefault(key,set()).add((u,w))
    assert len(blocks) == 36 and sum(map(len,blocks.values())) == n
    order = sorted(graph)
    rng = Random(351)
    rng.shuffle(order)
    rank = {e:i+1 for i,e in enumerate(order)}
    seen = set()
    rows = 0
    for m,k,d in [(320,160,F(1,10)),(320,320,F(1,5))]:
        q = int(d*k)+1
        factor = F(m-k+q,m)/(F(q,k)+harm(n,k))
        limit = factor*(d+F(1,k))/(1-d)
        def weight(e):
            return F(1,m) if rank[e] <= k-q else factor/max(k,rank[e])
        assert sum(map(weight,order)) == 1
        for i in (k,k+1,2*k,n):
            for turn in range(32+len(blocks) if i==k else 32):
                E = set(rng.sample(order,i) if turn else order[:i])
                if turn >= 32:
                    target = list(blocks.values())[turn-32]
                    E = target | set([e for e in order if e not in target][:i-len(target)])
                last = set(sorted(E,key=rank.get)[-int(d*i)-1:])
                assert sum(map(weight,last)) <= limit
                key = max(blocks,key=lambda a:len(last & blocks[a]))
                block = blocks[key]
                request = block & last
                seen.add(key)
                assert 36*len(request) > d*i
                clique = edges(pick(set(range(v))-colors[key[0]]-colors[key[1]],v//2))
                fixed = clique | {min(b) for a,b in blocks.items() if a != key}
                marker = dict(zip(sorted(block),sorted(graph-fixed-block),strict=False))
                assert len(marker) == len(block)
                base = fixed | {marker[e] for e in request}
                free = graph-fixed-block-set(marker.values())
                for w in ((n+2)//3,n//2,2*n//3):
                    y = base | pick(free,w-len(base))
                    assert len(y) == w and clique <= y
                    assert [a for a,b in blocks.items() if not y & b] == [key]
                    decoded = {e for e,p in marker.items() if p in y}
                    assert decoded == request <= E and decoded.isdisjoint(y)
                    assert sum(map(weight,decoded)) <= limit
                    rows += 1
    print('encoded low graphs, distinct empty blocks',rows,len(seen))
    assert len(seen) == 36

def veto_counts():
    tests = 0
    for v in (192,257,544,1001):
        n = comb(v,2)
        k = (v+1)//2
        w = (n+2)//3
        l = isqrt(n)
        m = n//l
        assert m*l <= n
        def counts(V,K):
            return (comb(K,2),comb(V-K,2),K*(V-K))
        caps = counts(v,v//2)
        clique = counts(k,k//2)
        for b in range(l):
            f = caps[0]//3
            f += (b-f)%l
            h = caps[1]//3
            high = [f,h,w-f-h]
            assert high[0]%l == b
            assert all(c <= x <= u for x,c,u in zip(high,clique,caps))
            # For any fixed law, the expected absent mass is at least this.
            lower = min(1-F(x,u) for x,u in zip(high,caps))-F(1,2)
            assert lower > F(1,10) and F(1,l) < lower
            tests += 1
    print('forbidden indices with feasible class counts',tests)

def rounding():
    # Rational exponential base 2, marginals in {0,1/2,1}. The product
    # uses base 4 for the actual price. Check concavity at each split.
    rng = Random(69)
    total = 0
    for m in range(1,9):
        for _ in range(16):
            sets = [set(rng.sample(range(10),m)) for _ in range(5)]
            x = [F(sum(i in s for s in sets),5) for i in range(10)]
            q = [tuple(rng.randrange(3) for i in x) for _ in range(6)]
            def val(x):
                return sum(prod(1+xi*(2**z-1) for xi,z in zip(x,row)) for row in q)
            init = val(x)
            while (idx := [i for i,t in enumerate(x) if 0 < t < 1]):
                i,j = idx[:2]
                a,b = min(x[i],1-x[j]), min(x[j],1-x[i])
                y,z = list(x),list(x)
                y[i] -= a
                y[j] += a
                z[i] += b
                z[j] -= b
                costs = val(y),val(z)
                assert b*costs[0]+a*costs[1] <= (a+b)*val(x)
                x = y if costs[0]<=costs[1] else z
                total += 1
            assert sum(x)==m and val(x)<=init
    print('opposite rounding steps',total)

if __name__ == '__main__':
    gadget_controls()
    encode()
    veto_counts()
    rounding()
