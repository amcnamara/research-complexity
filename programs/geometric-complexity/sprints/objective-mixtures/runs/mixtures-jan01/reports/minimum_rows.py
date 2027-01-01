"""Three singleton masks, four linear coordinates (three weights and their kink).
Exact arithmetic only. No general polyhedron routines are used.
"""
from fractions import Fraction as F
from itertools import product

words = tuple(product((0, 1), repeat=5))
zero = words[0]
test = (1, 0, 1, 0, 0)
corners = ((1, 0, 0), (0, 1, 0), (F(1, 2), F(1, 2), 0))
coefficients = (1, 2, -4)


def loss(row, x):
    s, t, *bits = x
    return t * (1 - s) + (s - t) * sum(w * v for w, v in zip(row, bits))


def column(row, x, j):
    a = row[0]
    return max(a, 1-a) - (a, 1-a, -a)[j] + loss(row, x)


def compare(x, j):
    return sum(w * column(row, x, j) for w, row in zip(coefficients, corners))


def check():
    assert {tuple(loss(row, x) for row in ((1,0,0), (0,1,0), (0,0,1)))
            for x in words} == set(product((0, 1), repeat=3))
    for x in words:
        for j in (0, 1):
            assert compare(x, j) == 2 - j - loss(corners[0], x) >= 0
    assert [min(compare(x, j) for x in words) for j in (0, 1)] == [1, 0]
    assert compare(zero, 2) == 0 and compare(test, 2) == -1
    # The zero-word column at the extra point equals an old column.
    # The two original points and their full segment admit fixed interpolation.
    checks = 0
    always = (0, 1, 0, 0, 0)
    for a in range(9):
        for b in range(9-a):
            row = (F(a, 8), F(b, 8), F(8-a-b, 8))
            assert column(row, zero, 2) == column(row, always, 1)
            for x in words:
                for j in range(9):
                    weight = F(j, 8)
                    val = weight * column(row, x, 0) + (1-weight) * column(row, x, 1)
                    p = weight * row[0] + (1-weight) * (1-row[0])
                    assert val == max(row[0], 1-row[0]) - p + loss(row, x) >= 0
                    checks += 1
    print("old columns", 2*len(words), "interpolations", checks,
          "extra point", compare(zero, 2), compare(test, 2))


if __name__ == "__main__":
    check()
