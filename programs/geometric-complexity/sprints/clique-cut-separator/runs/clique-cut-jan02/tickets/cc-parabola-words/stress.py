"""Small integer check of the polygon with a common star and all word columns."""

from itertools import combinations, product

m, depth = 6, 4
labels = range(1, m + 1)
triples = list(combinations(labels, 3))
N = len(triples)
weights = [6 ** i for i in reversed(range(depth))]
H = 4 * sum(weights)
words = [None, *product((0, 1), repeat=m)]
mono = [[int(x is not None and len({x[i-1] for i in e}) == 1) for e in triples]
        for x in words]
signs = list(product((-1, 1), repeat=depth))
vertices = [None, *signs]


def polygon(string):
    a = 0
    bounds, z = [], []
    for w, s in reversed(list(zip(weights, string))):
        b = w + 2*a
        assert b > 0
        a = s*b
        bounds.append(b)
        z.append(a)
    return list(reversed(bounds)), list(reversed(z))


def folding(M, u):
    w, numerator, entries = u, 0, []
    for weight in weights:
        numerator += weight * abs(w)
        entries.extend([abs(w)+w, abs(w)-w])
        w = 2*abs(w)-M
    return numerator, entries


def columns(q, bits):
    # Scale columns by 2N, and put the divisor H on the polygon row side.
    n = sum(bits)
    zeros = [0]*N
    if q is None:
        return [2*(N-n), 0, 0, *[2*N*i for i in bits], *zeros, *[0]*(2*depth)]
    bounds, z = polygon(q)
    terms = [N*(b-s*a) for b, a in zip(bounds, z) for s in (1, -1)]
    return [0, 2*(N-n), 2*N, *zeros, *[2*N*i for i in bits], *terms]


def square(M, u, v):
    # Independent choices, now with total mass 4 M^2.
    return {(i, j, 5): (M+s*u)*(M+t*v)
            for i, s in [(1, 1), (2, -1)] for j, t in [(3, 1), (4, -1)]}


def incidences(law):
    counts = [sum(w for e, w in law.items() if i in e) for i in labels]
    return sum(law.values()), counts[0]-counts[1], counts[2]-counts[3]


def payments(law, g, tail, M, v):
    # Scale payments by HN. All sample masses are even.
    A = max(0, g-H*v)
    B = H*max(0, v-M//2)
    C = max(0, H*v-g)-B
    base = [H*N*law.get(e, 0) for e in triples]
    return [N*A, N*B, N*C, *[w+A for w in base], *[w+B for w in base],
            *[N*w for w in tail]]


rows = [('zero', {})]
D = H*2**depth
for k in range(-2**depth, 2**depth+1):
    a = H*k
    num, _ = folding(D, a)
    assert num % H == 0
    for b in (-D, 0, num//H-1, num//H, num//H+1, D//2, D):
        rows.append(('square', square(D, a, b)))
for e in triples:
    if 3 in e and 4 not in e:
        law = {e: 4}
    else:
        f = next(f for f in triples if 3 in f and 4 not in f and len(set(e) & set(f)) == 2)
        law = {e: 1, f: 3}
    edges = set().union(*(set(combinations(t, 2)) for t in law))
    assert {t for t in triples if set(combinations(t, 2)) <= edges} == set(law)
    rows.append(('prescribed', law))


width = 2*N + 2*depth + 3
cols = {q: [columns(q, bits) for bits in mono] for q in vertices}
winner_set, visible_on_square, above_graph = set(), set(), set()
ties = checks = 0
for mode, law in rows:
    M, u, v = incidences(law)
    assert M % 2 == 0
    g, tail = folding(M, u)
    assert 0 <= 4*g <= M*H
    h = max(g, H*v)
    p = payments(law, g, tail, M, v)
    assert min(p) >= 0 and len(p) == width
    active = {i for i, w in enumerate(p) if w > 0}
    if mode == 'square':
        visible_on_square.update(active)
        ties += int(H*v == g)
    if mode == 'prescribed':
        assert H*v > g
    if H*v > g:
        above_graph.update(active)
    scores = {None: H*v}
    for q in signs:
        _, z = polygon(q)
        scores[q] = z[0]*u - M*sum(z[1:])
    assert max(scores.values()) == h and max(scores[q] for q in signs) == g
    winners = {q for q in vertices if scores[q] == h}
    if len(winners) == 1:
        winner_set.update(winners)
    for q, vectors in cols.items():
        for x, bits, vector in zip(words, mono, vectors):
            assert len(vector) == width and min(vector) >= 0
            loss = sum(law.get(t, 0)*bit for t, bit in zip(triples, bits))
            if mode == 'square' and x is not None and x[0] == x[1] != x[2] == x[3]:
                assert not loss
            total = sum(a*b for a, b in zip(p, vector))
            assert total == 2*N*N*(H*loss+h-scores[q])
            checks += 1
        if q in winners:
            assert all(p[i] == 0 for i, c in enumerate(vectors[0]) if c)
assert visible_on_square == set(range(width))
assert above_graph == set(range(1, width))
assert winner_set == set(vertices) and ties == 2**(depth+1)+1
changing_with_star = {i for i in range(width)
                      if any(cs[0][i] for cs in cols.values())
                      and any(c[i] != cs[0][i] for cs in cols.values() for c in cs)}
assert changing_with_star == {0, 1}  # only A, B, both convex by construction
print(f'{len(rows)} rows, {len(winner_set)} exposed vertices, {ties} graph ties, '
      f'{checks} column checks, {width} visible products')
