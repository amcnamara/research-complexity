"""Exact finite checks on edge thresholds. Run without optimization."""
from itertools import combinations, permutations, product
from math import isqrt


def mask(points):
    value = 0
    for p in points:
        value |= 1 << p
    return value


def miniature():
    """All five-vertex graphs. Use a small terminal cutoff to exercise the induction."""
    m = 5
    pairs = [mask(e) for e in combinations(range(m), 2)]
    vertices = range(m)
    words = range(1 << m)

    def counts(g):
        return [sum(x & e == e for e in g) for x in words]

    def degrees(g):
        return [sum(e >> v & 1 for e in g) for v in vertices]

    total = kept = tests = first = later = 0
    for selection in range(1 << len(pairs)):
        g = [e for i, e in enumerate(pairs) if selection >> i & 1]
        induced = counts(g)
        deg = degrees(g)
        # Assign each edge to its lower-degree endpoint.
        tails = [min((v for v in vertices if e >> v & 1), key=lambda v: (deg[v], v))
                 for e in g]
        assert all(tails.count(v)**2 <= 2*len(g) for v in vertices)
        assert all(induced[w] <= sum(w >> v & 1 for v in tails) for w in words)
        stages = []
        rem = g
        while len(rem) > 2:
            d = degrees(rem)
            p = d.index(max(d))
            if 3*d[p] <= len(rem):
                break
            bit = 1 << p
            neighbors = sum(e ^ bit for e in rem if e & bit)
            rem = [e for e in rem if not e & bit]
            stages.append((bit, neighbors, counts(rem)))
        active = 0
        for e in rem:
            active |= e
        terminal = counts(rem)
        for w, r in product(words, repeat=2):
            if not induced[w]:
                continue
            cost = induced[w]
            for _, neighbors, rest in stages:
                if cost > (neighbors & r).bit_count():
                    break
                cost = rest[w]
            else:
                for x in vertices:
                    hole = 1 << x
                    if not hole & w or hole & r:
                        continue
                    if active & hole and terminal[w] > terminal[r]:
                        continue
                    n = (w ^ hole) | r
                    total += 1
                    # The earlier-hit test is automatic off the list.
                    old = 0
                    for i, (bit, _, _) in enumerate(stages):
                        if bit == hole:
                            break
                        old |= bit
                    else:
                        i = -1
                    if i < 0 or old & r:
                        assert induced[w] <= induced[n]
                        tests += induced[w]
                        kept += 1
                    elif i == 0:
                        # Each positive threshold <= this count passes by (13).
                        bound = min(induced[w], stages[0][2][r])
                        assert bound <= induced[n]
                        tests += bound
                        first += induced[w] > induced[n]
                    else:
                        later += induced[w] > induced[n]
    assert (total, kept, tests, first, later) == (284571, 173031, 278802, 47262, 4225)
    print("Five vertices: eligible, count comparisons, quota comparisons, failures without tests:",
          total, kept, tests, first, later)


