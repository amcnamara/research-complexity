"""Finite structural controls for the vertex-cut argument."""
from itertools import combinations, product
from math import isqrt


def edge(G, i, j):
    assert i != j
    G[i].add(j)
    G[j].add(i)


def cycle(m, width=1):
    G = [set() for _ in range(m)]
    for i in range(m):
        for j in range(1, width+1):
            edge(G, i, (i+j) % m)
    return G


def distances(G, starts, omit):
    d = {x: 0 for x in starts if x not in omit}
    todo = list(d)
    for x in todo:
        for y in G[x] - omit:
            if y not in d:
                d[y] = d[x]+1
                todo.append(y)
    return d


def cuts(G, h):
    for t in range(h+1):
        for X in combinations(range(len(G)), t):
            yield set(X)


def survives(G, h):
    if len(G) < h+2 or min(map(len, G)) <= h:
        return False
    for X in cuts(G, h):
        root = min(set(range(h+1)) - X)
        if len(distances(G, [root], X)) != len(G)-len(X):
            return False
    return True


def refine(G, labels):
    # One full round of existential pair tests, including distinct nonedges.
    V = set(range(len(G)))
    out, ids = [], {}
    for x, nb in enumerate(G):
        p = (labels[x], frozenset(labels[y] for y in nb),
             frozenset(labels[y] for y in V - nb - {x}))
        out.append(ids.setdefault(p, len(ids)))
    return out


def profiles(G, starts, X, rounds):
    d = distances(G, starts, X)
    assert len(d) == len(G)-len(X)
    # Original labels are recomputed on the entire graph, even at deleted roots.
    cols = [[int(x == z) for x in range(len(G))] for z in starts]
    codes = {x: 0 for x in d if d[x] > 0}
    for j in range(rounds):
        cols = [refine(G, col) for col in cols]
        words = list(zip(*cols))
        by_code, new = {}, {}
        for x in codes:
            if d[x] <= j+1:
                continue
            far = set(codes) - {x}
            key = (codes[x], frozenset(G[x] & X),
                   frozenset(codes[y] for y in far & G[x]),
                   frozenset(codes[y] for y in far - G[x]))
            assert by_code.setdefault(key, words[x]) == words[x]
            new[x] = key
        codes = new
    return len({words[x] for x in codes})


def hubs():
    for h in (1, 2):
        m = 64
        G = cycle(m, h)
        X = set(range(m, m+h))
        for hub in sorted(X):
            G.append(set())
            for x in range(0, m, 2):
                edge(G, x, hub)
        selected = [1, 3][:h]
        assert survives(G, h)
        assert all(max(distances(G, [x], set()).values()) > 2 for x in selected)
        assert all(max(distances(G, [x], set()).values()) == 2 for x in X)
        distinct = profiles(G, selected + sorted(X), X, 2)
        assert distinct >= 2
        print("deleted hubs", h, "far types after two rounds", distinct)


def four_marks():
    # Positive roots 0..4 are universal. Negative roots are 5..9.
    a, b, c, d, z = range(5, 10)
    pattern = [(a, b), (c, d), (a,), (b,), (c,), (d,), ()]
    p, q, x, y = 10, 11, 17, 18
    G = [set() for _ in range(19)]
    for i, j in combinations(range(19), 2):
        if i < 5:
            edge(G, i, j)
    for v, group in enumerate(pattern, 10):
        for i in (*group, z, x, y):
            edge(G, i, v)
    assert survives(G, 2)

    def col(i, v):
        return (i == v, v in G[i], bool(G[v] - G[i] - {i}), len(G[v]) < 18)

    assert all((len(G[i]) == 18) == (i < 5) for i in range(10))
    assert all(col(i, x) == col(i, y) for i in range(10))
    assert not col(z, x)[1] and not col(z, x)[2]
    assert {p, q} <= G[x]
    for v, needed in [(p, {0, 1}), (q, {2, 3})]:
        names = []
        for i, j in product(range(10), repeat=2):
            hits = [t for t in range(19)
                    if col(i, v) == col(i, t) and col(j, v) == col(j, t)]
            if hits == [v]:
                names.append({i % 5, j % 5})
        assert names and all(s == needed for s in names)
        print("ordered names", v, len(names), "positions", sorted(needed))


def separation():
    for k in range(1, 25):
        G = cycle(8*k)
        for i in range(k):
            u = 8*i+2
            edge(G, u-2, u)
            G.append(set())
            edge(G, u, len(G)-1)
            edge(G, u+1, len(G)-1)

        def answer(r):
            N = G[r]
            D = set().union(*(G[a] for a in N)) - N - {r}
            L = {y for y in N if any(G[a] & D for a in G[y] & D)}
            return len(L) == len(N-L) == 1

        assert survives(G, 1) and not survives(G, 2)
        assert all(answer(8*k+i) and not answer(8*i+2) for i in range(k))
    print("separating counts", 24)


def small():
    for h in (1, 2):
        count = tests = 0
        for n in range(h+2, 6):
            pairs = list(combinations(range(n), 2))
            for mask in range(1 << len(pairs)):
                G = [set() for _ in range(n)]
                for i, pair in enumerate(pairs):
                    if mask & (1 << i):
                        edge(G, *pair)
                if survives(G, h):
                    count += 1
                    for X in cuts(G, h):
                        profiles(G, list(range(2*h)), X, 2)
                        tests += 1
        print("budget", h, "graphs", count, "cuts", tests)


def copies():
    # Abstract named graph of two triangles. Every bridge is adjacent to all
    # six names. Retaining the link in a named cut cannot save a deleted copy.
    for h in (1, 2):
        for m in range(1, h+2):
            G = [set() for _ in range(6+m)]
            for i, j in combinations(range(6), 2):
                if i//3 == j//3:
                    edge(G, i, j)
            for v in range(6, len(G)):
                for i in range(6):
                    edge(G, i, v)
            assert survives(G, h) == (m > h)
        # Each active copy can use any partner in another group. The only
        # named incidences are supplied on dedicated copies.
        G = [set() for _ in range(3)]
        groups = []
        for g in range(3):
            rows = [None]*(h+1)
            if g == 0:
                rows += [a for a in range(3) for _ in range(h+1)]
            for a in rows:
                x = len(G)
                G.append(set())
                if a is not None:
                    edge(G, a, x)
                for i, old in enumerate(groups):
                    if g != old:
                        edge(G, 3+i, x)
                groups.append(g)
        assert survives(G, h)
        print("bridge threshold", h+1, "active assembly", len(G), "vertices")


def sizes():
    count = 0
    for h, q, k in product((0, 1, 2, 3, 7, 12), range(1, 17), range(1, 121)):
        u, g = 2*k*q, 1 << (q+1)
        D = (2*k*g)**2
        H = (1+u)*D + (h+1)*(D*D + (9*u+D)*g**(2*k))
        assert H <= 13*(h+1) << ((4*q+8)*k)
        if k >= 4*q+14+h.bit_length():
            assert H < (1 << ((k-1)**2))
        for n in (1 << ((k-1)**2), (1 << (k*k))-1):
            assert isqrt(n.bit_length()-1)+1 == k
        count += 1
    print("block and size tests", count)


if __name__ == "__main__":
    hubs()
    four_marks()
    separation()
    small()
    copies()
    sizes()
