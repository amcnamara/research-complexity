"""Exact projections of a weighted sum on an even parity sample.
Check the orders used by each degree and a failure beyond independence.
"""
from collections import Counter
from itertools import combinations


def subsets(s):
    for j in range(len(s)+1):
        for t in combinations(s, j):
            yield frozenset(t)


def check():
    n = 10
    states = list(range(1 << n))
    even = [x for x in states if x.bit_count() % 2 == 0]
    # Four triples jointly see the complete parity. One index occurs three times.
    kernels = [(frozenset(s), j) for j, s in enumerate(
        [(0, 1, 2), (0, 3, 4), (0, 5, 6), (7, 8, 9), (1, 3, 5, 7), (0, 4), (3,)], 1)]

    def mask(s):
        return sum(1 << j for j in s)

    def value(x, s, j):
        if j == 5:
            # Signed correction supported on an extra membership.
            return -2*int((x & mask(s)) == mask(s))
        return j*int((x & mask(s)) == mask(s))

    raw = [sum(value(x, s, j) for s, j in kernels) for x in states]
    scaled = [v * (1 << n) for v in raw]
    averages = {}
    for s, j in kernels:
        for t in subsets(s):
            w = Counter()
            for x in states:
                w[x & mask(t)] += value(x, s, j)
            averages[j, t] = [w[x & mask(t)] * (1 << len(t)) for x in states]
    by_size = [[0]*len(states) for _ in range(5)]
    parts = []
    for s, j in kernels:
        for u in subsets(s):
            col = [sum((-1)**(len(u)-len(t))*averages[j, t][x] for t in subsets(u))
                   for x in states]
            for x in states:
                for i in u:
                    assert col[x] + col[x ^ (1 << i)] == 0
                by_size[len(u)][x] += col[x]
            if u:
                parts.append((u, col))
    assert list(map(sum, zip(*by_size))) == scaled
    assert set(by_size[0]) == {sum(raw)}
    singletons = 0
    for s, a in parts:
        for t, b in parts:
            if s ^ t:
                assert sum(x*y for x, y in zip(a, b)) == 0
                singletons += 1

    def same(col, t):
        return sum(v**t for v in col) == 2*sum(col[x]**t for x in even)

    P = 3
    orders = []
    for j in range(1, 5):
        order = 2*((P+j-1)//j)
        assert 2*P <= j*order <= n-1
        assert same(by_size[j], order)
        orders.append(order)
    assert not same(by_size[3], 4)
    assert not same([v-sum(raw) for v in scaled], 6)
    print("states, sample, nonempty projections, cancellations", len(states), len(even),
          len(parts), singletons)
    print("orders with matching moments", orders, "higher-order mismatches", 2)


if __name__ == "__main__":
    check()
