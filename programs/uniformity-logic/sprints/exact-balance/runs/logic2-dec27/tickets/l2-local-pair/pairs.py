"""Exact finite pieces for the joint vote. Standard Python, no external data."""

from collections import Counter
from itertools import product

TYPES = ("H00", "H01", "H10", "H11", "J00", "J01", "J10", "J11")


def join(g, a, b):
    assert a != b and b not in g[a]
    g[a].add(b)
    g[b].add(a)


def union(*parts):
    result = []
    for g in parts:
        offset = len(result)
        result.extend({v + offset for v in ns} for ns in g)
    return result


def cycle(n):
    assert n >= 3
    return [{(v-1) % n, (v+1) % n} for v in range(n)]


def theta(*lengths):
    g = [set(), set()]
    for n in lengths:
        v = 0
        for _ in range(n-1):
            g.append(set())
            join(g, v, len(g)-1)
            v = len(g)-1
        join(g, v, 1)
    return g


def matching(n, subdivide=False):
    g = cycle(n)
    for v in range(0, n, 2):
        join(g, v, (v+5) % n)
    if subdivide:
        g[0].remove(1)
        g[1].remove(0)
        g.append(set())
        join(g, 0, n)
        join(g, 1, n)
    return g


def ring(a, e):
    g = union(cycle(6), cycle(a+11+e))
    for x, y in zip((0, 1, 2, 4, 5), (0, a, a+4, a+7, a+11)):
        join(g, x, 6+y)
    return g


def layers(g, r):
    found = {r}
    front = {r}
    out = []
    for _ in range(4):
        front = {v for u in front for v in g[u]} - found
        found.update(front)
        out.append(front)
    return out


def bits(g, r):
    a, b, c, d = layers(g, r)
    return (int(any(g[x] <= b for x in c)),
            int(any(g[x] & c for x in c)),
            int(any(g[x] <= c for x in d)))


def ordinary(g, r, books):
    """Full support, including distinct non-neighbours and isolate observations."""
    t = [int(v == r) for v in range(len(g))]
    for book in books:
        old = Counter(t)
        result = []
        for v, ns in enumerate(g):
            adjacent = Counter(t[u] for u in ns)
            missing = frozenset(z for z in old if old[z] > adjacent[z] + (z == t[v]))
            key = (t[v], frozenset(adjacent), missing)
            result.append(book.setdefault(key, len(book)))
        t = result
    return frozenset(t)


def check_host(g):
    for r, ns in enumerate(g):
        assert r not in ns and len(ns) in (0, 2, 3) and all(r in g[x] for x in ns)
        a, b, _, _ = layers(g, r)
        assert not any(g[x] & a for x in a)
        assert len(b) == sum(len(g[x])-1 for x in a)
        assert not any(g[x] & b for x in b)


def table():
    return {
        "C7": cycle(7), "C8": cycle(8), "C9": cycle(9),
        "444": theta(4, 4, 4), "255": theta(2, 5, 5),
        "344": theta(3, 4, 4), "167": theta(1, 6, 7), "256": theta(2, 5, 6),
        "346": theta(3, 4, 6),
        "M24": matching(24), "M16": matching(16),
        "S14": matching(14, True), "S16": matching(16, True),
        "R66": ring(6, 6), "R56": ring(5, 6),
        "R46": ring(4, 6), "R45": ring(4, 5),
    }


def check_table(pieces):
    counts = {}
    for iso in range(4):
        books = [{}, {}, {}]
        pad = union(cycle(23), [set() for _ in range(iso)])
        h = ordinary(pad, 0, books)
        j = ordinary(union(matching(16), pad), 0, books)
        assert h != j
        for name, g in pieces.items():
            check_host(g)
            padded = union(g, pad)
            hist = Counter()
            for r in range(len(g)):
                sat3, lateral, sat4 = bits(g, r)
                support = ordinary(padded, r, books)
                assert support == (j if sat3 else h)
                hist["HJ"[sat3] + str(lateral) + str(sat4)] += 1
            assert counts.setdefault(name, hist) == hist
    for name, hist in counts.items():
        print(name, sum(hist.values()), *(hist[t] for t in TYPES))
    return counts


# Main piece, number of votes, list of corrections with allowed multiplicities.
ROWS = [
    ("C8", 8, [("444", 8)]), ("C7", 7, [("255", 7)]),
    ("344", 6, [("167", 3), ("256", 2)]),
    ("M24", 24, [("R66", 24)]), ("M16", 16, [("R56", 16)]),
    ("S14", 12, [("R46", 12)]), ("S16", 12, [("R45", 12)]),
]


def arithmetic(pieces, counts):
    # Orient every nonconstant table with H00 positive.
    checks = 0
    for mask in range(1, 128):
        neg = {t for k, t in enumerate(TYPES[1:]) if mask & (1 << k)}
        main, step, opts = ROWS[(mask & -mask).bit_length()-1]
        votes = {key: sum(hist[t] for t in neg) for key, hist in counts.items()}
        assert votes["C9"] == 0 and votes[main] == step
        assert 3*len(pieces[main]) <= 5*step
        corrections = {}
        for mults in product(*(range(b) for _, b in opts)):
            v = sum(c * votes[name] for c, (name, _) in zip(mults, opts))
            n = sum(c * len(pieces[name]) for c, (name, _) in zip(mults, opts))
            assert v <= 667 and n <= 667
            corrections[v % step] = (v, n)
        assert len(corrections) == step
        for iso in range(4):
            for j in sorted({0, iso}):
                for n in range(4100, 4100 + 2*step, 2):
                    need = n//2 - j
                    v, cost = corrections[need % step]
                    num, rem = divmod(need - v, step)
                    spare = n - iso - cost - num * len(pieces[main])
                    assert not rem and num >= 0 and spare >= 9
                    assert 2*(j + num*step + v) == n
                    checks += 1
    print("table, isolate, residue checks", checks)


def matched(k, iso):
    a = theta(3, 4, 4)
    empty = [set() for _ in range(iso)]
    first = union(*([a]*k), cycle(2*k-iso), empty)
    second = union(*([a]*(k-4)), *([theta(2, 5, 5)]*3), theta(3, 4, 6),
                   *([cycle(8)]*3), cycle(2*k-29-iso), empty)
    books = [{}, {}, {}]
    rows = []
    for g in (first, second):
        check_host(g)
        assert len(g) == 12*k
        rows.append([(len(ns), ordinary(g, r, books), *bits(g, r)[1:])
                     for r, ns in enumerate(g)])
    for j in (2, 3):
        a, b = [Counter((v[0], v[1], v[j]) for v in side) for side in rows]
        assert a == b
    both = [sum(x[2] * x[3] for x in side) for side in rows]
    assert both == [6*k, 6*k - 24]
    print("matched", 12*k, iso, both)


if __name__ == "__main__":
    pieces = table()
    arithmetic(pieces, check_table(pieces))
    for i in range(4):
        matched(21, i)
