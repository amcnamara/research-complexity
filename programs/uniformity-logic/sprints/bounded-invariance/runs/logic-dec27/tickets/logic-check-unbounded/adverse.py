"""Finite checks on explicit graphs and unary cut points. Standard library only."""

from itertools import combinations, product
from math import isqrt


def edge(graph, x, y):
    assert x != y
    graph.setdefault(x, set()).add(y)
    graph.setdefault(y, set()).add(x)


def letters(graph, views):
    """An equivalent coordinate per distinct open formula, see review.md."""
    word = {v: {} for v in graph}
    for tag, root in views.items():
        a = graph[root]
        b = {v for v, ns in graph.items() if ns & a}
        p = {v for v, ns in graph.items() if ns - a}
        for v, ns in graph.items():
            word[v][tag] = (v == root, v in a, bool(a - {v}), v in b,
                            bool(ns - b), v in p, bool(ns - p - {root}), len(a) >= 2)
    return word


def graph_at(m, row, other):
    graph = {}
    hub = ("hub",)
    views = {}
    for i in range(m):
        for sign in ("p", "n"):
            root = sign, i
            views[i, sign] = root
            edge(graph, hub, root)
        for a in (0, 1):
            edge(graph, ("p", i), ("leaf", i, a))
    for i, j in combinations(range(m), 2):
        token = ("t", i, j)
        for r in (i, j):
            edge(graph, ("p", r), token)
        for name, bits in (("x", row), ("y", other)):
            if (i, j) in bits:
                edge(graph, (name,), token)
    return graph, views, letters(graph, views)


def table(model, keep):
    """Canonical names by vertex keys, independently of the spelling of cells."""
    graph, views, word = model
    tags = [(i, s) for i in keep for s in ("p", "n")]
    index = dict(zip(keep, range(len(keep))))
    assert all(word[root][tag][-1] == (tag[1] == "p") for tag, root in views.items())

    def key(v):
        if v[0] == "hub":
            return v
        assert v[0] in {"p", "n", "t"}
        return (v[0], *(index[i] for i in v[1:]))

    counts, names, fixed, vectors = {}, {}, set(), {}
    for a, b in product(tags, repeat=2):
        cells = {}
        for v in graph:
            cells.setdefault((word[v][a], word[v][b]), []).append(v)
        for (u, v), points in cells.items():
            label = (index[a[0]], a[1], index[b[0]], b[1], u, v)
            counts[label] = min(2, len(points))
            if len(points) == 1:
                point = points[0]
                names[label] = key(point)
                fixed.add(point)
                if point in graph[("x",)]:
                    vectors.setdefault((a[0], b[0]), set()).add((a[1], b[1], u, v))
    assert fixed == ({("hub",)} | {views[t] for t in tags} |
                     {("t", i, j) for i, j in combinations(keep, 2)})
    named = {key(v): tuple(word[v][t] for t in tags) for v in fixed}
    edges = {(key(v), key(w)) for v in fixed for w in graph[v] & fixed}
    return (counts, names, named, edges), vectors


def replacements():
    cases = losses = restrictions = 0
    reference = {}
    for m in range(4, 9):
        keys = range(m)
        pairs = set(combinations(keys, 2))
        row = {(i, j) for i, j in pairs if j - i in (1, m-1)}
        other = pairs - row
        model = graph_at(m, row, other)
        original, entries = table(model, keys)
        graph, views, word = model
        assert word[("x",)] == word[("y",)]
        # One of the two ordinary vertices must pay at each token.
        for i, j in pairs:
            t = ("t", i, j)
            for r in keys:
                a = graph[views[r, "n"]]
                witnesses = {v for v in graph[t] if graph[v].isdisjoint(a)}
                assert witnesses == ({("x",)} if (i, j) in row else {("y",)})
        for k in range(1, m+1):
            for keep in combinations(keys, k):
                data, _ = table(model, keep)
                assert data == reference.setdefault(k, data)
                restrictions += 1
        for i, j in product(keys, repeat=2):
            pair = tuple(sorted((i, j)))
            # Default to a full row. Exclude just the marked pair to keep a zero.
            new = pairs if pair in row else pairs - {pair}
            changed = graph_at(m, new, other)
            data, bits = table(changed, keys)
            assert data == original and changed[2] == word
            assert bits.get((i, j), set()) == entries.get((i, j), set())
            assert bits.get((j, i), set()) == entries.get((j, i), set())
            colors = [1 if a == i else 2 if a == j else 0 for a in keys]
            record = {}
            for a, b in product(keys, repeat=2):
                value = bits.get((a, b), set())
                tag = (colors[a], colors[b], (a > b) - (a < b))
                assert value == record.setdefault(tag, value)
            cases += 1
            if pair in row:
                wrong = graph_at(m, pairs - {pair}, other)
                # Even the entire ordinary word is unchanged, yet the token loses D.
                assert wrong[2][("x",)] == word[("x",)]
                assert not wrong[2][("t", *pair)][0, "n"][4]
                assert word[("t", *pair)][0, "n"][4]
                losses += 1
    print("Position restrictions, replacements, rejected dropped pins:",
          restrictions, cases, losses)


