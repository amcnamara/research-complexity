"""Exact gap polynomials in successive differences, with direct rank checks."""

from collections import defaultdict
from itertools import combinations, product
from math import comb, factorial


def split(prev, i, width):
    """Divide the adjacent substitution difference, retaining powers < width."""
    out = defaultdict(int)
    for alpha, c in prev.items():
        a = alpha[i-1]
        for j in range(1, min(a, width)+1):
            key = alpha[:i-1] + (a-j, j-1) + alpha[i:]
            out[key] += c * comb(a, j)
        if i < len(alpha):
            b = alpha[i]
            for j in range(1, min(b, width)+1):
                key = alpha[:i] + (j-1, b-j) + alpha[i+1:]
                out[key] -= c * comb(b, j)
    return {key: val for key, val in out.items() if val}


def step(prev, t, width, m):
    slices = [split(prev, i, width) for i in range(1, t+1)]
    cur = {}
    for alpha in set().union(*slices):
        values = {terms.get(alpha, 0) for i, terms in enumerate(slices, 1)
                  if alpha[i] < width}
        assert len(values) == 1 and alpha[0] >= width and sum(alpha) == m-t
        cur[alpha] = values.pop()
    return cur


def ordinary(cur):
    """Substitute y_i = z_i - z_(i-1) and convert gap exponents to ranks."""
    totals = defaultdict(int)
    for alpha, c in cur.items():
        for moves in product(*(range(a+1) for a in alpha[1:])):
            exps = list(alpha)
            weight = c
            for i, j in enumerate(moves, 1):
                exps[i] -= j
                exps[i-1] += j
                weight *= (-1)**j * comb(alpha[i], j)
            ranks = tuple(sum(exps[:i])+i-1 for i in range(1, len(alpha)))
            totals[ranks] += weight
    return {key: val for key, val in totals.items() if val}


def check(prev, cur, t, width, m):
    assert sum(cur.values()) == comb(m, t)
    assert all(row[0] >= width for row in cur)
    tests = 0
    for row in combinations(range(m), t-1):
        bounds = (-1,)+row+(m,)
        for i in range(t):
            for j in range(width):
                assert sum((cur.get(row[:i]+(x,)+row[i:], 0) - prev.get(row, 0))*x**j
                           for x in range(1+bounds[i], bounds[i+1])) == 0
                tests += 1
    return tests


def tables(d, report=False):
    m = 2**d
    coeff = {(m,): 1}
    laws = [{(): 1}]
    for t in range(1, d+1):
        width = m >> t
        coeff = step(coeff, t, width, m)
        cur = ordinary(coeff)
        tests = check(laws[-1], cur, t, width, m)
        laws.append(cur)
        # At equal positive y_i the magnitude polynomial has this numerator.
        total = sum(map(abs, coeff.values()))
        assert total <= (t+1)**(m-t) * (6*m)**t * factorial(t)
        if report:
            print(m, t, len(coeff), total, max(map(abs, cur.values())), tests)
    return laws


if __name__ == '__main__':
    print("m t nonzero_y sum_abs_y max_abs_rank moment_tests")
    for depth in range(1, 5):
        tables(depth, True)
