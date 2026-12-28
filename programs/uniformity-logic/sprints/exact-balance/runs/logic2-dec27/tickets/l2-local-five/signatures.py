"""Compare votes.md with four full type rounds using one common dictionary."""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random

from controls import CASES, connect, layers, ordinary, path, ring, union


def by_type(vertices, types):
    groups = defaultdict(set)
    for x in vertices:
        groups[types[x]].add(x)
    return groups


def small(g, r, k, c, d, iso, live_total, books):
    # The retained part has no edges specified within or beyond D.
    keep = k | c | d
    order = [r] + sorted(keep - {r})
    index = {x: i for i, x in enumerate(order)}
    left = live_total - Counter(len(g[x]) for x in keep if g[x])
    h = [{index[y] for y in g[x] & keep if x not in d or y not in d} for x in order]
    need = [len(g[x]) - len(h[index[x]]) for x in order] + list(left.elements())
    h.extend(set() for _ in range(len(need) - len(h) + iso))
    unknown = [x for x, a in enumerate(need) if a]
    assert len(unknown) <= (3 if c else 4)
    edges = list(combinations(unknown, 2))
    for selected in combinations(edges, sum(need)//2):
        if Counter(x for e in selected for x in e) == Counter(dict(enumerate(need))):
            for x, y in selected:
                connect(h, x, y)
            return ordinary(h, 0, books)[-1]
    raise AssertionError("infeasible residual")


def compressed(g, r, books, cases):
    a, b, c, d = layers(g, r)
    k = {r} | a | b
    counts = Counter(map(len, g))
    marked_iso = int(not g[r])
    iso = min(2, min(counts[0], 3) - marked_iso)
    live = Counter({i: min(counts[i], 47) for i in (1, 2, 3)})
    m = min(47, sum(live.values()))
    outer = m - len(k) + marked_iso
    if outer <= 4:
        cases["small"] += 1
        return small(g, r, k, c, d, iso, live, books)
    far = outer - len(c)
    if far < 5:
        cases["scarce"] += 1
    elif m < 47:
        cases["intermediate"] += 1
    else:
        cases["abundant"] += 1
    # -1 is an unmarked isolate, -2 a common exterior representative.
    z, u = -1, -2
    t = {x: int(x == r) for x in k}
    t[z] = t[u] = 0

    def code(i, prev, yes, no):
        book = books[i - 1]
        return book.setdefault((prev, frozenset(yes), frozenset(no)), len(book))

    for i in (1, 2, 3):
        pop = Counter(t[x] for x in k)
        pop[t[u]] += outer
        if iso:
            pop[t[z]] += iso
        new = {}
        for x in k | ({z} if iso else set()):
            ns = g[x] & k if x != z else set()
            hits = Counter(t[v] for v in ns)
            if x != z and len(g[x]) > len(ns):
                hits[t[u]] += len(g[x]) - len(ns)
            misses = {y for y in pop if pop[y] > hits[y] + (y == t[x])}
            new[x] = code(i, t[x], hits, misses)
        if i == 3:
            eligible = {x for x in b if g[x] - a}
            classes = by_type(eligible, t)
            assert len(classes) <= 2
            for x in c:
                hits = {y for y, j in classes.items() if j & g[x]}
                if len(g[x]) > len(g[x] & b):
                    hits.add(t[u])
                misses = set(pop) - {y for y, j in classes.items() if j <= g[x]}
                new[x] = code(3, t[u], hits, misses)
        new[u] = code(i, t[u], {t[u]}, set(pop))
        t = new

    core = by_type(k, t)
    middle = by_type(b, t)
    rows = by_type(c, t)
    all_types = set(core) | set(rows) | ({t[z]} if iso else set()) | ({t[u]} if far else set())
    assert len(all_types) == len(core) + len(rows) + bool(iso) + bool(far)
    support = set()
    if iso:
        support.add(code(4, t[z], set(), all_types - ({t[z]} if iso == 1 else set())))
    for x in k | c | d:
        # Each region sees only the indicated classes, plus a possible far neighbour.
        view = (core | rows) if x in b else (core if x in k else
                    (middle | rows if x in c else rows))
        yes, no = set(), all_types - set(view)
        for y, j in view.items():
            if g[x] & j:
                yes.add(y)
            if j - g[x] - {x}:
                no.add(y)
        if x not in k:
            known = b | c if x in c else c
            count = len(g[x]) - len(g[x] & known)
            if count:
                yes.add(t[u])
            if far <= count + (x in d):
                no.discard(t[u])
        support.add(code(4, t[u] if x in d else t[x], yes, no))
    if m >= 47:
        residual = {True}
    else:
        remain = live - Counter(len(g[x]) for x in k | c | d if g[x])
        residual = {far > v + 1 for v in remain}
    for miss in residual:
        support.add(code(4, t[u], {t[u]}, all_types if miss else all_types - {t[u]}))
    return support

def examples():
    for n in range(1, 6):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            g = [set() for _ in range(n)]
            for i, (x, y) in enumerate(edges):
                if (mask >> i) & 1:
                    connect(g, x, y)
            if max(map(len, g)) <= 3:
                yield g
    for _, pattern, _, _ in CASES:
        for iso in (0, 1, 2, 3, 5):
            for g in (ring(pattern), ring(pattern*2)):
                yield union(g, *([path(1)] * iso))
    # Test both thresholds and a failed non-neighbour reserve.
    for depth in (2, 3, 4):
        tree = [set()]
        start = 0
        for step in range(depth):
            end = len(tree)
            for parent in range(start, end):
                for _ in range(2 if step else 3):
                    tree.append(set())
                    connect(tree, parent, len(tree) - 1)
            start = end
        for extra in ([], path(2), path(3), path(4), path(5), [set(range(4)) - {i} for i in range(4)]):
            yield union(tree, extra)
    rng = Random(510228)
    for n in range(6, 69):
        for _ in range(4):
            g = [set() for _ in range(n)]
            ports = list(range(n)) * 3
            rng.shuffle(ports)
            while len(ports) > 1:
                x, y = ports.pop(), ports.pop()
                if x != y and x not in g[y]:
                    connect(g, x, y)
            yield union(g, *([path(1)] * rng.randrange(5)))


def seven_patch():
    # Seven radial edges, inner edges and outer four-edge paths.
    base = [set() for _ in range(14)]
    for x in range(7):
        y = (x + 1) % 7
        connect(base, x, y)
        connect(base, x, x + 7)
        outer = [x + 7, 14 + 3*x, 15 + 3*x, 16 + 3*x, y + 7]
        base.extend(set() for _ in range(3))
        for v, w in zip(outer, outer[1:]):
            connect(base, v, w)
    for x in range(14, 35):
        v = x
        for _ in range(2):
            base.append(set())
            connect(base, v, len(base) - 1)
            v = len(base) - 1
    n = len(base)
    g = union(base, base)
    h = union(base, base)
    for x, y in ((0, 1), (14, 15)):
        for s in (0, n):
            h[x+s].remove(y+s)
            h[y+s].remove(x+s)
        connect(h, x, y+n)
        connect(h, x+n, y)
    return g, h

def silent():
    paired = 0
    for k in (6, 8):
        for length in range(2, 7):
            arms = [length] * k
            small_ring = ring(arms)
            g, h = union(small_ring, small_ring), ring(arms * 2)
            for r in range(len(g)):
                books = [{} for _ in range(4)]
                assert ordinary(g, r, books) == ordinary(h, r, books)
                paired += 1
    g, h = seven_patch()
    for r in range(len(g)):
        books = [{} for _ in range(4)]
        assert ordinary(g, r, books) == ordinary(h, r, books)
        if r % 77 < 7:
            for graph, expected in ((g, 3), (h, 2)):
                _, _, c, d = layers(graph, r)
                assert (len(c), len(d)) == (12, 22 - 2*expected)
                assert sum(len(graph[x] & c) for x in c) == 2 * expected
                assert all(len(graph[x] & d) >= 1 for x in c)
                assert all(len(graph[x] & c) == 1 for x in d)
        paired += 1
    print("silent paired marks", paired)


if __name__ == "__main__":
    totals = Counter()
    for index, graph in enumerate(examples(), 1):
        for root in range(len(graph)):
            dictionaries = [{} for _ in range(4)]
            got = compressed(graph, root, dictionaries, totals)
            expected = ordinary(graph, root, dictionaries)[-1]
            assert got == expected, (index, root, graph, got, expected)
    print(index, "graphs", sum(totals.values()), "marks", dict(totals))
    silent()
