"""Large connected examples and same-order component replacements."""
from collections import Counter
from itertools import combinations, product

from projection import components, graph, pairs, project
from checks import lift, paired, record, strip


def combine(gs):
    edges, size = [], 0
    for g in gs:
        edges.extend((size+x, size+y) for x, y in pairs(g))
        size += len(g)
    return graph(size, edges)


def cubic_grid(side):
    def site(i, j, k):
        return 4*((i % side)*side + j % side) + k

    edges = []
    for i, j in product(range(side), repeat=2):
        edges.extend((site(i, j, k), site(i, j, (k+1) % 4)) for k in range(4))
        edges.append((site(i, j, 0), site(i+1, j, 2)))
        edges.append((site(i, j, 1), site(i, j+1, 3)))
    return graph(4*side**2, edges)


def score(g):
    # Check the full record, including universality of the underlying two-ball.
    yes = 0
    for r in range(len(g)):
        ball, rows = record(g, r)
        assert len(ball) == 10 and sum(len(g[y] & ball) for y in ball) == 18
        assert all(len(g[y]) == 3 for y in ball)
        common = (False, False, True, True, True)
        special = (False, False, True, True, False)
        assert rows in ({common}, {common, special})
        yes += special in rows
    return yes


def replace(g, small, expected):
    n = len(g)
    assert n == len(small) and score(g) == score(small) == expected
    assert max(map(len, components(range(n), g))) == n
    bound = max(map(len, components(range(n), small)))
    print(f"order {n}, saturated {expected}, max component {n} to {bound}")


def long_chains():
    for m in (14, 85, 401):
        q, tail = divmod(m, 7)
        old = strip(m, True, (2, 0, 1))
        small = combine([strip(7, True)]*(q-1)+[strip(7+tail, True)])
        replace(old, small, m)
        log = Counter()
        tr = project(old, log)
        assert log["circuit cuts"] > 0 and score(lift(old, tr)) == 3*m


def wide():
    complete = graph(4, combinations(range(4), 2))
    biclique = graph(6, product(range(3), range(3, 6)))
    for side in (3, 4, 10, 18):
        sites = cubic_grid(side)
        h = len(sites)
        old = paired(0, sites)
        blocks = [biclique]*(h//6) if h % 6 == 0 else [complete]*(h//4)
        small = combine(paired(i, base) for i, base in enumerate(blocks))
        replace(old, small, 2*h)
        tr = project(old, Counter())
        assert score(lift(old, tr)) == 6*h


if __name__ == "__main__":
    long_chains()
    wide()
