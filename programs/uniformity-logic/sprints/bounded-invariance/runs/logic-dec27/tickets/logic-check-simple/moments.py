"""Finite controls on labelled simple graphs and actual ordered permutations."""
from itertools import combinations, permutations
from math import comb, factorial


def graph(n, edges):
    g = [set() for _ in range(n)]
    for x, y in edges:
        g[x].add(y)
        g[y].add(x)
    return g


def check(g, words):
    n = len(g)
    # Bits for three separate tests. A proper nonempty neighbor set,
    # membership in a triangle, and the small-size behavior of the transfer.
    assert n < 30  # even zero stored bits need 27 structural slots and three data
    enabled = sum(not s for s in g) == 1 and any(g)
    values = [
        int(0 < len(s) < n - 1)
        + 2 * any(g[v] & s for v in s)
        + 4 * int(enabled and bool(s))
        for s in g
    ]
    # Direct traversal pairs. Include ties, the diagonal and both orientations.
    totals = [0] * 8
    evaluations = [values[w[0]] for w in words]
    for x in evaluations:
        for y in evaluations:
            totals[x ^ y] += 1
    counts = []
    for bit in (1, 2, 4):
        direct = sum(count for xor, count in enumerate(totals) if bit & xor)
        b = sum(bool(v & bit) for v in values)
        assert direct == 2 * b * (n - b) * factorial(n - 1)**2
        assert bool(direct) == (0 < b < n)
        counts.append(direct)
    assert bool(counts[2]) == enabled
    return counts


def exhaust(n):
    pairs = list(combinations(range(n), 2))
    words = list(permutations(range(n)))
    support = [0] * 3
    ordered = [0] * 3
    for bits in range(1 << len(pairs)):
        g = graph(n, (e for k, e in enumerate(pairs) if bits >> k & 1))
        for i, count in enumerate(check(g, words)):
            ordered[i] += count
            support[i] += bool(count)
    if n == 1:
        assert support == ordered == [0, 0, 0]
    else:
        # A specified vertex is proper, or two specified different ones
        # are both proper. Condition on the one shared edge for the latter.
        a = (2**(n - 1) - 2) * 2**comb(n - 1, 2)
        b = 2 * (2**(n - 2) - 1)**2 * 2**comb(n - 2, 2)
        assert ordered[0] == 2 * factorial(n - 1)**2 * n * (n - 1) * (a - b)
        u = n * sum((-1)**k * comb(n - 1, k) * 2**comb(n - 1 - k, 2)
                    for k in range(n))
        assert support[2] == u
        assert ordered[2] == 2 * factorial(n - 1)**2 * (n - 1) * u
    print(n, "graphs", 1 << len(pairs), "support", support, "ordered", ordered)


def six():
    words = list(permutations(range(6)))
    triangle = [(0, 1), (1, 2), (2, 0)]
    rigid = graph(6, triangle + [(0, 3), (1, 4), (4, 5)])
    assert sum(all({p[v] for v in s} == rigid[p[i]] for i, s in enumerate(rigid))
               for p in words) == 1
    assert check(rigid, words) == [0, 259200, 0]
    twins = graph(6, triangle + [(3, 4)])
    assert twins[3] == {4} and twins[4] == {3} and not twins[5]
    assert check(twins, words) == [144000, 259200, 144000]
    assert check(graph(6, [(0, i) for i in range(1, 6)]), words) == [144000, 0, 0]
    print("six vertices: rigid, disconnected and star checks passed")


if __name__ == "__main__":
    for size in range(1, 6):
        exhaust(size)
    six()
