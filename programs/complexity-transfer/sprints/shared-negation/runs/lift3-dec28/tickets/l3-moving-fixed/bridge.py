"""Tiny raw-list controls for component release and a cubic bridge."""
from collections import Counter
from itertools import product

stats = Counter()


def parity(n):
    return n.bit_count() & 1


def possible(X, i):
    return {x >> i & 1 for x in X}


def path():
    # Three peripheral vertices. Edges at slots 0 and 1 join
    # consecutive vertices. Slot 2 leads into the parity circuit.
    # Test all affine lists of dimension 0 or 1 and some planes.
    def pool(allowed):
        words = [i for i in range(8) if i & ~allowed == 0]
        L = [{x} for x in words] + [{x,y} for x in words for y in words if x < y]
        return L + [set(words)] + [{x for x in words if parity(x & a) == b}
                                    for a in [3,5,6,7] for b in [0,1]]
    for L in product(pool(6), pool(7), pool(5)):
        vary = [len(possible(X, 2)) > 1 for X in L]
        edges = [len(possible(L[i],1)) == 2 or len(possible(L[i+1],0)) == 2
                 for i in range(2)]
        # A catalogue of the two regions of size two.
        large = all(edges) or any(edges[i] and vary[i] and vary[i+1] for i in range(2))
        allowed = [{0,1} for _ in L]
        plain = True
        for i in range(2):
            rows = [(x,y) for x,y in product(*L[i:i+2]) if x>>1 & 1 == y & 1]
            plain &= bool(rows)
            for j in range(2):
                allowed[i+j] &= {row[j]>>2 & 1 for row in rows}
        exact = {(x>>2,y>>2,z>>2) for x,y,z in product(*L)
                 if (x>>1&1)==(y&1) and (y>>1&1)==(z&1)}
        pred = set(product(*allowed)) if plain else set()
        assert exact <= pred
        if large:
            stats['escaped'] += 1
            stats['false passes after escape'] += any(
                all(sum(t)%2 != k for t in exact) and any(sum(t)%2 == k for t in pred)
                for k in [0,1])
        else:
            assert pred == exact
            stats['released'] += 1
            stats['nonempty'] += bool(pred)


def core():
    # Two K4s each with one edge subdivided. Join subdivision
    # vertices by a bridge. Project the cycle space to each star.
    edges = [(5*i+u,5*i+v) for i in range(2)
             for u,v in [(0,4),(4,1),(0,2),(0,3),(1,2),(1,3),(2,3)]] + [(4,9)]
    inc = [sum(1<<i for i,e in enumerate(edges) if v in e) for v in range(10)]
    data = {}
    for mask in range(1 << len(edges)):
        p = sum(parity(mask & d)<<i for i,d in enumerate(inc))
        data.setdefault(p, []).append(mask)
    assert len(data) == 512
    for t in range(1024):
        rows = data.get(t ^ 1, [])
        assert bool(rows) == bool(parity(t))
        stats['terminal vectors'] += 1
        if not rows:
            continue
        for d in inc:
            A = {r & d for r in rows}
            assert len(A) == 2**((d & 16383).bit_count()-1)
            assert all((r ^ q) & 16384 == 0 for r in A for q in A)
            stats['local projections'] += 1
    for s in range(1,1023):
        crossing = sum(1<<i for i,(u,v) in enumerate(edges) if ((s>>u)^(s>>v))&1)
        images = {x & crossing for x in data[0]}
        assert len(images) & (len(images)-1) == 0
        # Exact cut codimension via the shore components.
        remaining = set(range(10))
        components = 0
        while remaining:
            components += 1
            frontier = {remaining.pop()}
            while frontier:
                x = frontier.pop()
                for u,v in edges:
                    if x not in [u,v] or ((s>>u)^(s>>v)) & 1:
                        continue
                    y = x ^ u ^ v
                    if y in remaining:
                        remaining.remove(y)
                        frontier.add(y)
        assert len(images) == 2**(crossing.bit_count()-components+1)
        stats['cuts'] += 1


if __name__ == '__main__':
    path()
    core()
    assert stats['false passes after escape'] > 0
    print(dict(stats))
