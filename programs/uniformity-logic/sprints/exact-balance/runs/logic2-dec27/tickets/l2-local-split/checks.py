"""Adverse inputs and complete-mark replay for projection.py. No dependencies."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random
from sys import argv

from projection import graph, pairs, project, reduce_word


def discovered(n):
    """Every connected subcubic graph occurs up to labelling. Repetitions allowed."""
    g = [set() for _ in range(n)]

    def fill(i, next_vertex):
        if i == n:
            yield [s.copy() for s in g]
            return
        room = 3-len(g[i])
        existing = [j for j in range(i+1, next_vertex)
                    if j not in g[i] and len(g[j]) < 3]
        for count in range(min(room, len(existing))+1):
            for subset in combinations(existing, count):
                for size in range(min(room-count, n-next_vertex)+1):
                    new = next_vertex+size
                    if new == i+1 and new != n:
                        continue
                    targets = subset+tuple(range(next_vertex, new))
                    for j in targets:
                        g[i].add(j)
                        g[j].add(i)
                    yield from fill(i+1, new)
                    for j in targets:
                        g[i].remove(j)
                        g[j].remove(i)

    yield from fill(0, 1)


def record(g, r, traces=None, log=None):
    a = g[r]
    b = set().union(*(g[x] for x in a)) - a - {r}
    c = set().union(*(g[x] for x in b)) - b - a - {r}
    k = a | b | {r}
    active = {y for y in a if len(g[y]) >= 2}
    full = {y for y in b if active <= g[y] and g[y]-a}
    partial = {y for y in b if y not in full and g[y]-a}
    rows = set()
    for x in c:
        s = g[x] & b
        rows.add((bool(s & full), bool(full-s), bool(s & partial), bool(partial-s),
                  bool(g[x]-s)))
        if traces is None or len(s) < 2:
            continue
        seen = {min(s)}
        while True:
            around = seen.copy()
            for _ in range(3):
                around |= set().union(*(g[u] for u in around)) & k
            if s & around == seen:
                break
            seen = s & around
        if s == seen:
            continue
        assert s <= partial
        words = {reduce_word(traces[r, u]+traces[u, v]+traces[v, x])
                 for v in s for u in g[v] & a}
        if s == partial or s == g[x]:
            log[f"required {len(s)}/{len(g[x])}"] += 1
            assert len(words) == 1, (r, x, g, words)
        elif len(words) > 1:
            log["unforced separation"] += 1
    return k, rows


def lift(g, traces):
    """Three copies re-paired on projected edges with two different permutations."""
    def crossed(start, word):
        for z in word:
            if abs(z) % 2 == 0:
                start = 2-start
            else:
                start = (start+(1 if z > 0 else -1)) % 3
        return start

    n = len(g)
    return graph(3*n, ((x+i*n, y+n*crossed(i, traces[x, y]))
                       for x, y in pairs(g) for i in range(3)))


def check(g, log, restore=True):
    n = len(g)
    traces = project(g, log)
    log["graphs"] += 1
    log["roots"] += n
    restored = lift(g, traces) if restore else None
    for x in range(n):
        ball, rows = record(g, x, traces, log)
        if restore:
            for i in range(3):
                new, now = record(restored, x+i*n)
                assert len(new) == len(ball) and {z % n for z in new} == ball
                for z in new:
                    assert len(restored[z]) == len(g[z % n])
                    assert {y % n for y in restored[z] & new} == g[z % n] & ball
                assert now == rows
                log["restored"] += 1


def strip(count, close=False, twist=(0, 1, 2)):
    edges = [(4*i, 4*i+j) for i in range(count) for j in range(1, 4)]
    edges += [(4*i+j, 4*(i+1)+j) for i in range(count-1) for j in range(1, 4)]
    if close:
        edges += [(4*(count-1)+1+j, 1+twist[j]) for j in range(3)]
    return graph(4*count, edges)


def ladder(size, cap):
    edges = [(2*i, 2*i+1) for i in range(size)]
    edges += [(2*i+j, 2*i+2+j) for i in range(size-1) for j in range(2)]
    if cap:
        edges += [(2*size-2+j, j ^ (cap-1)) for j in range(2)]
    return graph(2*size, edges)


def paired(twists, h):
    """COUNT sparse.md example. Two poles per site, one shared pair per link."""
    edges = []
    offset = 2*len(h)
    for j, (i, k) in enumerate(pairs(h)):
        a, b = offset+2*j, offset+2*j+1
        flip = (twists >> j) & 1
        edges += [(a, b), (a, 2*i), (b, 2*i+1), (a, 2*k+flip), (b, 2*k+1-flip)]
    return graph(5*len(h), edges)


def sites(h):
    """LOCAL hexagons.md example without its padding."""
    edges = []
    slots = {}
    for x in range(len(h)):
        n = 13*x
        edges.extend((n, n+i+1) for i in range(3))
        for i, y in enumerate(sorted(h[x])):
            a, b, c = range(n+3*i+4, n+3*i+7)
            slots[x, y] = a, b
            edges.extend([(n+1+i, a), (a, b), (b, c), (c, n+1+(i+1) % 3)])
    n = 13*len(h)
    for x, y in pairs(h):
        a, b = slots[x, y]
        c, d = slots[y, x]
        edges.extend([(b, n), (n, c), (d, n+1), (n+1, a)])
        n += 2
    return graph(n, edges)


def controls():
    counts = Counter()
    for size in (3, 4, 5, 12, 13, 14, 19, 60, 89):
        for cap in range(3):
            check(ladder(size, cap), counts)
        check(strip(size), counts)
        for twist in permutations(range(3)):
            check(strip(size, True, twist), counts)
    # Two outside centres use identical tips after folding the first link.
    fork = [(0, i) for i in (4, 5, 6)] + [(1, i) for i in (7, 8, 9)]
    fork += [(i, i+3) for i in (4, 5, 6)] + [(i, i+6) for i in (4, 5, 6)]
    fork += list(product((2, 3), (10, 11, 12)))
    # Exercise the star step directly. The usual preprocessing catches the twins.
    from projection import fold, links
    raw = graph(13, fork)
    fold(raw, sorted(links(raw)), counts)
    check(raw, counts)
    for k in (6, 12, 30):
        check(graph(k, [(i, (i+1) % k) for i in range(k)]), counts)
    for h in (graph(4, combinations(range(4), 2)), graph(6, product(range(3), range(3, 6))),
              graph(6, [(i, (i+1) % 3) for i in range(3)] +
                       [(i+3, (i+1) % 3+3) for i in range(3)] +
                       [(i, i+3) for i in range(3)])):
        check(sites(h), counts)
        for twist in range(2**len(pairs(h))):
            check(paired(twist, h), counts)
    print("controls", dict(counts))


def varied():
    totals = Counter()
    rng = Random(434)
    for _ in range(2000):
        n = rng.randrange(8, 53)
        edges = list(combinations(range(n), 2))
        rng.shuffle(edges)
        chosen = []
        degree = [0]*n
        for x, y in edges:
            if degree[x] < 3 and degree[y] < 3:
                chosen.append((x, y))
                degree[x] += 1
                degree[y] += 1
        check(graph(n, chosen), totals)
    print("varied", dict(totals))


def exhaustive(limit):
    total = Counter()
    for n in range(1, limit+1):
        before = total["graphs"]
        for g in discovered(n):
            check(g, total, n <= 8)
        print("order", n, total["graphs"]-before)
    print("discovery", dict(total))


if __name__ == "__main__":
    controls()
    varied()
    exhaustive(int(argv[1]) if len(argv) == 2 else 9)
