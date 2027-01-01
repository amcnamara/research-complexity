"""Exact arithmetic stress test for proof.md on a physical 3D zonotope."""
from collections import Counter, defaultdict, deque
from itertools import combinations, product


N = 1 << 60  # common denominator of the mask laws
SCALE = 1 << 72
EXTRA = ((1, 0, 0), (1, 1, 1))
ZERO = (0, 0, 0)


def dot(u, v):
    assert len(u) == len(v)
    return sum(x * y for x, y in zip(u, v))


def cross(u, v):
    a, b, c = u
    x, y, z = v
    return b*z - c*y, c*x - a*z, a*y - b*x


def physical_graph(gens):
    """Enumerate facets, then edges in facets, then the two endpoints.

    An exposed face is a translate of the zonotope of the perpendicular
    generators. Thus every facet normal is parallel to a cross product,
    and every edge inside that facet has some generator direction.
    """
    vertices, graph = {}, defaultdict(set)
    normals = {cross(u, v) for u in gens for v in gens} - {ZERO}
    for normal in normals:
        for edge in gens:
            if dot(normal, edge):
                continue
            for side in (cross(normal, edge), cross(edge, normal)):
                ends = []
                for sign in (-1, 1):
                    bits = tuple(int((dot(normal, g), dot(side, g),
                                      sign * dot(edge, g)) > ZERO) for g in gens)
                    q = tuple(dot(bits, axis) for axis in zip(*gens))
                    assert vertices.setdefault(q, bits) == bits
                    ends.append(q)
                u, v = ends
                assert u != v
                graph[u].add(v)
                graph[v].add(u)
    assert set(vertices) == set(graph)
    return vertices, graph


def distances(graph, winners):
    d = dict.fromkeys(winners, 0)
    queue = deque(winners)
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in d:
                d[v] = 1 + d[u]
                queue.append(v)
    assert len(d) == len(graph)
    return d


# n=36, r=3, k=9. The four masks realize every pair of binary answers
# to inclusion of pairs 12, 13. Visible readings are 2w_12-1, 2w_13-1.
MASKS = (frozenset((1, 4, 5)), frozenset((1, 3, 5)),
         frozenset((1, 2, 4)), frozenset((1, 2, 3)))


