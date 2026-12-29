"""Exact finite controls for the two directed test matrices and the rank product."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def rational_rank(rows):
    pivots = {}
    for source in rows:
        row = list(map(Fraction, source))
        for j, value in enumerate(row):
            if not value:
                continue
            if j not in pivots:
                pivots[j] = [x / value for x in row]
                break
            for i in range(j, len(row)):
                row[i] -= value * pivots[j][i]
    return len(pivots)


def addresses():
    d, m = 3, 3
    donors = list(product(range(m), repeat=d))
    selected = [sum(1 << (i * m + x) for i, x in enumerate(word)) for word in donors]
    universe = (1 << (d * m)) - 1
    # The left selected omissions and all suppliers are from the row.
    # The right selected omissions are from the column.
    def high(a, b):
        left = universe ^ a
        right = universe ^ b
        return (a | left) == universe and (a | right) == universe

    matrix = [[high(a, b) for b in selected] for a in selected]
    rank = rational_rank(matrix)
    assert rank == len(donors)
    print("address rows and rank", len(donors), rank)


def orthogonality():
    p, block = 2, 2
    n = 4 * p
    family = [1 + sum(1 << i for i in choice)
              for choice in combinations(range(1, n), 2 * p - 1)]
    blocks = range(0, n, block)
    mask = (1 << block) - 1
    edges = {(i, j) for i in blocks for j in range(1 << block)}
    hot = {x: {(i, (x >> i) & mask) for i in blocks} for x in family}
    inner, passing = [], []
    for x in family:
        signed_row, gate_row = [], []
        for y in family:
            # At F minus E the right (blue) endpoint is pinned to zero.
            # At E minus F it is doubled. Keep common ones as well.
            right = ((hot[x] | hot[y]) - (hot[x] - hot[y])) & edges
            assert right == hot[y]
            positive = negative = 0
            for i in range(n):
                yes = any(b == i - i % block and (value >> (i % block)) & 1
                          for b, value in right)
                no = any(b == i - i % block and not ((value >> (i % block)) & 1)
                         for b, value in right)
                assert yes != no and yes == bool(y >> i & 1)
                if (x >> i) & 1:
                    positive += yes
                    negative += no
            high = positive > p or negative > p
            score = sum((1 if x >> i & 1 else -1) * (1 if y >> i & 1 else -1)
                        for i in range(n))
            assert score == 4 * (positive - p)
            assert high == bool(score)
            assert x != y or high
            if x != y and high:
                assert prod(positive - t for t in range(1, p)) % p == 0
            signed_row.append(score)
            gate_row.append(high)
        inner.append(signed_row)
        passing.append(gate_row)
    fit = rational_rank(inner)
    assert fit <= n
    bad = sum(not v for row in passing for v in row)
    assert bad
    print("threshold rows, failed entries, signed witness rank, Boolean rank",
          len(family), bad, fit, rational_rank(passing))


def kill_even():
    for k in range(1, 6):
        sets = list(map(set, combinations(range(8), k)))
        for x, y in product(sets, repeat=2):
            distance = len(x - y)
            value = int(distance % 2 == 0)
            value *= prod(distance - 2 * i for i in range(1, k // 2 + 1))
            assert bool(value) == (x == y)
        assert len(sets) == comb(8, k)
    print("diagonal product checks", sum(comb(8, k) ** 2 for k in range(1, 6)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    addresses()
    orthogonality()
    kill_even()
