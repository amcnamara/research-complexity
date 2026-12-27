"""Independent size and order tests for exact cubic inputs."""
from itertools import combinations, permutations, product
from math import isqrt
from cubic import cost, cubic


def graph(n, edges):
    g = [set() for _ in range(n)]
    for i, j in edges:
        g[i].add(j)
        g[j].add(i)
    return g


def guard(g):
    # Literal relation tests, including rejection of directed and looped input.
    return bool(g) and all(x not in row and len(row) == 3 and
                           all(x in g[y] for y in row) for x, row in enumerate(g))


def lfp(order, yes):
    a = [v for v in order if v in yes]
    b = [v for v in order if v not in yes]
    if not a or not b:
        return False
    sa = dict(zip(a, a[1:]))
    sb = dict(zip(b, b[1:]))
    reach = {(a[0], b[0])}
    while True:
        more = {(sa[x], sb[y]) for x, y in reach if x in sa and y in sb}
        if more <= reach:
            return (a[-1], b[-1]) in reach and order[0] in yes
        reach |= more


def reverse():
    directed = small = graphs = 0
    for n in (1, 2, 3, 4):
        for mask in range(1 << (n*n)):
            g = [{y for y in range(n) if mask >> (n*x+y) & 1} for x in range(n)]
            assert guard(g) == (n == 4 and all(s == set(range(4))-{x} for x, s in enumerate(g)))
            directed += 1
    assert not guard([])
    for n in range(1, 7):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            g = graph(n, [e for i, e in enumerate(edges) if mask >> i & 1])
            small += 1
            if guard(g):
                assert cubic(g)
                graphs += 1
            else:
                assert any(len(s) != 3 for s in g)
    assert graphs == 71
    print("positive directed tables", directed, "simple graphs", small, "cubic", graphs)
    # After the guard, all remaining observations factor through the unary set.
    count = 0
    for n in range(1, 7):
        for mask in range(1 << n):
            yes = {i for i in range(n) if mask >> i & 1}
            results = set()
            for order in permutations(range(n)):
                val = lfp(order, yes)
                assert val == (2*len(yes) == n and order[0] in yes)
                results.add(val)
                count += 1
            assert (len(results) == 2) == (2*len(yes) == n)
    print("rank comparisons", count)


def connected(g):
    seen = {0}
    while not all(g[x] <= seen for x in seen):
        seen |= set().union(*(g[x] for x in seen))
    return len(seen) == len(g)


def example():
    prism = [(j, (j+1) % 6) for j in range(6)]
    clear = graph(12, prism+[(i+6, j+6) for i, j in prism]+[(j, j+6) for j in range(6)])
    tri = list(combinations(range(3), 2))
    edges = tri+[(i+3, j+3) for i, j in tri]+[(1, 4), (2, 5)]
    edges += [(i, j) for i in range(6, 9) for j in range(9, 12) if (i, j) != (6, 9)]
    half = graph(12, edges+[(0, 6), (3, 9)])
    for g, count in [(clear, 0), (half, 6)]:
        assert guard(g) and connected(g)
        yes = {x for x, row in enumerate(g) if any(g[v] & row for v in row)}
        assert len(yes) == count
        orders = [tuple(range(i, 12))+tuple(range(i)) for i in range(12)]
        assert len({lfp(p, yes) for p in orders}) == 1+count//6
    print("connected cubic graphs at size 12, counts 0 and 6")


def horizons():
    checks = 0
    for q in (1, 2, 11, 1137):
        for d in (1, 2, 4, 10):
            times = [2*j+3+(j+2)**d for j in range(1, 9)]
            sizes = [cost(q)*(t+1)**2 for t in times]
            assert all(x < y for x, y in zip(sizes, sizes[1:]))
            for mask in range(256):
                selected = [n for j, n in enumerate(sizes) if mask >> j & 1]
                sums = {sum(xs) for length in (1, 2, 3) for xs in product(selected, repeat=length)}
                for j, n in enumerate([0]+sizes):
                    for threshold in range(max(0, n-1), n+2):
                        prefix = j-int(threshold < n)
                        expected = bool(mask & ((1 << prefix)-1))
                        assert any(s <= threshold for s in sums) == expected
                        checks += 1
                for s in selected:
                    assert 2*s in sums
                    units = 2*s//cost(q)
                    assert isqrt(units)**2 != units
    print("inclusive comparisons including sums", checks)


if __name__ == "__main__":
    reverse()
    example()
    horizons()