def laws():
    # Hold margins fixed while varying the intersection probability.
    levels = (0, N//2 - 1, N//2, N//2 + 1, N)
    for a, b in product(levels, repeat=2):
        lo, hi = max(0, a + b - N), min(a, b)
        for ab in sorted({lo, hi, (lo + hi)//2}):
            p = N - a - b + ab, b - ab, a - ab, ab
            assert sum(p) == N and min(p) >= 0
            f = tuple(2*sum(z for z, m in zip(p, MASKS) if {1, i} <= m) - N
                      for i in (2, 3))
            assert f == (2*a - N, 2*b - N)
            yield p, f + (0,)


def word_types():
    profiles = Counter()
    for s, t, *bits in product(range(2), repeat=11):
        hits = (sum(bits[i-1] for i in mask) for mask in MASKS)
        loss = tuple(t*(1-s)+(s-t)*u+u*(u-1)//2 for u in hits)
        assert min(loss) >= 0
        profiles[loss] += 1
    assert sum(profiles.values()) == 2048
    return profiles


def costs(u):
    return tuple(max(0, s*a) for a in u for s in (1, -1))


def slots(bits):
    return tuple(t for b in bits for t in (1-b, b))


def copies(bits, m):
    return [bits[2*j:2*j+2] for j in range(m)]


def selector(parts, radius):
    # All possible sign patterns of prices on the square, including ties.
    # Select before running any word or graph-distance test.
    allowed = set(range(len(parts)))
    for u in product((-1, 0, 1), repeat=2):
        losing = {j for j, v in enumerate(parts) if dot(costs(u), slots(v))}
        if len(losing) <= radius:
            allowed.difference_update(losing)
    return min(allowed)


def inspect(radius, extra):
    m = 3*radius + 1  # effective dimension two
    gens = tuple(g for j in range(m) for g in ((1, 0, j), (0, 1, 2*j))) + extra
    vertices, graph = physical_graph(gens)
    edges = [(u, v) for u in graph for v in graph[u] if u < v]
    assert max(map(len, graph.values())) > 3
    assert len({q[:2] for q in graph}) < len(graph)
    if not extra:
        assert len(vertices) == 2*(m+1)**2 - 4 and len(edges) == 4*m*(m+1)
    moved = Counter()
    for u, v in edges:
        x, y = vertices[u], vertices[v]
        changes = sum(i != j for i, j in zip(copies(x, m), copies(y, m)))
        assert changes <= 1
        moved[changes, x[2*m:] != y[2*m:]] += 1
    if extra:
        assert moved[1, True] and moved[0, True]
    else:
        assert moved[1, False] == len(edges)

    profiles = word_types()
    choices = {}
    for q, bits in vertices.items():
        parts = copies(bits, m)
        s = selector(parts, radius)
        gs = slots(parts[s])
        total = tuple(map(sum, zip(*map(slots, parts))))
        # The extra summand is scaled along with the copies for this test.
        tail = tuple(SCALE*t for t in slots(bits[2*m:]))
        choices[q] = parts, gs, total, tail
    count = Counter()
    for law, price in laws():
        h = max(dot(price, q) for q in graph)
        winners = {q for q in graph if dot(price, q) == h}
        dist = distances(graph, winners)
        f = costs(price[:2])
        k = costs(dot(price, g) for g in extra)
        row = law + f + k
        assert min(row) >= 0
        for q in graph:
            parts, gs, total, tail = choices[q]
            gap = h - dot(price, q)
            selected_gap = dot(f, gs)
            losses = [dot(f, slots(v)) for v in parts]
            assert SCALE*gap == SCALE*sum(losses) + dot(k, tail)
            assert sum(t > 0 for t in losses) <= dist[q]
            if dist[q] <= radius:
                assert selected_gap == 0
            for word, multiplicity in profiles.items():
                # H=M+sigma*T, agreeing at contacts. Use both signs of error.
                sigma = -1 if min(word) >= 2 else int(any(word))
                M = dot(law, word)
                H = M + sigma*selected_gap
                assert H >= 0
                S = M + SCALE*gap
                middle = tuple(SCALE*t - (1-sigma)*g for t, g in zip(total, gs))
                column = word + middle + tail
                assert min(column) >= 0
                Y = dot(row, column)
                assert Y == H - selected_gap + SCALE*gap
                assert 0 <= Y <= S and SCALE*(S-Y) <= 2*S
                count['entries'] += multiplicity
                if dist[q] <= radius:
                    assert Y == S
                    if gap:
                        count['required losers'] += multiplicity
                        if len(winners) > 1:
                            count['tied losers'] += multiplicity
                elif S > Y and not any(word):
                    count['missed zero-loss words'] += multiplicity
    for key in ('required losers', 'tied losers', 'missed zero-loss words'):
        assert count[key] > 0
    print(f'R={radius} extra={len(extra)} vertices={len(graph)} edges={len(edges)}',
          f'joint_edges={moved[1,True]} width={8+2*len(extra)}', dict(count))


def collapse():
    # All equal slopes give one parallelogram. An actual edge at the
    # bottom joins these two corners. The x reading favors the right one.
    m = 4
    x, y = (1, 0, 1), (0, 1, 2)
    normal, price = (0, -1, 0), (1, 0, 0)
    assert dot(normal, x) == 0 and dot(normal, y) < 0
    assert dot(price, x) > 0 and dot(price, y) == 0
    losses = [dot(costs(price[:2]), slots(v)) for v in [(0, 0)]*m]
    assert losses == [1]*m
    S = SCALE*sum(losses)
    for selected in range(m):
        Y = sum((SCALE - (j == selected))*a for j, a in enumerate(losses))
        assert Y < S


def maximizers(breaks, m):
    # The doubled affine score at copy j is b[i] + 2*i*j.
    b = [0]
    for beta in breaks:
        b.append(b[-1] - beta)
    faces = []
    for j in range(1, m + 1):
        scores = [z + 2*i*j for i, z in enumerate(b)]
        h = max(scores)
        faces.append({i for i, a in enumerate(scores) if a == h})
    return faces


def sharpness(radius):
    labels = range(1, 10)
    pairs = list(combinations(labels, 2))
    d = len(pairs)
    m = d*radius
    breaks = [2*i*radius + 1 for i in range(1, d)]
    start = maximizers(breaks, m)
    assert start == [{i} for i in range(d) for _ in range(radius)]
    excluded = set()
    for i, pair in enumerate(pairs):
        # The group with one hit gets mass 3/5. Denominator 350.
        w, total = Counter(), 0
        for mask in combinations(labels, 3):
            weight = (4, 5, 0)[len(set(pair).intersection(mask))]
            total += weight
            for e in combinations(mask, 2):
                w[e] += weight
        assert total == 350
        assert all(w[e] == 30*(e != pair) for e in pairs)
        excluded.update(j for j, f in enumerate(start) if i in f)
        index, step = (i, -1) if i < d-1 else (i-1, 1)
        at, prev = breaks.copy(), start
        for _ in range(radius):
            at[index] += step
            edge = maximizers(at, m)
            at[index] += step
            vertex = maximizers(at, m)
            assert all(len(s) == 1 for s in vertex)
            assert edge == [a | b for a, b in zip(prev, vertex)]
            assert sum(len(s) - 1 for s in edge) == 1
            prev = vertex
        assert all(i not in s for s in prev)
    assert excluded == set(range(m))
    print(f'No common choice at m={m}: {d} legal laws, {d} paths of length {radius}')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions are required.')
    print('laws', len(list(laws())), 'distinct word profiles', len(word_types()))
    collapse()
    for r in (1, 2):
        sharpness(r)
    for r, k in product((1, 2), ((), EXTRA)):
        inspect(r, k)
