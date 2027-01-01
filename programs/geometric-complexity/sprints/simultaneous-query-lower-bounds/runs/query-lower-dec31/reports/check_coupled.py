"""Exact subset ranks in short cycles of sign blocks, with and without mixing."""
from itertools import product
from math import gcd


def run(d, h, mix):
    cube = [(1,) + a for a in product((1, -1), repeat=d-1)]
    n = len(cube)
    rows, costs = [], []
    for i in range(h):
        for j, a in enumerate(cube):
            row = [0]*(d*h)
            if mix and j == 0:
                # Invert the cyclic change up to the common nonzero denominator.
                for b in range(h):
                    pos = ((i+b) % h)*d
                    row[pos:pos+d] = [(-2)**b]*d
                costs.append(2*n-1)
            else:
                row[i*d:i*d+d] = a
                costs.append(n)
            rows.append(row)
    full = sum(costs)
    ties = 0

    def visit(i, pivots, cost):
        nonlocal ties
        if i == len(rows):
            diff = len(pivots)*full - h*d*cost
            assert diff >= 0
            ties += diff == 0
            return
        visit(i+1, pivots, cost)
        v = rows[i]
        for j, b in pivots:
            if v[j]:
                v = [b[j]*x-v[j]*y for x, y in zip(v, b)]
        if any(v):
            j = next(k for k, x in enumerate(v) if x)
            g = gcd(*v)
            pivots = pivots + [(j, [x//g for x in v])]
        visit(i+1, pivots, cost+costs[i])

    visit(0, [], 0)
    assert ties == (2 if mix else 2**h)
    print(d, h, mix, 'subsets', 2**len(rows), 'ties', ties)


for width, groups in [(4, 2)]:
    for mixed in (False, True):
        run(width, groups, mixed)

# At width three even one mixed index gives a negative gap.
assert (4**2 + 4 - 1) < 3*(2*4-1)
