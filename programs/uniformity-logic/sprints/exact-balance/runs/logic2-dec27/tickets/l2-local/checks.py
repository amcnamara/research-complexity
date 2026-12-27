"""Finite tests on supplied graphs, independent of any realization procedure."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import runpy

# Use the earlier reviewer's full assignment matrices, not the local rule.
BASE = (Path(__file__).resolve().parents[5] / "bounded-invariance" / "runs" /
        "logic-dec27" / "tickets" / "logic-check-degree" / "assignments.py")
assert sha256(BASE.read_bytes()).hexdigest() == (
    "2c1aa5a4c151a2e48985dd2d13fb3fe70aa1fe4e1ab94e181e50e053f74595f0")
old = runpy.run_path(str(BASE))
Game, graph, union, path, pairs, fill, component = (
    old[name] for name in ("Game", "graph", "union", "path", "pairs", "fill", "component")
)


def volume(j):
    return 3 * 2**j - 2


def cutoff(q):
    return max(volume(q-1) + 1, volume(q-2) + 5)


def distances(g, root):
    dist = dict.fromkeys(range(len(g)), float("inf"))
    dist[root] = 0
    todo = [root]
    for x in todo:
        for y in g[x]:
            if dist[y] == float("inf"):
                dist[y] = dist[x]+1
                todo.append(y)
    return dist


def small_key(g, dist, q):
    """Canonicalize a projected ball by permuting only within small groups."""
    r = q-1
    m = sum(map(bool, g))
    large = m >= cutoff(q)
    isolates = len(g) - m
    iso_root = any(d == 0 and not g[v] for v, d in dist.items())
    info = (min(isolates, 2 + iso_root),
            None if large else tuple(sorted(len(row) for row in g if row)))
    groups = defaultdict(list)
    for v, d in dist.items():
        if d > r:
            continue
        label = -1
        if d == r:
            label = int(any(dist[w] >= r for w in g[v])) if large else len(g[v])
        groups[d, label].append(v)
    labels = tuple(sorted((key, len(vs)) for key, vs in groups.items()))

    def matrices():
        for blocks in product(*(permutations(groups[key]) for key, _ in labels)):
            perm = [v for block in blocks for v in block]
            yield tuple(w in g[v] for v, w in combinations(perm, 2) if dist[v] < r)
    return info, labels, min(matrices())


def tiny():
    game = Game(4)
    seen, counts = {}, Counter()
    for n in range(1, 7):
        edge = list(combinations(range(n), 2))
        for mask in range(1 << len(edge)):
            g = graph(n, (e for i, e in enumerate(edge) if mask >> i & 1))
            if any(len(row) > 3 for row in g):
                continue
            counts["graphs"] += 1
            for root in range(n):
                kind = game.signature(g, root)
                dist = distances(g, root)
                for q in range(2, 5):
                    key = (q, small_key(g, dist, q))
                    if key in seen:
                        counts["repeated"] += 1
                    assert seen.setdefault(key, kind[q]) == kind[q], (g, root, key)
                    counts["cases"] += 1
                    if q >= 3 and sum(bool(g[x]) and d > q-3 for x, d in dist.items()) <= 4:
                        counts["short reserve"] += 1
    print("assignment matrices", dict(counts), "keys", len(seen))


def tree(r):
    nxt = 1
    layer = [0]
    edges = []
    for _ in range(r):
        more = []
        for x in layer:
            for _ in range(3 if x == 0 else 2):
                edges.append((x, nxt))
                more.append(nxt)
                nxt += 1
        layer = more
    assert nxt == volume(r)
    return graph(nxt, edges)


def boundary():
    matched = 0
    for q in range(2, 6):
        k = cutoff(q)
        game = Game(q)

        def same(g, u, h, v):
            return game.signature(g, u)[q] == game.signature(h, v)[q]

        # The large-regime score cannot start at K-1 without other global data.
        if q == 2:
            g = graph(5, [(0, 1), (1, 2), (2, 3), (2, 4)])
        else:
            g = tree(q-1)
        h = union(g, path(2))
        assert len(g) == k-1 and component(g, 0, q) == component(h, 0, q)
        assert not same(g, 0, h, 0)
        for excess in range(3):
            for iso in range(5):
                g = union(path(q+2), fill(k+excess-(q+2)), graph(iso))
                h = union(component(g, 0, q), pairs(2*k), graph(min(iso, 2)))
                assert same(g, 0, h, 0)
                matched += 1
                if iso:
                    h = union(pairs(2*k), graph(min(iso, 3)))
                    assert same(g, len(g)-1, h, len(h)-1)
                    matched += 1

    # Rooted q-ball agrees in disconnected components of unequal orders.
    g = union(path(14), path(19))
    game = Game(4)
    assert component(g, 0, 4) == component(g, 14, 4)
    assert game.signature(g, 0) == game.signature(g, 14)
    # Small remote live graphs of order four matter to a marked isolate.
    star = graph(4, [(0, x) for x in (1, 2, 3)])
    assert game.signature(union(graph(1), star), 0)[3] != game.signature(
        union(graph(1), path(4)), 0)[3]
    # Two unmarked isolates remain exactly when I >= 3 for this mark.
    sig = [game.signature(union(graph(i), pairs(24)), 0)[3] for i in (2, 3, 4)]
    assert sig[0] != sig[1] == sig[2]
    print("cutoff comparisons", matched, "lower cutoff failures", 4,
          "distant match, remote degree and isolate controls passed")


def paths():
    count = 0
    for q in range(2, 51):
        a = (2*q-1, 2*q+1)
        c = (2*q, 2*q)
        failures = (2,)*(2*q)
        pad = a+c+(2,)*(4*q-1)

        def hist(sizes, r):
            # Exact unlabelled path type at a root, up to reflection.
            return Counter(tuple(sorted((min(x, r), min(n-1-x, r))))
                           for n in sizes for x in range(n))

        def score(sizes):
            return sum(max(x, n-1-x) >= q for n in sizes for x in range(n))

        assert hist(a, q-1) == hist(c, q-1)
        assert hist(a, q) != hist(c, q)
        assert 2*score(pad) == sum(pad)
        for cap in (1, 2, 5):
            g = a+failures+pad*cap
            h = c+failures+pad*cap
            assert sum(g) == sum(h) == 2*score(h) == 2*score(g)+2
            for r in (q-1, q, 3*q):
                def clipped(sizes):
                    return {key: min(cap, v) for key, v in hist(sizes, r).items()}
                assert clipped(g) == clipped(h)
                count += 1
        if q <= 8:
            for sizes in (a+failures, c+failures):
                g = union(*(path(n) for n in sizes))
                # Evaluate (4) at each root, without the endpoint shortcut.
                good = 0
                for root in range(len(g)):
                    d = distances(g, root)
                    good += any(d[x] == q-1 and any(d[y] > q-2 for y in g[x])
                                for x in range(len(g)))
                assert good == score(sizes)
    print("sharp path ranks", 49, "capped comparisons", count)


def subtraction():
    count = 0
    for t in range(1, 9):
        for r in range(5):
            v = volume(r)
            for c in range(t+v+3):
                for d in range(min(v, c)+1):
                    assert min(t, min(c, t+v)-d) == min(t, c-d)
                    count += 1
            assert min(t, min(t+v, t+v-1)-v) != t
    print("threshold cases", count, "one-less failures", 40)


if __name__ == "__main__":
    subtraction()
    paths()
    boundary()
    tiny()
