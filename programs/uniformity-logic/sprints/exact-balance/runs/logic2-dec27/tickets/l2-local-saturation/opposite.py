"""The adverse sign at a strict neighbourhood inclusion."""

from collections import Counter
from itertools import combinations

from blocks import cycle, edge, layers, witnesses
from torus import torus


def votes(g):
    return {r for r in range(len(g))
            if all(len(g[v]) > 1 for v in g[r])
            and any(g[t] < g[r] for t in layers(g, r, 2)[2])
            and witnesses(g, r)}


def pay(g):
    winners = votes(g)
    leaves, pairs = {}, {}
    for r in winners:
        second = layers(g, r, 2)[2]
        found = [v for v in second if len(g[v]) == 1]
        if found:
            parent = next(iter(g[min(found)]))
            leaves.setdefault(parent, []).append(r)
        else:
            v = min(x for x in second if g[x] < g[r])
            pairs.setdefault(v, []).append(r)
    paid = []
    for p, clients in leaves.items():
        assert len(clients) <= 2
        paid.extend([p, min(x for x in g[p] if len(g[x]) == 1)])
    for z, clients in pairs.items():
        assert len(clients) <= 2
        paid.append(z)
        if len(clients) == 2:
            p, q = sorted(g[z])
            assert p not in winners and q not in winners
            paid.append(p)
    assert not set(paid) & winners and len(set(paid)) == len(paid) >= len(winners)
    return len(winners), sum(map(len, pairs.values())), sum(len(v)==2 for v in pairs.values())


def pieces(odd):
    g = cycle(8)
    for i in range(4):
        y = len(g)
        g.extend([set(), set()])
        edge(g, i, y)
        edge(g, i+4, y)
        edge(g, y, y+1)
    if odd:
        for x, y in [(7, 0), (0, 1), (1, 2)]:
            g[x].remove(y)
            g[y].remove(x)
        g.extend([set(), set()])
        for x in (0, 1):
            edge(g, x, 16)
            edge(g, x, 17)
        edge(g, 2, 16)
    return g


def main():
    for odd in (False, True):
        g = pieces(odd)
        assert votes(g) == set(range(8)) | ({16} if odd else set())
        assert pay(g)[0] * 2 == len(g)
        if odd:
            for r, i in zip([*range(8), 16], (1, 0, 0, 1, 2, 3, 0, 1, 3)):
                assert 9+2*i in witnesses(g, r)
        else:
            for r in range(8):
                assert 9+2*((r+2) % 4) in witnesses(g, r)
    # Both upper clients dominate site zero. Their distant leaves are private.
    g = [set() for _ in range(13)]
    for x in (0, 1, 2):
        for y in (3, 4):
            edge(g, x, y)
    for x, start in [(1, 5), (2, 9)]:
        for y in range(start, start+4):
            edge(g, x, y)
            x = y
    assert pay(g)[2] == 1
    for m in (10, 12, 18):
        g, faces = torus(m)
        for i, f in enumerate(faces):
            if sum(divmod(i, m)) % 2 == 0:
                g.append(set())
                edge(g, f[1], len(g)-1)
        result = pay(g)
        assert result[0] == m*m
        print("torus", m, "successes", result[0], "order", len(g))
    counts = Counter()
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            g = [set() for _ in range(n)]
            for i, (a, b) in enumerate(pairs):
                if mask & (1 << i):
                    edge(g, a, b)
            if max(map(len, g)) <= 3:
                counts[n] += 1
                pay(g)
    print("labelled graphs checked", sum(counts.values()))


if __name__ == "__main__":
    main()
