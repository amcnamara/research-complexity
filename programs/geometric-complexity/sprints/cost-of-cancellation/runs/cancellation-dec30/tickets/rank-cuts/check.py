"""Exact tests for the split-price prefix construction. Standard library only."""
from itertools import permutations, product
from math import factorial, prod


def prefixes(row):
    for length in range(len(row) + 1):
        yield row[:length]


def winning_score():
    # Two selectors with different allowed sets. Duplicate selector copies
    # model the identification of multiple tails. Third payload is shared.
    allowed = ((0, 1, 2), (1, 2, 3))
    m = 4
    p = m * m + 1
    penalty = p + 2 * sum(map(len, allowed))
    trials = ties = 0
    # Bits in order: primary selectors, second selectors, an extra copy
    # of selector zero, primary payloads and their copies.
    for order in product(*(permutations(row) for row in allowed)):
        for bits in product(range(2), repeat=5 + 2 * m):
            y, yy, extra = bits[:2], bits[2:4], bits[4]
            x, xx = bits[5:5 + m], bits[5 + m:]
            bad = (y[0] - extra) ** 2
            bad += sum((a - b) ** 2 for a, b in zip(y + x, yy + xx))
            # Four times (3) and the offsets. Keep the dropped constant here.
            score = 4 * (sum(x) ** 2 - p * (sum(y) - 1) ** 2 - penalty * bad)
            for i, row in enumerate(order):
                for j in range(m):
                    if j not in row:
                        score -= 4 * p * y[i] * x[j]
                        continue
                    left = yy[i] * xx[j]
                    right = (extra if (i, j) == (0, 1) else y[i]) * x[j]
                    offset = (5 * i + 3 * j) % 7 - 3
                    score += offset * (left - right)
                    score -= 4 * (2 * row.index(j) + 1) * right
            win = not bad and sum(y) == 1 and any(
                set(j for j in range(m) if x[j]) == set(prefix)
                for prefix in prefixes(order[y.index(1)])
            )
            assert score <= 0 and (score == 0) == win
            ties += win
            trials += 1
    assert ties == 36 * 8
    return trials, ties


def value(order, z):
    return max(sum(z[i, j] for j in prefix)
               for i, row in enumerate(order) for prefix in prefixes(row))


def extraction(widths):
    # Local column names suffice for the directions on cells.
    orders = list(product(*(tuple(p + (d - 1,) for p in permutations(range(d - 1)))
                            for d in widths)))
    assert len(orders) == prod(factorial(d - 1) for d in widths)
    trials = 0
    for pi in orders:
        positions = {(i, j): r for i, row in enumerate(pi)
                     for r, j in enumerate(row[:-1])}
        totals = dict.fromkeys(orders, 0)
        for signs in product((-1, 1), repeat=len(positions)):
            z = {cell: s * 2**r for (cell, r), s in zip(positions.items(), signs)}
            for i, row in enumerate(pi):
                z[i, row[-1]] = -sum(z[i, j] for j in row[:-1])
            bonus = z.copy()
            bonus[0, pi[0][-1]] += 1
            for sigma in orders:
                positive_record = False
                for i, row in enumerate(sigma):
                    largest = -1
                    for j in row[:-1]:
                        if positions[i, j] > largest:
                            largest = positions[i, j]
                            positive_record |= z[i, j] > 0
                diff = value(sigma, bonus) - value(sigma, z)
                assert diff == (not positive_record)
                totals[sigma] += (-1) ** signs.count(1) * diff
                trials += 1
        assert all(v == (pi == sigma) for sigma, v in totals.items())
    return len(orders), trials


if __name__ == "__main__":
    print("score checks and ties", winning_score())
    for shape in ((1,), (3,), (5,), (1, 3, 4), (3, 3, 3)):
        print("widths, columns and sign tests", shape, extraction(shape))
