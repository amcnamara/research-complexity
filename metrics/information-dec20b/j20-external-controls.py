"""Exact small controls for the binary seed coupling and readout collision."""
from fractions import Fraction as F
from itertools import accumulate, product


def hist(p, q):
    return ((1-p)*(1-q), p*(1-q)+(1-p)*q, p*q)


def flip(p, rate):
    return rate + (1-2*rate)*p


def intervals(row, g):
    return [F(0)] + list(accumulate(sum(row[j:j+g]) for j in range(0, len(row), g)))


def check(rows, g):
    grids = [intervals(row, g) for row in rows]
    points = sorted(set(grids[0] + grids[1]))
    assert len(points)-1 <= 2*((max(map(len, rows))+g-1)//g)-1
    for grid, row in zip(grids, rows):
        recovered = [F(0)]*len(row)
        for l, r in zip(points, points[1:]):
            j = next(i for i, upper in enumerate(grid[1:]) if l < upper)
            assert grid[j] <= l < r <= grid[j+1]
            for i in range(j*g, min(j*g+g, len(row))):
                recovered[i] += (r-l)*row[i]/(grid[j+1]-grid[j])
        assert tuple(recovered) == row


if __name__ == "__main__":
    clean = [(F(1, 6), F(1, 2)), (F(1, 2), F(0))]
    outputs = [hist(flip(p, F(1, 8)), flip(q, F(1, 4))) for p, q in clean]
    assert outputs[0] == outputs[1] and hist(*clean[0]) != hist(*clean[1])
    rows = [tuple(F(a, 7) for a in w) for w in product(range(8), repeat=4) if sum(w) == 7]
    for pair in product(rows, repeat=2):
        for g in range(1, 5):
            check(pair, g)
    print(4*len(rows)**2, "exact seed checks. Common observed law", outputs[0])
