"""Compare compressed rank-four supports with direct set refinement. Stdlib only."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from random import Random


def graph(n, edges):
    g = [set() for _ in range(n)]
    for i, j in edges:
        assert i != j and j not in g[i]
        g[i].add(j)
        g[j].add(i)
    assert max(map(len, g)) <= 3
    return g


def direct(g, r):
    """Literal ordinary T3, including all isolates and all distinct non-neighbours."""
    t = [x == r for x in range(len(g))]
    for _ in range(3):
        t = [(t[x], frozenset(t[y] for y in g[x]),
              frozenset(t[y] for y in range(len(g)) if y != x and y not in g[x]))
             for x in range(len(g))]
    return frozenset(t)


def layers(g, r):
    a = g[r]
    b = set().union(*(g[x] for x in a)) - a - {r}
    c = set().union(*(g[x] for x in b)) - b - a - {r}
    return a, b, c


def classes(a, b, inside, degree):
    active = {x for x in a if degree[x] >= 2}
    full, partial = set(), set()
    for x in b:
        if degree[x] > len(inside[x] & a):
            (full if active <= inside[x] else partial).add(x)
    return full, partial


def extract(g, r):
    counts = Counter(map(len, g))
    live = sum(min(counts[j], 23) for j in (1, 2, 3))
    a, b, c = layers(g, r)
    inner = {r} | a | b
    outside = live - len(inner) + (not g[r])
    inside = {x: g[x] & inner for x in inner}
    degree = {x: len(g[x]) for x in inner}
    isolates = min(3, counts[0]) - (not g[r])
    for j in range(min(2, isolates)):
        inside[-1-j] = set()
        degree[-1-j] = 0
    if outside < 5:
        extra = [(g[x] & b, len(g[x])) for x in sorted(c)]
        counts.subtract(degree.values())
        counts.subtract(d for _, d in extra)
        extra.extend((set(), j) for j in (1, 2, 3) for _ in range(counts[j]))
        assert len(extra) == outside
        return inside, extra
    full, partial = classes(a, b, inside, degree)

    def signature(s, spare):
        return tuple((bool(s & part), bool(part - s)) for part in (full, partial)) + (spare,)

    sig = {signature(g[x] & b, bool(g[x] - b)) for x in c}
    if outside > len(c):
        sig.add(signature(set(), True))
    return inside, degree, full, partial, frozenset(sig)


@cache
def possible(k):
    answers = defaultdict(list)
    edges = list(combinations(range(k), 2))
    for mask in range(1 << len(edges)):
        take = [e for i, e in enumerate(edges) if mask >> i & 1]
        deg = Counter(x for e in take for x in e)
        answers[tuple(deg[i] for i in range(k))].append(take)
    return answers


def scarce(r, inside, extra):
    labels = {x: i for i, x in enumerate(inside)}
    edges = [(labels[x], labels[y]) for x in inside for y in inside[x] if x < y]
    j = len(inside)
    edges.extend((j+i, labels[x]) for i, (s, _) in enumerate(extra) for x in s)
    possibilities = possible(len(extra))[tuple(d - len(s) for s, d in extra)]
    assert possibilities
    values = set()
    for choice in possibilities:
        g = graph(j+len(extra), edges + [(j+x, j+y) for x, y in choice])
        values.add(direct(g, labels[r]))
    assert len(values) == 1
    return values.pop(), len(possibilities)


def abundant(r, inside, degree, full, partial, signatures):
    """Use only retained data. ext represents the common lower type of R."""
    t = {x: x == r for x in inside}
    ext = False
    for _ in range(3):
        new = {}
        for x in inside:
            near = {t[y] for y in inside[x]}
            if degree[x] > len(inside[x]):
                near.add(ext)
            far = {t[y] for y in inside if y != x and y not in inside[x]}
            far.add(ext)
            new[x] = (t[x], frozenset(near), frozenset(far))
        if _ < 2:
            ext = (ext, frozenset({ext}), frozenset(set(t.values()) | {ext}))
            t = new

    support = set(new.values())
    exterior = set()
    for first, second, spare in signatures:
        near = {ext} if spare else set()
        far = {ext} | {t[x] for x in inside if x not in full | partial}
        for part, (touches, misses) in zip((full, partial), (first, second)):
            assert len({t[y] for y in part}) == bool(part)
            if touches:
                near.add(t[next(iter(part))])
            if misses:
                far.add(t[next(iter(part))])
        exterior.add((ext, frozenset(near), frozenset(far)))
    assert len(exterior) == len(signatures) and exterior.isdisjoint(support)
    return frozenset(support | exterior)


def check(g, stats, roots=None):
    stats["graphs"] += 1
    for r in range(len(g)) if roots is None else roots:
        record = extract(g, r)
        if len(record) == 2:
            value, choices = scarce(r, *record)
            stats["small"] += 1
            stats["multiple completions"] += (choices > 1)
        else:
            value = abundant(r, *record)
            stats["large"] += 1
            stats["mixed"] += any(u[0] and p[0] for u, p, _ in record[-1])
            stats["no spare without coverage"] += any(
                not e and not (u[0] and not u[1] or p[0] and not p[1])
                for u, p, e in record[-1])
        assert direct(g, r) == value, (r, g, record)


def exhaustive():
    stats = Counter()
    for n in range(1, 7):
        edges = list(combinations(range(n), 2))
        for m in range(1 << len(edges)):
            take = [e for i, e in enumerate(edges) if m >> i & 1]
            if any(v > 3 for v in Counter(x for e in take for x in e).values()):
                continue
            check(graph(n, take), stats)
    print("labelled through six", dict(stats))


def controls():
    stats = Counter()
    # Saturated isolate count, full and partial types, short cycles, mixed contacts.
    cases = [
        [(0, 1), (0, 2), (1, 3), (2, 3), (1, 4), (2, 5), (3, 6), (4, 6), (5, 7)],
        [(0, 1), (0, 2), (1, 3), (2, 3), (1, 4), (2, 5), (3, 6), (4, 5)],
        [(0, 1), (0, 2), (2, 3), (3, 4)],
        [(i, (i+1) % 6) for i in range(6)] + [(3, 6)],
        [(i, (i+1) % 12) for i in range(12)] + [(3, 12), (9, 13)],
        [(0, 1), (1, 2)] + list(combinations(range(3, 7), 2)),
        [(0, 1), (1, 2)] + [(3, 4), (4, 5), (5, 6), (6, 3)],
        [(0, 1), (1, 2), (2, 3), (2, 4), (3, 5), (4, 6)],
        [(0, 1), (0, 2), (0, 3)] + [(i, 2*i+j) for i in range(1, 10) for j in (2, 3)],
    ]
    assert extract(graph(22, cases[-1]), 0)[-1].isdisjoint(
        {((False, False), (False, True), True)})
    assert extract(graph(24, cases[-1]+[(22, 23)]), 0)[-1].issuperset(
        {((False, False), (False, True), True)})
    for edges in cases:
        n = max(x for e in edges for x in e)+1
        for live_pairs in (0, 3, 14):
            pad = [(n+2*i, n+2*i+1) for i in range(live_pairs)]
            for isolates in (0, 1, 2, 3, 6):
                check(graph(n+len(pad)*2+isolates, edges+pad), stats)
    for edges in (cases[3], cases[4]):
        n = max(x for e in edges for x in e)+1
        sig = extract(graph(n+8, edges+[(i, i+1) for i in range(n, n+8, 2)]), 0)[-1]
        assert sig == {((False, False), (True, n == 14), True),
                       ((False, False), (False, True), True)}
    print("controls", dict(stats))


def varied():
    rng = Random(404)
    stats = Counter()
    for n in (7, 8, 9, 10, 13, 14, 15, 22, 23, 24, 36):
        edges = list(combinations(range(n), 2))
        for k in range(60):
            rng.shuffle(edges)
            deg = [0]*n
            take = []
            for x, y in edges:
                if len(take) >= k*(3*n//2)//59:
                    break
                if deg[x] < 3 and deg[y] < 3:
                    take.append((x, y))
                    deg[x] += 1
                    deg[y] += 1
            check(graph(n, take), stats)
    print("varied", dict(stats))


if __name__ == "__main__":
    exhaustive()
    controls()
    varied()
