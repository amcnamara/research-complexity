"""Small exact controls for the nested partition and diagonal-payoff tests."""
from fractions import Fraction as F
from itertools import product


def mean(row):
    return sum(row, F(0))/len(row)


def cells(row, width):
    return [mean(row[(i//width)*width:(i//width+1)*width]) for i in range(len(row))]


def dot(x, y):
    return mean([a*b for a, b in zip(x, y)])


def covar(x, y, size):
    # x is the retained representative, known at the next level.
    x = cells(x, size//2)
    old_x = cells(x, size)
    old_y = cells(y, size)
    new_y = cells(y, size//2)
    d = [a-b for a, b in zip(new_y, old_y)]
    shift = dot(x, y)-dot(old_x, old_y)
    assert shift == dot(x, d)
    assert shift**2 <= dot(d, d)
    assert dot(d, d) == dot(new_y, new_y)-dot(old_y, old_y)
    return shift


def checks():
    rows = list(product((0, 1), repeat=4))
    shifts = [covar(x, y, n) for x, y, n in product(rows, rows, (2, 4))]
    assert min(shifts) < 0 < max(shifts)
    print("Paired increments", len(shifts), min(shifts), max(shifts))
    for n in (3, 5, 9):
        for r in range(1, n):
            # The diagonal test has n cells each of weight 1/n. Keeping
            # r of them attains the rank-r error bound in absolute mass.
            err = sum(F(int(i == j and i >= r), n) for i, j in product(range(n), repeat=2))
            assert err == 1-F(r, n)
    print("Diagonal restrictions attain every tested rank bound")


if __name__ == "__main__":
    checks()
