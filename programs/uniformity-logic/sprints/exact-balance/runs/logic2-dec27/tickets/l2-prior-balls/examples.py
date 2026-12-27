"""Small witnesses distinguishing the statements compared in counts.md.

Only the Python standard library is used. These tests do not run or verify
the replacement construction or the graphing argument.
"""

from collections import Counter
from itertools import combinations


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for i, j in edges:
        assert 0 <= i < n and 0 <= j < n and i != j and j not in adj[i]
        adj[i].add(j)
        adj[j].add(i)
    assert max(map(len, adj)) <= 3
    return adj


def ball(g, v):
    inner = {v} | g[v]
    return inner.union(*(g[w] for w in g[v]))


def cycle_count(g, k):
    def through(seq):
        if len(seq) == k:
            return int(seq[0] in g[seq[-1]])
        return sum(through(seq + [u]) for u in g[seq[-1]] if u not in seq)

    walks = sum(through([v]) for v in range(len(g)))
    assert walks % (2 * k) == 0
    return walks // (2 * k)


def cubic(g):
    assert all(len(row) == 3 for row in g)
    sizes = {len(ball(g, v)) for v in range(len(g))}
    fringe = []
    for v in range(len(g)):
        outer = ball(g, v) - g[v] - {v}
        fringe.append(sum(len(g[w] & outer) for w in outer) // 2)
    counts = tuple(cycle_count(g, k) for k in (3, 4, 5))
    assert sizes == {10} and counts[:2] == (0, 0)
    assert len(set(fringe)) == 1
    return counts, fringe[0]


def paths(n):
    # A rooted interval is determined by its two side lengths up to reversal.
    # Pair each with the true degree of the vertex at its visible end.
    g = graph(n, ((i, i + 1) for i in range(n - 1)))
    for i in range(n):
        a, b = min(ball(g, i)), max(ball(g, i))
        yield tuple(sorted(((i - a, len(g[a])), (b - i, len(g[b])))))


def main():
    # Petersen graph via disjoint 2-sets.
    pairs = list(map(set, combinations(range(5), 2)))
    p = graph(10, ((i, j) for i, j in combinations(range(10), 2)
                   if pairs[i].isdisjoint(pairs[j])))
    # Heawood graph via seven translates of a three-point line.
    h = graph(14, ((i, 7 + (i + a) % 7) for i in range(7) for a in (0, 1, 3)))
    cp, fp = cubic(p)
    ch, fh = cubic(h)
    assert (cp, fp) == ((0, 0, 12), 6)
    assert (ch, fh) == ((0, 0, 0), 0)
    assert 7 * len(p) == 5 * len(h) == 70
    print("Seven Petersen and five Heawood copies at order 70")
    print("  (triangles, squares, pentagons), frontier edges per root")
    print(" ", tuple(7 * c for c in cp), fp)
    print(" ", tuple(5 * c for c in ch), fh)

    x = Counter(paths(5)) + Counter(paths(7))
    y = Counter(paths(6)) + Counter(paths(6))
    plain = lambda t: tuple(sorted(length for length, degree in t))
    assert Counter(map(plain, x.elements())) == Counter(map(plain, y.elements()))
    key = ((2, 1), (2, 1))
    assert (x[key], y[key]) == (1, 0)
    print("Same plain two-ball counts on 12 path vertices")
    print("  centres seeing two leaves at distance two:", x[key], y[key])


if __name__ == "__main__":
    main()
