"""Rank-five populations checked by independent type refinement."""

from collections import Counter
from profiles import cycle, edge, histogram, profile, theta, union, valid


def jumps(n, row):
    """Add a periodic matching to a cycle. Zero leaves the site unmatched."""
    assert n % len(row) == 0
    g = cycle(n)
    for v in range(n):
        step = row[v % len(row)]
        if step:
            u = (v+step) % n
            assert (u + row[u % len(row)]) % n == v
            if u > v:
                edge(g, v, u)
    return g


def coxeter():
    g = [set() for _ in range(28)]
    for h in range(1, 4):
        for v in range(7):
            edge(g, v, 7*h+v)
            edge(g, 7*h+v, 7*h+(v+h) % 7)
    return g


def pieces():
    return {
        "N-G": cycle(9),
        "N-GS": jumps(24, (7, -7, 0)),
        "NP-G": jumps(28, (6, 0, 0, 0, 0, 0, -6)),
        "NQ-G": jumps(40, (14, 6, -14, -6)),
        "NQ-GS": jumps(36, (18, 7, -7)),
        "NPQ-G": jumps(30, (15, 10, -10)),
        "NPQ-GS": jumps(21, (7, -7, 0)),
        "PQ-G": jumps(25, (11, -11, 0, 6, -6)),
        "Q-G": coxeter(),
    }


def controls():
    return [cycle(7), cycle(8), theta(3, 4, 4), theta(4, 4, 4),
            theta(1, 6, 7), theta(2, 5, 6), jumps(24, (12, 7, -7)),
            jumps(35, (17, -6, 6, -17, 0, 0, 0)),
            jumps(28, (14, 0, 9, 0, -9, -6, 6)),
            jumps(32, (16, 9, -9, -6, 0, 6, -7, 7))]


def full(g, r, books):
    labels = [int(x == r) for x in range(len(g))]
    for book in books:
        sizes = Counter(labels)
        new = []
        for x, ns in enumerate(g):
            adj = Counter(labels[u] for u in ns)
            missed = frozenset(z for z in sizes if sizes[z] > adj[z]+int(z == labels[x]))
            row = (labels[x], frozenset(adj), missed)
            new.append(book.setdefault(row, len(book)))
        labels = new
    return frozenset(labels)


def compare(examples):
    checked = 0
    empty = []
    for iso in (0, 1, 2, 3, 6):
        if iso != 6:
            books = [{}, {}, {}, {}]
            forward, back = {}, {}
        empty = [set() for _ in range(iso)]
        for g in examples:
            assert valid(g)
            host = union(g, empty, cycle(47))
            for r in range(len(g)+iso):
                tag = profile(host, r)
                types = full(host, r, books)
                assert forward.setdefault(tag, types) == types
                assert back.setdefault(types, tag) == tag
                checked += 1
        print("isolates", iso, "supports", len(forward))
    print("marks", checked)
    return set(forward)


if __name__ == "__main__":
    p = pieces()
    for name, g in p.items():
        counts = histogram(g)
        assert 2*counts[name] > len(g)
        print(name, len(g), dict(sorted(counts.items())))
    tests = controls()
    for g in tests:
        print("control", len(g), dict(sorted(histogram(g).items())))
    assert {"PQ-GS", "Q-GS", "NP-GS"} <= compare(list(p.values()) + tests)
