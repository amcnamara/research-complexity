"""Finite verification of graph influence, colorings and an adverse selector.

All tests use fixed input sizes. They check witnesses and identities.
"""
from itertools import combinations, permutations, product
from math import comb
from profiles import data


def hamming(counts, p, q):
    """Numerator of the mean at p/q with denominator q**(number of bits)."""
    n = len(counts)-1
    return sum(c*p**i*(q-p)**(n-i) for i, c in enumerate(counts))


def graph_pins():
    w = 6
    edges = list(combinations(range(w), 2))
    triangles = [tuple(edges.index(e) for e in combinations(t, 2))
                 for t in combinations(range(w), 3)]
    triangle = lambda z: any(all(z[e] for e in t) for t in triangles)
    witness = set(triangles[0])
    bipartite = {edges.index((0, j)) for j in (3, 4, 5)}
    order = sorted(bipartite) + sorted(set(range(len(edges)))-bipartite)
    perm = dict(zip(sorted(witness)+sorted(set(range(len(edges)))-witness), order))
    alt = lambda z: triangle([z[perm[i]] for i in range(len(edges))])
    _, _, pins = data(len(edges), triangle)
    assert data(len(edges), alt)[2] == pins
    star = [int(i in bipartite) for i in range(len(edges))]
    assert alt(star) and not triangle(star)
    assert not alt([int(i in witness) for i in range(len(edges))])
    # Two three-bit tree majorities. Classify each graph section directly,
    # then compare the count-weighted derivative to the branch product.
    mismatches = [0]*7
    branch = [0]*4
    for x in product((0, 1), repeat=3):
        a = sum(x) >= 2
        branch[sum(x)] += a
        for y in product((0, 1), repeat=3):
            b = sum(y) >= 2
            mismatches[sum(x)+sum(y)] += int(a != b)
    # Count true crossings by toggling each edge from a losing graph.
    n = len(edges)
    upward = [0]*n
    for z in product((0, 1), repeat=n):
        if not triangle(z):
            for i, bit in enumerate(z):
                if not bit and triangle(z[:i]+(1,)+z[i+1:]):
                    upward[sum(z)] += 1
    assert upward == [sum(hi[j]-lo[j] for lo, hi in pins) for j in range(n)]
    full = [0]*(n+6)
    for j, m in enumerate(mismatches):
        for i, v in enumerate(upward):
            full[i+j] += v*m
    for p, q in ((1, 8), (1, 2), (5, 7), (11, 12)):
        a = hamming(branch, p, q)
        assert hamming(full, p, q) == 2*a*(q**3-a)*hamming(upward, p, q)
    print("graph pin words", 2**n, "tree assignments", 2**6, "edge crossings", sum(upward))


def twin(h, mask):
    host = list(product(range(h), repeat=2))
    vertices = list(product(host, (0, 1)))
    active = {e for i, e in enumerate(host) if (mask >> i) & 1}
    def adjacent(a, b):
        x, y = a[0], b[0]
        if x == y:
            return a[1] != b[1] and x in active
        return x[0] != y[0] and x[1] != y[1]
    for mates in permutations(range(h)):
        chosen = set(enumerate(mates))
        if chosen <= active:
            clique = [a for a in vertices if a[0] in chosen]
            assert len(clique) == 2*h and all(adjacent(a,b) for a,b in combinations(clique,2))
            return True, tuple(clique)
    # A deficient row set supplies a coloring on active second copies.
    for rows in range(1 << h):
        ns = {j for i,j in active if rows >> i & 1}
        if len(ns) < rows.bit_count():
            labels = [(0,i) for i in range(h) if not rows >> i & 1] + [(1,j) for j in sorted(ns)]
            assert len(labels) < h
            def color(a):
                (i, j), side = a
                if not side or (i,j) not in active:
                    return i
                return h + labels.index((1,j) if rows >> i & 1 else (0,i))
            assert all(0 <= color(a) < 2*h-1 for a in vertices)
            assert all(color(a) != color(b) for a,b in combinations(vertices,2) if adjacent(a,b))
            return False, tuple(map(color, vertices))
    raise AssertionError("missing Hall witness")


def twin_tests():
    count = 0
    for h in (1, 2, 3):
        m = h*h
        tables = [twin(h, x) for x in range(1 << m)]
        count += len(tables)
        maximal = [x for x in range(1 << m) if not tables[x][0] and
                   all(tables[x | 1 << i][0] for i in range(m) if not (x >> i & 1))]
        for x, y in combinations(maximal, 2):
            assert tables[x | y][0] and tables[x][1] != tables[y][1]
        assert len(maximal) == sum(comb(h,i)*comb(h,i-1) for i in range(1, h+1))
        print("rows", h, "maximal losses", len(maximal))
    print("twin tables", count)


def selector_gap():
    # Two losing selectors in one panel. U,V are two matched edges and
    # W is the crossed host edge. Other matched edges meet both selectors.
    for h in range(2, 9):
        u, v, w = (0,0), (1,1), (0,1)
        rest = {(i,i) for i in range(2, h)}
        a, b = {v,w} | rest, {w,u} | rest
        assert len({j for i,j in a}) < h and len({i for i,j in b}) < h
        def adjacent(x, y):
            if x in ("A", "B"):
                return y in (a if x == "A" else b)
            if y in ("A", "B"):
                return adjacent(y,x)
            return x[0] != y[0] and x[1] != y[1]
        cycle = [u, v, "A", w, "B"]
        for i,j in combinations(range(5), 2):
            assert adjacent(cycle[i],cycle[j]) == (j-i in (1,4))
        assert all(adjacent(x, y) for x in rest for y in cycle)
        assert all(adjacent(x, y) for x,y in combinations(rest, 2))
    print("selector gap for 2 through 8 rows")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    graph_pins()
    twin_tests()
    selector_gap()
