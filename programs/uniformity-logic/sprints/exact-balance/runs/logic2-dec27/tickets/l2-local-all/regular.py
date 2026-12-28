"""Cubic pieces and the one-site cap. No catalogue is required."""

from profiles import cycle, edge, histogram, union, valid
from pieces import compare, coxeter, jumps


def petersen(n, k):
    assert n >= 7 and 0 < 2*k < n
    g = union(cycle(n), [set() for _ in range(n)])
    for v in range(n):
        edge(g, v, v+n)
        edge(g, v+n, (v+k) % n+n)
    return g


def cap():
    g = union(petersen(21, 8), [set()])
    g[0].remove(1)
    g[1].remove(0)
    edge(g, 0, 42)
    edge(g, 1, 42)
    return g


def cubic():
    return [
        ("N-G", petersen(21, 8)),
        ("N-G", petersen(22, 6)),
        ("N-GS", petersen(18, 5)),
        ("NQ-G", petersen(16, 6)),
        ("NQ-GS", jumps(36, (18, 7, -7))),
        ("NPQ-G", petersen(15, 4)),
        ("NPQ-GS", petersen(13, 5)),
        ("PQ-G", petersen(17, 4)),
        ("Q-G", coxeter()),
    ]


if __name__ == "__main__":
    examples = cubic()
    for name, g in examples:
        h = histogram(g)
        assert valid(g, cubic=True)
        assert 2*h[name] > len(g)
        print(name, len(g), dict(sorted(h.items())))
    g = cap()
    assert histogram(g) == {"N-G": 43} and valid(g)
    assert [i for i, ns in enumerate(g) if len(ns) == 2] == [42]
    paired = union(g, g)
    edge(paired, 42, 85)
    assert valid(paired, cubic=True)
    print("paired caps", dict(histogram(paired)))
    compare([h for _, h in examples] + [g, paired])
