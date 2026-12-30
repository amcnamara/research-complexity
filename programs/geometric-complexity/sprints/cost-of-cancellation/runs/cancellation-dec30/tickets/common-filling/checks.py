"""Test the correspondence on the reviewed input and abstract incidence models.
This does not construct a PL host or compute any hard optimum.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

prior = (Path(__file__).resolve().parents[5] / "cancellation-boundary"
         / "runs" / "cancellation-boundary-dec29" / "tickets" / "one-host")
sys.path.insert(0, str(prior))
from host import generate, row, prefix


def matching(labels):
    if not labels:
        yield set()
        return
    i, *tail = labels
    for j in tail:
        for rest in matching([k for k in tail if k != j]):
            yield rest | {(i, j)}


def layout(n):
    h = generate(n)
    bits = h["bits"]
    pairs = [(p[0], p[-1]) for p in h["products"]]
    assert len(bits) + len(pairs) == 13*n*(n-1)//2
    return bits, pairs


def check_scores(n):
    bits, pairs = layout(n)
    labels = list(range(1, n+1))
    ties = []
    def test(x, edges=None, y=None):
        z = x | {e: x[e[0]] ^ x[e[1]] for e in pairs}
        # Each patch contributes one inside and one outside unit in this test.
        f = {k: (1-v, v) for k, v in z.items()}
        assert sum(map(sum, f.values())) == len(z)
        w = {k: (i*17 % 31)-15 for i, k in enumerate(z)}
        price = sum((1+max(w[k], 0))*inside+(1+max(-w[k], 0))*outside
                    for k, (inside, outside) in f.items())
        assert price == len(z)+sum(max(c, 0) for c in w.values())-sum(w[k]*z[k] for k in z)
        products = {}
        for u, v in pairs:
            t = f[u][1]+f[v][1]-f[u, v][1]
            assert t == 2*x[u]*x[v]
            products[frozenset((u, v))] = t//2
        # Reconstruct every coordinate using only affine rows of the endpoint.
        if y is not None:
            groups = {v: None if v[0] == 's' else v[1] for v in bits}
            for v, i in groups.items():
                assert x[v] == (0 if i is None else y[i])
            for u, v in pairs:
                i, j = groups[u], groups[v]
                assert products[frozenset((u, v))] == (0 if None in (i, j) else y[i]*y[j])
        else:
            def events(v):
                kind, i, j = v
                ends = [j] if kind == 'a' else [k[2] for k in row(n, i)[:j]]
                return {tuple(sorted((i, k))) for k in ends}
            for v in bits:
                assert x[v] == len(events(v) & edges)
            for u, v in pairs:
                assert products[frozenset((u, v))] == len(events(u) & events(v) & edges)
            penalized = products[frozenset((prefix(1, 1), prefix(1, 2)))]
            assert penalized == int((1, 2) in edges)
            if not penalized:
                ties.append(sorted(edges))
    for e in matching(labels):
        x = {}
        for i in labels:
            done = 0
            x[prefix(i, 0)] = 0
            for t, a in enumerate(row(n, i), 1):
                x[a] = int(tuple(sorted(a[1:])) in e)
                done += x[a]
                x[prefix(i, t)] = done
            assert done == 1
        test(x, edges=e)
    for word in product(range(2), repeat=n):
        y = dict(zip(labels, word))
        x = {v: 0 if v[0] == 's' else y[v[1]] for v in bits}
        test(x, y=y)
    if n == 4:
        assert ties == [[(1, 3), (2, 4)], [(1, 4), (2, 3)]]
    print(n, "marks", len(bits)+len(pairs), "prefix winners", len(ties),
          "correlation words", 2**n)


def patch_test(n):
    # Each S_v is a torus with two triangular holes per incident pair.
    # Label the two rims of each annulus identically in the two tori.
    bits, pairs = layout(n)
    adj = defaultdict(list)
    for i, pair in enumerate(pairs):
        for u in pair:
            adj[u].extend([(i, 0), (i, 1)])
    triangles = {}
    marked = set()
    def tri(u, v, w, sheet):
        key = tuple(sorted((u, v, w)))
        assert len(set(key)) == 3 and key not in triangles
        triangles[key] = sheet
    def mark(vs):
        for u, v in zip(vs, vs[1:]+vs[:1]):
            edge = tuple(sorted((u, v)))
            assert edge not in marked
            marked.add(edge)
    def rim(i, end, j):
        return (-1-i, end, j)
    for vi, bit in enumerate(bits):
        width = 3*len(adj[bit])
        name = {}
        holes = set()
        for k, (i, end) in enumerate(adj[bit]):
            holes.add((3*k, 0))
            for j, point in enumerate(((3*k, 0), (3*k+1, 0), (3*k+1, 1))):
                name[point] = rim(i, end, j)
        def point(x, y):
            a, b = x % width, y % 4
            return name.get((a, b), (vi, a, b))
        mark([point(x, 3) for x in range(width)])
        for x, y in product(range(width), range(4)):
            a, b, c, d = point(x, y), point(x+1, y), point(x+1, y+1), point(x, y+1)
            if (x, y) not in holes:
                tri(a, b, c, bit)
            tri(a, c, d, bit)
    for i, e in enumerate(pairs):
        mark([rim(i, 0, j) for j in range(3)])
        for j in range(3):
            k = (j+1) % 3
            a, b, c, d = rim(i, 0, j), rim(i, 0, k), rim(i, 1, k), rim(i, 1, j)
            tri(a, b, c, e)
            tri(a, c, d, e)
    cofaces = defaultdict(list)
    for t in triangles:
        for edge in combinations(t, 2):
            cofaces[edge].append(t)
    assert marked <= set(cofaces)
    seams = Counter()
    parent = {t:t for t in triangles}
    def find(t):
        while t != parent[t]:
            parent[t] = parent[parent[t]]
            t = parent[t]
        return t
    def join(u, v):
        parent[find(u)] = find(v)
    for edge, around in cofaces.items():
        names = {triangles[t] for t in around}
        if len(around) == 3:
            e, = [k for k in names if k in pairs]
            assert names == {e, *e}
            seams[e] += 1
        else:
            assert len(around) == 2 and len(names) == 1
            if edge not in marked:
                join(*around)
    assert seams == Counter({e: 6 for e in pairs})
    assert len({find(t) for t in triangles}) == len(bits)+len(pairs)
    for edge, around in cofaces.items():
        if edge not in marked:
            for t in around[1:]:
                join(around[0], t)
    assert len({find(t) for t in triangles}) == 1
    print(n, "abstract surface triangles", len(triangles), "three-sheet edges", sum(seams.values()))


if __name__ == "__main__":
    for size in (4, 6, 8):
        check_scores(size)
    patch_test(4)
