"""Finite regression tests for the mutual-edge proof. No instance input."""

from collections import Counter
from itertools import product


def inspect_pair(S, P):
    """Compute edges directly and compare the two composition tests."""
    n = len(S)
    assert n == len(P) and n in (2, 4, 8)
    V = range(n)
    red = set(range(n // 2, n))
    blue = set(V) - red
    edges = {(u, v) for u in V for v in V if S[u] == v and P[v] == u}
    heads = {v for _, v in edges}
    tails = {u for u, _ in edges}
    assert len(heads) == len(tails) == len(edges)
    assert heads == {v for v in V if S[P[v]] == v}
    assert tails == {u for u in V if P[S[u]] == u}
    sinks, sources = heads - tails, tails - heads
    endpoints = sinks | sources
    assert len(sinks) == len(sources)
    into = sum(u in blue and v in red for u, v in edges)
    out = sum(u in red and v in blue for u, v in edges)
    cut = into - out
    assert cut == len(red & sinks) - len(red & sources)
    assert len(red & endpoints) == cut + 2 * len(red & sources)

    tests = (P[0] == 0, S[0] != 0, P[S[0]] == 0)
    others = endpoints - {0}
    colours = {int(v in red) for v in others}
    for b in (0, 1):
        if colours <= {b}:  # also test vacuous agreement at invalid origins
            assert cut == b * (int(0 in tails) - int(0 in heads))
    if all(tests):
        assert 0 in sources and len(others) % 2 == 1
        if len(colours) == 1:
            assert cut in colours and len(red & endpoints) % 2 == cut
    # The two witness languages reject invalid sources.
    witnesses = frozenset(colours) if all(tests) else frozenset()
    return edges, tests, (into, out), witnesses


def exhaust():
    for n in (2, 4):
        maps = list(product(range(n), repeat=n))
        counts = Counter()
        for S, P in product(maps, repeat=2):
            _, _, _, witnesses = inspect_pair(S, P)
            counts[tuple(sorted(witnesses))] += 1
        assert sum(counts.values()) == n ** (2 * n)
        assert sum(counts.values()) - counts[()] == (n - 1) * n ** (2 * n - 3)
        print(n, "vertices, invalid / blue / red / mixed:",
              *(counts[key] for key in ((), (0,), (1,), (0, 1))))


def examples():
    # Entries are images in vertex order, with first bit most significant.
    lost = [
        ((1, 0), (1, 0), {(0, 1), (1, 0)}),
        ((0, 1), (0, 1), {(0, 0), (1, 1)}),
        ((1, 1), (0, 1), {(1, 1)}),
        ((3, 3, 0, 0), (2, 2, 0, 0), {(2, 0), (0, 3)}),
        ((0, 0, 3, 3), (0, 0, 2, 2), {(0, 0), (2, 3)}),
        ((3, 3, 3, 3), (0, 0, 2, 2), {(2, 3)}),
    ]
    for j, (S, P, expected) in enumerate(lost):
        edges, tests, crossing, witnesses = inspect_pair(S, P)
        assert tests == tuple(i != j % 3 for i in range(3))
        assert edges == expected and crossing[0] == crossing[1] and not witnesses
    # A graph source may still fail syntactic normalization.
    assert inspect_pair((1, 1), (1, 0)) == ({(0, 1)}, (False, True, True), (1, 0), set())
    for S, P, expected, crossing, colours in [
        ((1, 1, 3, 3), (0, 0, 2, 2), {(0, 1), (2, 3)}, (0, 0), {0, 1}),
        ((2, 3, 2, 3), (0, 1, 0, 1), {(0, 2), (1, 3)}, (2, 0), {0, 1}),
        ((2, 3, 2, 1), (0, 3, 0, 1), {(0, 2), (1, 3), (3, 1)}, (2, 1), {1}),
        ((5,) * 4 + (7,) * 4, (0, 0, 4, 4) * 2, {(0, 5), (4, 7)}, (1, 0), {1}),
        ((2, 6) * 4, (0,) * 4 + (1,) * 4, {(0, 2), (1, 6)}, (1, 0), {0, 1}),
        ((6,) * 8, (0,) * 8, {(0, 6)}, (1, 0), {1}),
        ((1, 1, 4, 3, 2, 5, 6, 7), (0, 0, 4, 3, 2, 5, 6, 7),
         {(0, 1), (2, 4), (4, 2), (3, 3), (5, 5), (6, 6), (7, 7)}, (1, 1), {0}),
    ]:
        assert inspect_pair(S, P) == (expected, (True,) * 3, crossing, colours)
    print("14 labelled cases passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    exhaust()
    examples()
