"""A finite model of (12) and (13), with integer caps in place of density bounds."""

from itertools import combinations_with_replacement, permutations

M = 6
ROWS = range(1 << M)
FIRST = tuple(range(M))
W = (11, 4, 3, 2, 1, 1)
QUOTA = 12


def score(x, order, weights):
    return sum(v for j, v in zip(order, weights) if x & (1 << j))


def prefix(x, order, t):
    return sum((x >> j) & 1 for j in order[:t])


def sparse(x, order):
    return all(prefix(x, order, t) <= (1 if t < 4 else t // 2) for t in range(1, M + 1))


def dense(x, order):
    return all(prefix(x, order, t) >= t // 2 for t in range(4, M + 1))


def dominance():
    low = [x for x in ROWS if sparse(x, FIRST)]
    high = [x for x in ROWS if dense(x, FIRST) and x & 1]
    checked = 0
    for weights in combinations_with_replacement(range(3, -1, -1), M):
        for p in low:
            for n in high:
                assert score(p, FIRST, weights) <= score(n, FIRST, weights)
                checked += 1
    print("prefix comparisons", checked)


def switched():
    # FIRST is selected in advance. Its sparse witness is positions 0 and 3.
    # The second order can start with any position except the selected mark.
    assert sparse(9, FIRST) and score(9, FIRST, W) >= QUOTA
    observed_orders = switches = unprotected = 0
    for other in permutations(FIRST):
        lost = 1 << other[0]
        if lost == 1:
            continue
        here = 0
        negatives = [n for n in ROWS if dense(n, FIRST) and dense(n, other)]
        for p in ROWS:
            if p & 1 or not sparse(p, other) or score(p, other, W) < QUOTA:
                continue
            assert score(p, FIRST, W) < QUOTA
            for n in negatives:
                if p & ~n != lost:
                    continue
                assert score(n, other, W) < QUOTA
                if n & 1:
                    assert score(n, FIRST, W) >= QUOTA
                    switches += 1
                    here += 1
                else:
                    assert score(n, FIRST, W) < QUOTA
                    unprotected += 1
        observed_orders += bool(here)
    assert observed_orders == 600 and switches and unprotected
    print("different-first orders", observed_orders, "switches", switches,
          "failures without mark", unprotected)


if __name__ == "__main__":
    dominance()
    switched()
