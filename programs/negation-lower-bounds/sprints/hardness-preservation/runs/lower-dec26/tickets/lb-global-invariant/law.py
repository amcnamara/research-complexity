"""Finite controls for law.md, using only Python's standard library."""
from itertools import combinations, product
from math import comb
from random import Random


def turan(n, s):
    a, b = divmod(n, s)
    return comb(n, 2) - b*comb(a+1, 2) - (s-b)*comb(a, 2)


def complete_multipartite(g):
    # Nonadjacency including equality is an equivalence relation.
    parts = set()
    for i, nb in enumerate(g):
        group = tuple(j for j in range(len(g)) if j not in nb)
        if any(g[j] != nb for j in group):
            return None
        parts.add(group)
    return len(parts)


def edge(g, a, b):
    g[a].add(b)
    g[b].add(a)


def all_graphs(n):
    pairs = list(combinations(range(n), 2))
    for m in range(1 << len(pairs)):
        g = [set() for _ in range(n)]
        for i, (a, b) in enumerate(pairs):
            if m & (1 << i):
                edge(g, a, b)
        yield g


def check_extreme():
    rows = 0
    for n in range(3, 7):
        for g in all_graphs(n):
            count = sum(map(len, g))//2
            for p in range(3, n+1):
                limit = turan(n, p-1)
                if count < limit:
                    continue
                yes = any(all(j in g[i] for i, j in combinations(s, 2))
                          for s in combinations(range(n), p))
                classes = complete_multipartite(g)
                assert (count > limit or classes is None or classes >= p) == yes
                rows += 1
    print("Extremal residual graphs and thresholds", rows)


def check_guards():
    rows = 0
    for k in range(2, 18):
        for d, h, f in product(range(2), repeat=3):
            if f and not h:
                continue
            for r in range(k):
                t = k-1 if d else (r if h else 0)
                for i in range(1, 2*k):
                    cut = (d and (f or i != 2*k-1)) or (h and 2*r+f >= i)
                    assert cut == (2*t+f >= i)
                    rows += 1
    print("Wrapper cut cases", rows)


def flag(u, p, mode, a, data, rand):
    m = 1 << u
    if mode == 0:
        return rand < a
    if mode == 1 and rand < m:
        return rand < a
    if mode == 2 and rand >= m:
        return rand-m < a
    subset = [i for i in range(u) if (rand % m) & (1 << i)]
    pairs = list(combinations(range(u), 2))
    chosen = [data[pairs.index(pair)] for pair in combinations(subset, 2)]
    if mode == 1:
        return len(subset) == p and all(chosen)
    return len(subset) != p or any(chosen)


def check_grid():
    rows = 0
    for u, p in ((4, 3), (5, 3)):
        m = 1 << u
        for data in product((0, 1), repeat=comb(u, 2)):
            yes = sum(flag(u, p, 1, 0, data, b) for b in range(m, 2*m))
            ind = sum(flag(u, p, 1, 0, [1-x for x in data], b) for b in range(m, 2*m))
            spare = sum(flag(u, p, 2, 0, data, b) for b in range(m))
            assert ind+spare == m
            for j in range(1, 2*m+1):
                mode = 1 if j <= m else 2
                a = j-1 if j <= m else j-m
                table = [flag(u, p, mode, a, data, b) for b in range(2*m)]
                count = sum(table)
                assert count == a + (yes if mode == 1 else spare)
                assert sum(bit != (b < count) for b, bit in enumerate(table)) <= 2*comb(u, p)
                above = count >= j
                assert above == (yes > 0 if mode == 1 else ind == 0)
                rows += 1
    print("Data graphs and grid thresholds", rows)


def program(u, a, mode, data):
    digits = [(a >> i) & 1 for i in range(u+2)]
    return ([0]*(2*u+2) + [t for bit in digits for t in (bit, 1-bit)] +
            [int(mode == i) for i in range(3)] + list(data))


def frame(v, u, word, order):
    # Build the residual tree with fresh isolated positions for disabled leaves.
    b = len(word)
    core = (v+1)//2 - 6
    assert b == comb(u, 2)+4*u+9 and v-core >= 2*b+6
    g = [set() for _ in range(v)]
    for i in range(v-core, v):
        for j in range(v):
            if i != j:
                edge(g, order[i], order[j])
    for i in range(b+1):
        edge(g, order[i], order[i+1])
    for i in range(3):
        edge(g, order[0], order[b+2+i])
    edge(g, order[b+1], order[b+5])
    for i, on in enumerate(word):
        if on:
            edge(g, order[1+i], order[b+6+i])
    return g

def read(g, p, u):
    v = len(g)
    k = (v+1)//2
    univ = {i for i in range(v) if len(g[i]) >= v-1}
    assert len(univ) == k-6 and sum(len(nb) >= k-1 for nb in g) < k
    m = v-(k-p)
    e = comb(v, 2)-comb(m, 2)+turan(m, p-1)
    assert sum(map(len, g)) < 2*e
    active = {i for i in range(v) if len(univ-{i}) >= k-6}
    res = [nb & active if i in active else set() for i, nb in enumerate(g)]
    roots = [i for i in active if len(res[i]) >= 4]
    assert len(roots) == 1
    x, y = -1, roots[0]
    tags, values = [], []
    for _ in range(comb(u, 2)+4*u+9):
        succ = [i for i in res[y] if i != x and len(res[i]) >= 2]
        assert len(succ) == 1
        x, y = y, succ[0]
        tags.append(y)
        values.append(int(len(res[y]) >= 3))
    rand = sum((tags[2*i] < tags[2*i+1]) << i for i in range(u+1))
    digits = values[2*u+2:4*u+6]
    assert all(digits[i]+digits[i+1] == 1 for i in range(0, len(digits), 2))
    a = sum(digits[2*i] << i for i in range(u+2))
    mode = values[4*u+6:4*u+9].index(1)
    return rand, flag(u, p, mode, a, values[4*u+9:], rand)


def check_frames():
    v, u, p = 152, 4, 3
    m = 1 << u
    rng = Random(543)
    rows = 0
    for mode in range(3):
        for a in range((2*m if mode == 0 else m)+1):
            data = [rng.randrange(2) for _ in range(comb(u, 2))]
            word = program(u, a, mode, data)
            order = list(range(v))
            rng.shuffle(order)
            for b in range(2*m):
                for j in range(u+1):
                    i = 2*j+1
                    if (order[i] < order[i+1]) != bool((b >> j) & 1):
                        order[i], order[i+1] = order[i+1], order[i]
                assert read(frame(v, u, word, order), p, u) == (b, flag(u, p, mode, a, data, b))
                rows += 1
    print("Relabelled frames and ordered-bit choices", rows)


def check_collisions():
    # On a tiny complete label space enumerate actual permutations of the
    # reserved tags. For each j, find a common relabelling avoiding rank j
    # in every sampled column.
    from itertools import permutations
    rng = Random(719)
    size = 8
    q = 1 << (size//2)
    cols = [rng.sample(range(size), size) for _ in range(q-1)]
    missing = set(range(q))
    for order in permutations(range(size)):
        observed = {sum((col[order[2*i]] < col[order[2*i+1]]) << i
                        for i in range(size//2)) for col in cols}
        missing.intersection_update(observed)
        if not missing:
            break
    assert not missing
    print("Adjacent rows linked at list length", len(cols), "of", q)


if __name__ == "__main__":
    check_extreme()
    check_guards()
    check_grid()
    check_frames()
    check_collisions()
