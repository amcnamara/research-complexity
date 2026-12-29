"""Exact controls for the structural compression and the one-sink example.

No spectral identities are assumed in these tests. We test the finite
packing, fixed budgets and switch scheduling surrounding those identities.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def edge(u, v):
    return tuple(sorted((u, v)))


def packing(p, d, edges):
    # Greedy proper vertex colors, including inputs with parallel edges.
    g = d + 1
    colors = {}
    for u in range(p):
        used = {colors[v] for e in edges if u in e for v in e if v in colors}
        colors[u] = next(a for a in range(g) if a not in used)
    assert len(edges) == d*p//2
    assert all(colors[u] != colors[v] for u, v in edges)
    copies = 2**g
    assigned = {}
    for r in range(g):
        for i, pair in enumerate(edges):
            v = i % p
            b = (r + colors[v]) % g
            assigned[r, i] = tuple(b*p + x for x in pair)
    actual, triangles = Counter(), Counter()
    for u, v in assigned.values():
        actual[edge(u, v)] += copies*d//4
    for r, component in product(range(g), range(d//2)):
        for u, v in edges:
            a = assigned[r, component*p + u]
            b = assigned[r, component*p + v]
            assert len(set(a + b)) == 4
            for mask in range(copies):
                x = a[mask >> colors[u] & 1]
                y = b[mask >> colors[v] & 1]
                actual[edge(x, y)] += 1
            for pair1, pair2 in ((a, b), (b, a)):
                for w in pair2:
                    triangles[tuple(sorted((*pair1, w)))] += copies//8
    from_triangles = Counter()
    for triangle, count in triangles.items():
        for pair in combinations(triangle, 2):
            from_triangles[pair] += count
    assert from_triangles == actual
    incidence = Counter()
    for (u, v), count in actual.items():
        assert u != v
        incidence[u] += count
        incidence[v] += count
    degree = 3*d*d*copies//4
    assert incidence == Counter({i: degree for i in range(g*p)})
    print("packed", p, d, "degree", degree, "triangles", triangles.total())


def center(xs, bs, x):
    # Denominators are exact even when one of the anchor pairs has price zero.
    d = len(xs)
    assert max(map(abs, bs)) <= x
    h = F(sum(bs), d)
    avg = lambda f: sum(f(j, k) for j, k in product(range(d), repeat=2)) / F(d*d)
    def z(j, k):
        return F(x*x-bs[j]*bs[k], 2*x) if x else F(0)
    y = F(sum(xs), d)
    m = F(sum(min(x, r) for r in xs), d)
    v = avg(lambda j, k: abs(xs[j]-xs[k]))
    val = avg(lambda j, k: F(xs[j]+xs[k], 4) + F(abs(xs[j]-xs[k]), 8)
              + z(j, k) + F(min(z(j, k), xs[j]), 8))
    assert val + abs(h) >= (x+y)/2 + (v+m)/16
    paired = F(sum(abs(r - xs[i ^ 1]) for i, r in enumerate(xs)), d)
    assert v >= paired/2


def charges():
    for x in range(4):
        for xs in product(range(4), repeat=2):
            for bs in product(range(-x, x+1), repeat=2):
                center(xs, bs, x)
    # Four incidences with repetitions, both signs, a perfectly balanced cut.
    for xs in product((0, 7), repeat=4):
        for bs in product((-7, 0, 7), repeat=4):
            center(xs, bs, 7)
    # Two triangles on the same vertices with arbitrary oriented choices.
    # Test vector coefficients before pairing terms across the classes.
    triangles = [(0, 1, 2), (0, 1, 2), (0, 2, 3), (1, 3, 2)]
    for r in range(31):
        first = Counter()
        second = Counter()
        target = Counter()
        for n, triangle in enumerate(triangles):
            for i in triangle:
                for j, k in (tuple(u for u in triangle if u != i),
                             tuple(u for u in reversed(triangle) if u != i)):
                    a = F((11*i+7*j+5*k+3*n+r) % 31, 30)
                    first[j] += a
                    first[k] += 1-a
                    second[j] += (1-2*a)/2
                    second[k] -= (1-2*a)/2
                    target[j] += F(1, 2)
                    target[k] += F(1, 2)
        assert all(first[i] + second[i] == target[i] for i in target)
    print("center and paired-charge checks passed")


def round_switches(n):
    # Triangle with terms intentionally correlated between replicas and walks.
    # Several walks contain the same neighbor in both positions.
    verts = range(3)
    walks = [(i, j, k) for i, j, k in product(verts, repeat=3) if j != i != k]
    events = [tuple(sorted(set(w))) for w in walks]
    terms = [[((r//(w+1)) % 2 if w < 3 else (r + w) % 2) for r in range(n)]
             for w in range(len(walks))]
    probabilities = [F(17, 32), F(15, 32), F(1, 2)]
    masks = [[None]*n for _ in verts]
    parts = []
    for i in verts:
        groups = defaultdict(list)
        for r in range(n):
            key = tuple((terms[w][r], tuple(masks[j][r] for j in e if j < i))
                        for w, e in enumerate(events) if i in e)
            groups[key].append(r)
        parts.append(len(groups))
        for group in groups.values():
            split = int(len(group) * probabilities[i])
            for m, r in enumerate(group):
                masks[i][r] = int(m < split)
    largest = F(0)
    for w, e in enumerate(events):
        hist = Counter((terms[w][r], tuple(masks[i][r] for i in e)) for r in range(n))
        for t in range(2):
            for word in product(range(2), repeat=len(e)):
                target = terms[w].count(t) * prod(probabilities[i] if b
                           else 1-probabilities[i] for i, b in zip(e, word))
                error = abs(hist[t, word]-target)
                largest = max(largest, error)
                assert error <= sum(parts[i] for i in e)
    # If every site uses the first half as its plus set, individual
    # marginals are correct at bias zero but two neighbors never disagree.
    naive = [[int(r < n//2) for r in range(n)] for _ in verts]
    joint = Counter(zip(naive[0], naive[1]))
    assert n % 2 == 0 and all(sum(bits) == n//2 for bits in naive)
    assert abs(joint[0, 1] - n//4) > sum(parts)
    print("switch replicas", n, "parts", parts, "max count error", largest)


def one_sink(n):
    zero = (0,) * (2*n+2)
    words = list(product((0, 1), repeat=len(zero)))
    count = 0
    for data in product((0, 1), repeat=n):
        for addresses in product(range(n), repeat=n):
            source2 = (1, 0, *data, *((0,)*n))
            sink = (1, 1, *data, *(data[i] for i in addresses))
            found = []
            for w in words:
                v = (1, w[0], *data, *(w[2+i] for i in addresses))
                back = (v[1], 0, *(v[1]*b for b in data), *((0,)*n))
                if back == w:
                    found.append((w, v))
            assert found == [(zero, source2), (source2, sink)]
            count += 1
    print("one-sink tables, words", count, count * len(words))


if __name__ == "__main__":
    packing(2, 4, [(0, 1)]*4)
    packing(5, 4, list(combinations(range(5), 2)))
    packing(8, 4, list(product(range(4), range(4, 8))))
    packing(4, 6, list(combinations(range(4), 2))*2)
    charges()
    round_switches(16384)
    round_switches(65536)
    one_sink(4)
