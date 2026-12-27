"""Exact small controls for restriction.md, integral.md and scales.md."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def projection(m, j, length, k):
    """Check the truncated block density on all mixed patterns."""
    h = j * length
    low, high, terms = {}, {}, 0
    for row in product(range(m), repeat=h):
        values = [prod(F(1) if x == 0 else F(-1, m-1) for x in row[i:i+j])
                  for i in range(0, h, j)]
        trunc = sum((-1)**z * sum(prod(chunk) for chunk in combinations(values, z))
                    for z in range(k//j + 1))
        full = prod(1-v for v in values)
        assert full >= 0 and (full == 0) == any(v == 1 for v in values)
        low[row], high[row] = trunc, full-trunc
    norm = sum(x*x for x in low.values()) / len(low)
    assert norm == sum(F(comb(length, z), (m-1)**(j*z)) for z in range(k//j+1))
    # Orthogonality to every named pattern is stronger than block-count matching.
    for t in range(k+1):
        for indices in combinations(range(h), t):
            sums = defaultdict(F)
            for row, value in high.items():
                sums[tuple(row[i] for i in indices)] += value
            assert len(sums) == m**t and not any(sums.values())
            terms += len(sums)
    return terms


def flags():
    """Compare the posterior mark ratio and first-flag cost by enumeration."""
    alpha, zeta = F(1, 7), F(1, 5)
    rounds = 3
    p = alpha / rounds
    prior = [row for row in product((0, 1), repeat=4)
             if not (row[0] and row[1]) and not (row[1] and row[2]) and not row[3]]

    def v(value):
        return (1-zeta)*value + zeta/2

    def weights(w, j):
        return [prod(p*v(x) if time else 1-j*p*v(x) for time, x in zip(w, row))
                / len(prior) for row in prior]

    histories = defaultdict(lambda: [F(0), F(0), F(0)])
    count = 0
    for terminal in product(range(rounds+1), repeat=4):
        full = weights(terminal, rounds)
        first = {}
        for j in range(1, rounds+1):
            w = tuple(t if t <= j else 0 for t in terminal)
            prefix = weights(w, j)
            for i, t in enumerate(w):
                if t:
                    continue
                post = sum(weight*row[i] for row, weight in zip(prior, prefix)) / sum(prefix)
                if post < alpha and i not in first:
                    first[i] = (j, w)
                more = list(w)
                more[i] = j
                augmented = weights(more, j)
                ratio = sum(weight*p*v(row[i])/(1-j*p*v(row[i]))
                            for row, weight in zip(prior, prefix))
                assert ratio == sum(augmented)
                count += 1
        for i, key in first.items():
            totals = histories[i, key]
            totals[0] += sum(full)
            if not terminal[i]:
                totals[1] += sum(full)
                totals[2] += sum(weight*row[i] for row, weight in zip(prior, full))
    for total, unmarked, positive in histories.values():
        assert unmarked >= (1-2*alpha)*total and positive <= 2*alpha*unmarked
    return count, len(histories)


def covers():
    """Check all choices of the center or the leaves in five stars."""
    stars = [[(i, j) for j in range(1+2**i)] for i in range(5)]
    centers = [(i, -1) for i in range(5)]
    edges = [{center, leaf} for center, star in zip(centers, stars) for leaf in star]
    sizes = set()
    for choices in product((0, 1), repeat=len(stars)):
        cover = set()
        for use_leaves, center, star in zip(choices, centers, stars):
            cover.update(star if use_leaves else [center])
        assert all(edge & cover for edge in edges)
        for v in cover:
            assert any((edge & cover) == {v} for edge in edges)
        sizes.add(len(cover))
    assert sizes == set(range(5, 5+2**5))
    return len(sizes)


if __name__ == "__main__":
    cases = [(3, 2, 3, 3), (4, 2, 3, 4), (3, 3, 2, 5)]
    print("mixed pattern orthogonality tests", sum(projection(*args) for args in cases))
    print("posterior mark ratios, first-flag events", *flags())
    print("consecutive sizes of minimal covers", covers())
