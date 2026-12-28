"""Stress the simultaneous signature updates on genuine lifted graphs."""

from collections import Counter, defaultdict
from random import Random

from controls import CASES, connect, layers, ordinary, path, ring, union
from signatures import by_type, seven_patch


def third(g, r, books):
    # Independent level-three class names on the old graph.
    code = [int(x == r) for x in range(len(g))]
    for book in books:
        pop = Counter(code)
        layer = []
        for x, adj in enumerate(g):
            seen = Counter(code[y] for y in adj)
            missing = frozenset(v for v in pop if seen[v] + (code[x] == v) < pop[v])
            key = code[x], frozenset(seen), missing
            layer.append(book.setdefault(key, len(book)))
        code = layer
    return code


def compare(g, h, r, n, stats):
    a, b, c, d = layers(g, r)
    ha, hb, hc, hd = layers(h, r)
    images = lambda group: {v % n for v in group}
    assert (images(ha), images(hb), images(hc)) == (a, b, c)
    assert (len(ha), len(hb)) == (len(a), len(b))
    copies = defaultdict(list)
    for x in hc | hd:
        copies[x % n].append(x)
    splits = {x for x in c if sum(y in hc for y in copies[x]) > 1}
    lost = {(x, y) for x in c for y in g[x] & c}
    lost -= {(x % n, y % n) for x in hc for y in h[x] & hc}
    broken = {x for x in d if len(g[x] & c) > 1 and len(copies[x]) > 1}
    event = (bool(splits), bool(lost), bool(broken))
    stats["centres"] += 1
    if not any(event):
        assert all(len(copies[x]) == 1 for x in c | d)
        return

    names = [{}, {}, {}]
    t = third(g, r, names)
    bc, cc = by_type(b, t), by_type(c, t)
    active = {x for x in a if len(g[x]) > 1}
    f = {x for x in b if g[x] - a}
    p = {x for x in f if active - g[x]}
    e = {x for x in c if g[x] - b and (g[x] & b) < p}
    if e:
        assert cc[t[min(e)]] == e

    for x in splits:
        ps = g[x] & b
        if (x not in e or len(e) < 4 or len(ps) != 2 or len(g[x]) != 3 or
                len({t[i] for i in ps}) != 1 or len(bc[t[min(ps)]]) < 3 or
                not (g[x] & d) or len(g[next(iter(g[x] & d))] & c) != 1):
            stats["outside-six"] += 1
            return
    for y in broken:
        if len({t[x] for x in g[y] & c}) != 1:
            stats["outside-mixed"] += 1
            return
    assert all(x in e and y in e for x, y in lost)

    def tests(x, adj, classes):
        return (frozenset(j for j in classes if classes[j] & adj),
                frozenset(j for j in classes if classes[j] - adj - {x}))

    def middle(drop):
        rows = set()
        for x in c:
            adj = {y for y in g[x] if (x, y) not in drop}
            rows.add((t[x], tests(x, adj, bc), tests(x, adj, cc),
                      len(g[x]) > len(adj & (b | c))))
        return rows

    def generic(i):
        return (frozenset({i}), frozenset(cc)), True

    def old(x):
        return tests(x, g[x], cc), bool(g[x] - c)

    updated = {old(x) for x in d - broken}
    updated.update(generic(t[min(g[y] & c)]) for y in broken)
    if splits or lost:
        updated.add(generic(t[min(e)]))
    m_change = middle(lost) != middle(set())
    d_change = updated != {old(x) for x in d}
    u = third(h, r, names)
    bc2, cc2 = by_type(hb, u), by_type(hc, u)
    assert set(bc2) == set(bc) and set(cc2) == set(cc)
    assert middle(lost) == {(u[x], tests(x, h[x], bc2), tests(x, h[x], cc2),
                              bool(h[x] - hb - hc)) for x in hc}
    assert updated == {(tests(y, h[y], cc2), bool(h[y] - hc)) for y in hd}
    books = [{} for _ in range(4)]
    before, after = (ordinary(graph, r, books) for graph in (g, h))
    assert before[:3] == after[:3]
    assert (before[3] != after[3]) == (m_change or d_change)
    stats["tested"] += 1
    stats["changed"] += int(m_change or d_change)
    stats["simultaneous"] += int(sum(event) >= 2)
    for name, occurs in zip(("six", "seven", "eight"), event):
        stats[name] += int(occurs)
    stats["only fourth"] += int(d_change and not m_change)
    stats["only third"] += int(m_change and not d_change)
    stats["both"] += int(m_change and d_change)

def eligible(g, x, y):
    # No cycle of at most five uses the switched edge.
    reached = {x}
    for _ in range(4):
        reached |= {v for w in reached for v in g[w] if (w, v) != (x, y)}
    return y not in reached


def lifted(g, switches):
    old, h = union(g, g), union(g, g)
    n = len(g)
    for x, y in switches:
        assert eligible(g, x, y)
        for s in (0, n):
            h[x+s].remove(y+s)
            h[y+s].remove(x+s)
        connect(h, x, y+n)
        connect(h, x+n, y)
    return old, h


def pairs():
    yield seven_patch()
    for _, pattern, _, _ in CASES:
        yield lifted(ring(pattern), [(0, 1+pattern[0])])
    for k in (6, 8):
        for length in range(2, 7):
            yield lifted(ring([length]*k), [(0, 1+length)])
    # Three internally disjoint four-step paths with the same two ends.
    g = [set() for _ in range(11)]
    for i in (2, 5, 8):
        for x, y in ((0, i), (i, i+1), (i+1, i+2), (i+2, 1)):
            connect(g, x, y)
    yield lifted(g, [(0, 2)])
    rng = Random(776550)
    for n in range(14, 39):
        for _ in range(6):
            g = ring([0] * n)
            free = list(range(n))
            rng.shuffle(free)
            while len(free) > 1:
                x, y = free.pop(), free.pop()
                if y not in g[x]:
                    connect(g, x, y)
            edges = [(x, y) for x in range(n) for y in sorted(g[x])
                     if x < y and eligible(g, x, y)]
            if edges:
                yield lifted(g, rng.sample(edges, min(4, len(edges))))


if __name__ == "__main__":
    totals = Counter()
    for index, (old, new) in enumerate(pairs(), 1):
        size = len(old)//2
        if len(old) < 47:
            padding = path(max(2, 47 - len(old)))
            old, new = union(old, padding), union(new, padding)
        for root in range(size):
            compare(old, new, root, size, totals)
    print(index, "pairs", dict(totals))