def odd_cycles():
    # The only neighbors of p_i are two named tokens. At each view the
    # target wants both a neighbor and a nonneighbor among those two.
    for m in range(3, 10):
        graph = {}
        for i in range(m):
            for j in (i, (i + 1) % m):
                edge(graph, ("t", i), ("p", j))
            graph["n", i] = set()
        for mask in range(1 << m):
            for copy in range(2):
                u = "u", mask, copy
                graph[u] = set()
                for i in range(m):
                    if mask >> i & 1:
                        edge(graph, u, ("t", i))
        # Label coordinates are F, A, B, C and the closed answer.
        views = [(sign, i) for i in range(m) for sign in ("p", "n")]
        target = {r: (False, False, r[0] == "p", r[0] == "p", r[0] == "p")
                  for r in views}
        word = {}
        for v, ns in graph.items():
            word[v] = {r: (v == r, v in graph[r], bool(ns & graph[r]),
                           bool(graph[r] - ns), bool(graph[r])) for r in views}
        for a, b in product(views, repeat=2):
            assert sum(w[a] == target[a] and w[b] == target[b]
                       for w in word.values()) >= 2
        # Counts on two consecutive views identify the tokens and
        # leave no room for an added ordinary neighbor at either root.
        for i in range(m):
            a, b = ("p", i), ("p", (i+1) % m)
            assert len(graph[a] & graph[b]) == len(graph[a] - graph[b]) == 1
            assert graph[a] & graph[b] == {("t", i)}
        good = {v[1] for v, w in word.items() if w == target and v[0] == "u"}
        assert len(good) == (0 if m % 2 else 2)
        for i, bit in product(range(m), range(2)):
            assert sum((x >> i & 1) == bit for x in good) == (0 if m % 2 else 1)
    print("Doubled projections for cycles of lengths 3 through 9, rows only for even lengths.")


def threshold(n):
    # ceil(log2(n+1)) equals the number of binary digits in positive n.
    assert n > 0
    return isqrt(n.bit_length() - 1) + 1


def delayed_failure(m):
    # A leading sequence of unique universal and isolated vertices.
    # The last removal is universal, with an independent set left over.
    n = 2*m
    graph = [set() for _ in range(n)]
    for i in range(m):
        if (m-i) % 2:
            for j in range(i+1, n):
                graph[i].add(j)
                graph[j].add(i)
    rest, yes = set(range(n)), set()
    for i in range(m):
        layer = {v for v in rest if len(graph[v] & rest) == ((m-i) % 2)*(len(rest)-1)}
        assert layer == {i}
        yes |= layer
        rest -= layer
    assert len(yes) == len(rest) == m
    point = 2**(m*m)
    assert point - 1 >= n
    assert threshold(point - 1) == m and threshold(point) == m + 1


def sizes():
    # Degree>0 can mix arbitrarily. Having exactly one neighbor and
    # exactly one distinct nonneighbor can mix only at size three.
    total = 0
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        best, tiny = 0, 0
        for mask in range(1 << len(pairs)):
            total += 1
            degree = [0]*n
            for i, (a, b) in enumerate(pairs):
                if mask >> i & 1:
                    degree[a] += 1
                    degree[b] += 1
            bad = degree.count(0)
            tiny_yes = sum(d == 1 and n - 1 - d == 1 for d in degree)
            best = max(best, min(bad, n-bad))
            tiny = max(tiny, min(tiny_yes, n-tiny_yes))
        assert (best >= threshold(n)) == (n >= 4)
        assert tiny == int(n == 3)
        assert tiny < threshold(n)
    for m in range(2, 65):
        delayed_failure(m)
    for k in range(1, 129):
        a, b = 2**((k-1)**2), 2**(k*k)
        assert threshold(a) == threshold(b-1) == k
        if a > 1:
            assert threshold(a-1) == k-1
        assert threshold(b) == k+1
    for q in range(1, 17):
        for k in range(10*q+8, 10*q+24):
            s, g, u = 2*k, 2**(q+1), 2*k*q
            h = (1+u)*s*s*g*g + 3*u*g**s
            assert h <= 2**((10*q+6)*k) < 2**((k-1)**2)
    # A synthetic tape tests both terminal bits, with an exceptional
    # value immediately before the boundary. No giant table is built.
    for last in (False, True):
        for limit in (1, 2, 17, 4096):
            cells = [(n % 3 == 0, False) for n in range(limit)]
            cells[-1] = (not last, False)
            cells.append((last, True))
            i = 0
            for n in range(1, 1_000_001):
                if not cells[i][1]:
                    i += 1
                assert i == min(n, limit)
                assert cells[i][0] == (last if n >= limit else cells[n][0])
    print(total, "graphs, 63 layer examples, 128 blocks, 256 size bounds, 8 million tape steps.")


if __name__ == "__main__":
    assert __debug__
    replacements()
    odd_cycles()
    sizes()
