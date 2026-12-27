"""Finite controls for the connected-table construction. Standard Python only."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import isqrt


def vertices(mask):
    while mask:
        first = mask & -mask
        yield first.bit_length() - 1
        mask ^= first


def add(G, a, b):
    assert a != b
    G[a] |= 1 << b
    G[b] |= 1 << a


def distances(G, root):
    d = [-1]*len(G)
    d[root] = 0
    todo = [root]
    for v in todo:
        for y in vertices(G[v]):
            if d[y] == -1:
                d[y] = d[v]+1
                todo.append(y)
    return d


def eccentricity(G, root):
    # Scan whole layers with bit masks.
    seen, frontier, radius = 0, 1 << root, -1
    while frontier:
        radius += 1
        seen |= frontier
        reach = 0
        for i in vertices(frontier):
            reach |= G[i]
        frontier = reach & ~seen
    return radius if seen == (1 << len(G))-1 else -1


def connected(G):
    return eccentricity(G, 0) >= 0


def refinement(G, root, rounds):
    # Full types for all existential tests of old colors and pair relations.
    full = (1 << len(G))-1
    d = distances(G, root)
    old = [(x == root) for x in range(len(G))]
    result = []
    for r in range(rounds+1):
        assert len({a for a, t in zip(old, d) if t > 2*r}) <= 1
        result.append(old)
        if r == rounds:
            break
        classes = defaultdict(int)
        for x, a in enumerate(old):
            classes[a] |= 1 << x
        ids = {}
        new = []
        for x, e in enumerate(G):
            others = full ^ (e | (1 << x))
            sig = old[x], tuple((bool(m & e), bool(m & others))
                                for m in classes.values())
            new.append(ids.setdefault(sig, len(ids)))
        old = new
    return result


def exhaustive():
    count = starts = 0
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            G = [0]*n
            for j in vertices(mask):
                add(G, *pairs[j])
            if connected(G):
                count += 1
                for x in range(n):
                    starts += 1
                    refinement(G, x, 2)
    G = [0]*128
    for i in range(127):
        add(G, i, i+1)
    for x in range(len(G)):
        refinement(G, x, 12)
    path4 = [2, 5, 10, 4]
    weak = refinement(path4, 0, 1)[1]
    assert weak[2] != weak[3]
    print("connected graphs through six", count, "singletons", starts,
          "plus 128 path starts through depth 12")


# For each singleton use F, neighbor of F, neighbor outside F,
# neighbor in N(F), distinct nonneighbor in N(F), and three sentence bits.
def letters(G, z):
    N = G[z]
    full = (1 << len(G))-1
    D = [bool(e & N) for e in G]
    T = [bool(N & ~(e | (1 << x))) for x, e in enumerate(G)]
    H = any(G[x] == (1 << z) for x in vertices(N))
    B, C = any(D), any(T)
    return [(x == z, bool(N & (1 << x)), bool(e & (full ^ (1 << z))),
             D[x], T[x], H, B, C) for x, e in enumerate(G)]


def table(G, roots):
    cols = [letters(G, z) for z in roots]
    assert [all(col[0][-3:]) for col in cols] == [True, False]*(len(roots)//2)
    words = list(zip(*cols))
    cells = defaultdict(list)
    for x, w in enumerate(words):
        for i, j in product(range(len(roots)), repeat=2):
            cells[i, j, w[i], w[j]].append(x)
    counts = {h: min(2, len(xs)) for h, xs in cells.items()}
    names = {h: xs[0] for h, xs in cells.items() if len(xs) == 1}
    named = sorted(set(names.values()), key=words.__getitem__)
    C = tuple(words[x] for x in named)
    assert len(C) == len(set(C))
    assert set(roots) <= set(named)
    edges = tuple(tuple(bool(G[x] & (1 << y)) for y in named) for x in named)
    lookups = counts, {h: words[x] for h, x in names.items()}, C, edges
    rows = {(w, tuple(bool(G[x] & (1 << y)) for y in named))
            for x, w in enumerate(words) if x not in named}
    return lookups, rows, words


@lru_cache(None)
def hits(w, v, bit, same=False):
    mask = 0
    for i, a in enumerate(v):
        F, N, O, D, T = a[:5]
        bits = (bit and F, bit and not F, bit and N,
                not bit and not same and N, N and not O, D, T)
        for j, b in enumerate(bits):
            if b:
                mask |= 1 << (7*i+j)
    return mask


@lru_cache(None)
def requests(w):
    return sum(1 << (7*i+j) for i, a in enumerate(w)
               for j, b in enumerate(a[1:]) if b)


@lru_cache(None)
def legal(w, v, bit):
    return (not (hits(w, v, bit) & ~requests(w))
            and not (hits(v, w, bit) & ~requests(v)))


def rebuild(graphs, roots, pad, depth=None):
    # Take rows from actual realizations. Use no original ordinary edges.
    fixed, rows, orig = table(graphs[0], roots)
    for G in graphs:
        lookups, more, words = table(G, roots)
        assert connected(G) and lookups == fixed
        rows |= more
    _, _, C, edges = fixed
    S = sorted({w for w, _ in rows})
    A = {w for w in S if any(legal(w, v, True) for v in S)}
    u = 7*len(roots)
    first = dict(sorted(rows))
    needed = {}
    for (w, row) in sorted(rows):
        assert w in A or any(row)
        for i, bit in enumerate(row):
            assert legal(w, C[i], bit)
            if bit and w in A:
                needed["attach", i, w] = w, row
            if bit and w not in A:
                for j in range(i):
                    if row[j] and not edges[i][j]:
                        needed["bridge", j, i] = w, row
    for i, c in enumerate(C):
        missing = requests(c)
        for j, v in enumerate(C):
            missing &= ~hits(c, v, edges[i][j], i == j)
        for j in vertices(missing):
            needed["request", i, j] = next((w, row) for w, row in sorted(rows)
                                           if hits(c, w, row[i]) & (1 << j))

    # A row chooses all witnesses simultaneously, including nonedges.
    payments = {}
    negative = 0
    for w, row in rows:
        missing = requests(w) & ~hits(w, w, False, True)
        for c, bit in zip(C, row):
            missing &= ~hits(w, c, bit)
        pay = []
        for j in vertices(missing):
            v, b = next((v, b) for v in S for b in (False, True)
                        if legal(w, v, b) and hits(w, v, b) & (1 << j))
            negative += int(not b)
            pay.append((j, v, b))
        payments[w, row] = pay

    labels = list(C)
    copies = {}
    blocks = defaultdict(int)
    base = {}

    def copy(g, pool, w, row):
        x = len(labels)
        labels.append(w)
        copies[x] = g, pool, w, row
        blocks[g, w] |= 1 << x

    for g, pool, w in product(range(3), range(3), S):
        base[g, pool, w] = len(labels)
        for _ in range(u):
            copy(g, pool, w, first[w])
    for w, row in needed.values():
        copy(0, -1, w, row)
    for _ in range(pad):
        copy(0, -1, S[0], first[S[0]])

    out = [0]*len(labels)
    for i, row in enumerate(edges):
        for j, bit in enumerate(row):
            if bit:
                add(out, i, j)

    # Fill all free pairs by legal defaults. Enforce requests afterwards.
    prescribed = {}
    for x, (g, pool, w, row) in copies.items():
        for i, bit in enumerate(row):
            if bit:
                add(out, x, i)
        for (h, v), block in blocks.items():
            assert legal(w, v, False) or legal(w, v, True)
            if not legal(w, v, False) or (h != g and legal(w, v, True)):
                out[x] |= block & ~(1 << x)
        for slot, v, bit in payments[w, row]:
            y = base[g, (pool+1) % 3, v]+slot
            assert x != y and (x, y) not in prescribed and (y, x) not in prescribed
            prescribed[x, y] = bit
    for (x, y), bit in prescribed.items():
        if bit:
            add(out, x, y)
        else:
            out[x] &= ~(1 << y)
            out[y] &= ~(1 << x)
    assert connected(out)
    after, _, actual = table(out, [C.index(orig[x]) for x in roots])
    assert fixed == after and labels == actual
    if depth is not None:
        # Eccentricity at one vertex bounds the diameter by twice its value.
        ecc = eccentricity(out, 0)
        assert 2*ecc <= 24*(2*depth+1)+4
        print("lifted vertices", len(out), "diameter at most", 2*ecc)
    return (len(C), len(S), len(A), negative, len(out),
            dict(Counter(k[0] for k in needed)))

def examples():
    # The two named vertices can only meet on one ordinary row.
    bridge = [0]*7
    for y in (2, 3, 4):
        add(bridge, 0, y)
        add(bridge, 1, y)
    for y in (5, 6):
        add(bridge, 0, y)
    one = rebuild([bridge], [0, 1], 0)
    assert one[:3] == (2, 2, 0)
    assert one[-1].get("bridge") == 1
    print("bridge", one)

    # Common neighbors are active and require a distinct nonneighbor.
    active = bridge.copy()
    add(active, 0, 1)
    two = rebuild([active], [0, 1], 7)
    assert two[2] >= 1 and two[3] >= 1
    print("active", two)

    # With four singleton views, a new full word can leave every pair unchanged.
    roots = list(range(4))
    G = [0]*4
    for x, y in combinations(roots, 2):
        add(G, x, y)

    def attach(G, ns):
        for _ in range(2):
            G.append(0)
            for y in ns:
                add(G, y, len(G)-1)

    for z in (0, 2):
        attach(G, (z,))
    for ns in combinations(roots, 2):
        attach(G, ns)
    other = G.copy()
    for ns in combinations(roots, 3):
        attach(G, ns)
    attach(other, roots)
    before = table(G, roots)
    after = table(other, roots)
    assert before[0] == after[0]
    old_words = {w for w, _ in before[1]}
    new_words = {w for w, _ in after[1]}
    assert len(old_words - new_words) == 4 and len(new_words - old_words) == 1
    for z in (0, 2):
        # Keeping any one position must preserve the actual entries.
        for graph in (G, other):
            orig = table(graph, roots)
            short = table(graph, roots[z:z+2])
            for (i, j, a, b), value in short[0][0].items():
                assert orig[0][0][z+i, z+j, a, b] == value
            for w, _ in orig[1]:
                assert w[z:z+2] in {t for t, _ in short[1]}
    union = rebuild([G, other], roots, 11)
    assert union[1] == 13 and union[2] == 11
    print("union", union)


def incompatible():
    # At the a-view, N={p,q}. x and y see one neighbor and one
    # distinct nonneighbor in N. The b-view separates p from q.
    a, b, p, q, r, s, x, y = range(8)
    G = [0]*8
    for e in [(a, p), (a, q), (b, p), (b, r), (b, s),
              (x, p), (y, q), (x, r), (y, r)]:
        add(G, *e)
    assert connected(G)

    def view(G, z):
        base = letters(G, z)
        I = sum(1 << j for j, (F, N, _, D, T, *_) in enumerate(base)
                if not F and not N and D and T)
        V = [bool(e & I) for e in G]
        # Add the closed conjunct that some point satisfies V.
        return [t+(v, any(V)) for t, v in zip(base, V)]

    va, vb = view(G, a), view(G, b)
    assert not all(va[0][5:8]+va[0][-1:]) and all(vb[0][5:8]+vb[0][-1:])
    words = list(zip(va, vb))
    assert words[x] == words[y] and Counter(words)[words[x]] == 2
    assert all(Counter(words)[words[z]] == 1 for z in range(6))
    assert not va[x][0] and not va[x][1] and va[x][3] and va[x][4]
    assert not va[x][-2]  # V is false, hence no edge to another copy.
    cells = [j for j in range(8) if va[j][1]]
    assert cells == [p, q]
    rows = {G[z] for z in (x, y)}
    assert all(any((1 << i) & row for row in rows) for i in (p, q))
    assert not any((1 << p) & row and (1 << q) & row for row in rows)
    # Extend by one ordinary copy in all 64 ways to the named points.
    allowed = set()
    for row in range(1 << 6):
        ext = G + [0]
        for i in vertices(row):
            add(ext, 8, i)
        if list(zip(view(ext, a), view(ext, b))) == words + [words[x]]:
            allowed.add(row)
    assert rows <= allowed
    assert all((row & G[a]).bit_count() == 1 for row in allowed)
    both = G.copy()
    add(both, x, q)
    assert not view(both, a)[x][4]
    print("incompatible rows at one inactive word", len(rows), "allowed extensions", len(allowed))


def star_test():
    # θ*: N(F) is nonempty and every neighbor has no neighbor outside F.
    # Include two unmarked stars to saturate the outside cell.
    m = 6
    G = [0]*(4*(m+2))
    for z in range(0, len(G), 4):
        for a in range(1, 4):
            add(G, z, z+a)

    def evaluate(G, z):
        N = G[z]
        O = [bool(e & ~(1 << z)) for e in G]
        bad = any(O[x] for x in vertices(N))
        return [(x == z, bool(N & (1 << x)), O[x], bool(N), bad)
                for x in range(len(G))]

    def rule(G, chosen):
        roots = [4*i+j for i in chosen for j in (0, 1)]
        letters = [evaluate(G, z) for z in roots]
        assert all(bool(col[0][3] and not col[0][4]) == (i % 2 == 0)
                   for i, col in enumerate(letters))
        names = {}
        counts = {}
        for i, j in product(range(len(letters)), repeat=2):
            by = defaultdict(list)
            for x, ab in enumerate(zip(letters[i], letters[j])):
                by[ab].append(x)
            for (a, b), xs in by.items():
                counts[i, j, a, b] = min(2, len(xs))
                if len(xs) == 1:
                    names[i, j, a, b] = roots.index(xs[0])
        assert set(names.values()) == set(range(len(roots)))
        return (counts, names, [tuple(col[x] for x in roots) for col in letters],
                [[bool(G[x] & (1 << y)) for y in roots] for x in roots])

    checked = 0
    for k in range(1, m+1):
        expected = rule(G[:4*(k+2)], list(range(k)))
        for sel in combinations(range(m), k):
            assert rule(G, sel) == expected
            checked += 1
    changed = 0
    for a, b in product(range(4), range(4, 8)):
        v = G[:8].copy()
        add(v, a, b)
        assert connected(v)
        assert any(evaluate(v, z)[0][-1] for z in (0, 4))
        changed += 1
    print("star restrictions", checked, "single-edge joins rejected", changed)


def bounds():
    ntests = 0
    for q in range(1, 41):
        for k in range(1, 241):
            u, g = 2*k*q, 1 << (q+1)
            D = (2*k*g)**2
            H = (1+u)*D + D**2 + (9*u+D)*g**(2*k)
            assert H <= 13 << ((4*q+8)*k)
            assert H <= 1 << ((4*q+12)*k)
            if k >= 4*q+14:
                assert H < 1 << ((k-1)**2)
            for n in (1 << ((k-1)**2), (1 << (k*k))-1):
                assert 1+isqrt(n.bit_length()-1) == k
            ntests += 1
    print("size and block checks", ntests)


if __name__ == "__main__":
    examples()
    incompatible()
    star_test()
    bounds()
    exhaustive()