def cube():
    """K3 seed at m=13, k=4, c=2. An exact check on every input."""
    m = 13
    words = range(1 << m)
    terms = {mask((a*i+b) % m for i in range(1, 5))
             for a in range(1, m) for b in range(m)}
    h = [any(t & v == t for t in terms) for v in words]
    losses = [v for v in words if not h[v] and
              all(v >> i & 1 or h[v | 1 << i] for i in range(m))]
    assert len(terms) == 78 and len(losses) == 247
    # For two disjoint triangles, threshold three is equivalent to filling
    # one triangle. Check all possible relative orders on the six vertices.
    def clique(a, b, x):
        counts = [(x & v).bit_count() for v in (a, b)]
        return sum(t*(t-1)//2 for t in counts) >= 3
    for order in permutations(range(6)):
        a, b = (7, 56) if order[-1] < 3 else (56, 7)
        w = a
        n = (w ^ (1 << order[-1])) | (b & -b)
        assert clique(a, b, w) and not clique(a, b, n)
        for d in range(7):
            pref = mask(order[:d])
            assert (w & pref).bit_count() <= (n & pref).bit_count()
    templates = [((0, 1, 3), (5, 7, 9)), ((0, 2, 6), (1, 4, 10)),
                 ((0, 4, 8), (1, 5, 11))]
    pins = [3, 3 << 6, 3 << 10]

    def leaf(j, stars=False):
        slots = {}
        for i in range(m):
            if pins[j] >> i & 1:
                continue
            slots[i] = tuple(mask((i+v) % m for v in tri) for tri in templates[j])
        data = []
        for w in words:
            y = pins[j]
            for i, (a, b) in slots.items():
                on = ((w >> i & 1) and w.bit_count() >= 2) if stars else clique(a, b, w)
                y |= int(on) << i
            data.append(y)
        f = [h[y] for y in data]
        assert all(y.bit_count() >= 2 for y in data)
        pivotal = [(w, w | 1 << i) for i in range(m) for w in words
                   if not f[w] and f[w | 1 << i]]
        solo = {data[w] ^ data[n] for w, n in pivotal}
        essential = len({w ^ n for w, n in pivotal})
        single = sum((1 << i) in solo for i in slots)
        assert essential == (11 if stars else 13) and single == 11
        print("Leaf, stars, essential arguments, singly pivotal slots:", j, stars, essential, single)
        return data, f

    def tree(leaves):
        data, ans = zip(*leaves)
        root = [sum(a) >= 2 for a in zip(*ans)]
        errors = (sum(not h[v] and root[v] for v in words), sum(h[v] and not root[v] for v in words))
        raw = ordered = 0
        for w, n in product(terms, losses):
            raw += all(not d[w] & ~d[n] for d in data)
            if all(f[w] <= f[n] for f in ans):
                ordered += 1
                assert root[w] <= root[n]
        print("Tree: ordered answers, ordered vectors, root (FP,FN):", ordered, raw, errors)
        return ordered, raw, errors

    cliques = [leaf(j) for j in range(3)]
    all_pairs = tree(cliques)
    stars = tree([leaf(0, True), leaf(1, True), cliques[2]])
    assert all_pairs == (19040, 7544, (1, 3460))
    assert stars == (12102, 0, (722, 0))


def private():
    """Induced edge tests on five private rows of a quadratic image seed."""
    m = 65537
    assert all(m % i for i in range(2, isqrt(m)+1))
    rows = [(11431, 13959, 19015), (22648, 28256, 39472),
            (24544, 30176, 41440), (21905, 27305, 38105), (3011, 6157, 12449)]
    W = list(map(frozenset, rows))
    Z = {54698, 55081, 717}
    A = {1796, 4900, 7907}
    R = Z | A | {1571, 1487, 5057, 716, 33003, 9921}
    U = set().union(*W)
    X = U | R
    assert len(X) == 27 and len(U) == 15
    terms = set()
    for a, b, c in product(X, repeat=3):
        seq = [a, b, c]
        for _ in range(3):
            seq.append((2*seq[-1] - seq[-2] + a-2*b+c) % m)
        term = frozenset(seq)
        if len(term) >= 3 and term <= X:
            terms.add(term)
    assert terms == set(W)

    def seed(w):
        assert w <= X
        return any(t <= w for t in terms)

    def data(v, j):
        # Fixed ones Z. In each row, one pair of triangles at level three
        # and two full stars at level one. All other outputs are zero.
        y = Z.copy()
        for i, row in enumerate(rows):
            for r, p in enumerate(row):
                if r == j:
                    on = sum(a in v and b in v for tri in (W[i], A)
                             for a, b in combinations(tri, 2)) >= 3
                else:
                    on = p in v and len(v) >= 2
                if on:
                    y.add(p)
        return y

    for i, j in product(range(5), range(2)):
        loss = R | (W[i] - {rows[i][j]})
        assert not seed(loss)
        assert seed(data(W[i], j)) and seed(data(loss, j))
        assert not seed(data(loss, 1-j))
    bits = sorted(U)
    errors = [0, 0]
    for code in range(1 << len(bits)):
        v = {p for i, p in enumerate(bits) if code >> i & 1}
        for j in range(2):
            assert seed(data(v, j)) == seed(v)
            errors[j] += seed(data(R | v, j)) != seed(R | v)
    designated = other = 0
    for labels in product(range(2), repeat=5):
        loss = X - {rows[i][j] for i, j in enumerate(labels)}
        assert not seed(loss)
        for i, j in enumerate(labels):
            designated += data(W[i], j) <= data(loss, j)
            other += data(W[i], 1-j) <= data(loss, 1-j)
        if len(set(labels)) == 2:
            assert all(seed(data(loss, j)) for j in range(2))
    assert errors == [9031, 9031] and (designated, other) == (160, 0)
    print("Private rows: errors with pins, designated and opposite comparisons:",
          errors, designated, other)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimization")
    miniature()
    cube()
    private()
