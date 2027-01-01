"""Exact tests of the common threshold in half.md. No random draws."""

from fractions import Fraction as F
from itertools import product

# Scores are initialized in units of 1/(2m). Uniform threshold on [0,1/2]
# has the same law here as the m intervals cut out by that grid.
m = 12


def rounded(s, j):
    return m if s >= j else -m if s <= -j else 0


def test(x, scores):
    assert sum(scores) == m*x
    assert all(y == 0 or (x*y > 0 and abs(y) >= m) for y in scores)
    p = F(sum(y > 0 for y in scores), m)
    n = F(sum(y < 0 for y in scores), m)
    count = 0
    for i in range(max(0, x), min(2*m, x+2*m)+1):
        a = F(i, 2*m)
        assert p <= 2*a and n <= 2*(1-a)
        u = max(2*a-1, p)
        fraction = (u-p)/(1-p-n) if p+n < 1 else 0
        assert 0 <= fraction <= 1
        choice = [1 if y > 0 else 0 if y < 0 else fraction for y in scores]
        assert F(sum(choice), m) == u and 0 <= 2*a-u <= 1
        count += 1
    return count


def run():
    count = 0
    grid = range(-m, m+1)
    for s in grid:
        count += test(s-m, [rounded(s, j)-m for j in range(1, m+1)])
        for t in grid:
            count += test(-s-t, [-rounded(s, j)-rounded(t, j) for j in range(1, m+1)])
    # Opposite readings and edge coefficient zero. Independent thresholds
    # can force the nonzero endpoint, although the edge has zero budget.
    pos = F(sum(rounded(m//2, i)+rounded(-m//2, j) < 0
                for i, j in product(range(1, m+1), repeat=2)), m*m)
    assert pos == F(1, 4)
    print("Threshold, sign and coefficient cases:", count)
    print("Independent thresholds force the forbidden endpoint with probability", pos)


if __name__ == "__main__":
    run()
