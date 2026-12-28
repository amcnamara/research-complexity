"""Degree-free majority patterns at marks with a lateral edge."""
from collections import Counter

from tiles import layers


def pattern(g, r):
    a, b, c = layers(g, r)
    if (len(a) < 2 or not any(g[x] & c for x in c)
            or any((g[x] & a) or not (g[x] & b) or b <= g[x] for x in a)
            or any(a <= g[x] or not (g[x] - a) for x in b)
            or any(b <= g[x] | {x} for x in b)
            or any(b <= g[x] for x in c)):
        return None
    flags = {'B' if not (g[x] & c) else 'C' if not (g[x] & b) else 'M'
             for x in b}
    return ''.join(sorted(flags)) + ('+' if any(g[x] <= b for x in c) else '-')


def edges(n, edge_list):
    g = [set() for _ in range(n)]
    for x, y in edge_list:
        assert 0 <= x < n and 0 <= y < n and x != y and x not in g[y]
        g[x].add(y)
        g[y].add(x)
    assert all(1 <= len(a) <= 3 for a in g)
    return g


def edgelist(g):
    return [(i, j) for i, a in enumerate(g) for j in sorted(a) if i < j]


def fano():
    return edges(14, [(i, (i+j)%7+7) for i in range(7) for j in (0, 1, 3)])


def subdivide(g, e):
    x, y = e
    n = len(g)
    return edges(n+1, [a for a in edgelist(g) if a != e]+[(x,n), (y,n)])


def petersen(n, k):
    return edges(2*n, [(i, (i+1)%n) for i in range(n)] +
                 [(i, i+n) for i in range(n)] +
                 [(i+n, (i+k)%n+n) for i in range(n)])


def counts(g):
    return Counter(pattern(g, r) for r in range(len(g)))

def ring(n, *chords):
    return edges(n, [(i, (i+1)%n) for i in range(n)]+list(chords))


def examples():
    return {
        "C-": ring(7),
        "C+": subdivide(fano(), (0, 7)),
        "CM-": petersen(5, 1),
        "CM+": ring(12, (1, 5), (2, 8), (3, 9), (4, 10), (7, 11)),
        "BCM-": ring(14, (0, 3), (1, 5), (2, 7), (4, 12), (6, 10), (8, 11), (9, 13)),
        "BCM+": ring(12, (1, 9), (2, 5), (3, 11), (4, 8), (6, 10)),
        "BM-": ring(12, (0, 4), (1, 6), (2, 8), (3, 10), (5, 9), (7, 11)),
        "M-": petersen(10, 2),
    }


if __name__ == '__main__':
    for label, g in examples().items():
        n = counts(g)[label]
        print(label, n, len(g))
        assert 2*n > len(g)
