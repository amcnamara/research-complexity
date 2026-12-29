"""Odd coefficient comparison on one fixed nonregular cover. See comparison.md."""
from witness import ALIGN, C, defect_at, dot, ends, presentation, rank


def backwards(w):
    return tuple(-i for i in reversed(w))


V = (2, 3, 4, 4, -3, -2)
K = C + (-1,) + (2,)*30 + (1,)*4 + (2,)*5 + backwards(C)
TREE = {0, 2, 7, 10}
# One-based row and column indices for the unit minors.
I3 = (1, 2, 3, 4, 5, 6, 7, 16, 20)
J3 = (1, 2, 3, 4, 6, 7, 8, 9, 11)
I5 = (1, 2, 3, 4, 5, 6, 7, 8, 16, 20)
J5 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 11)


def check_minor(a, p, rows, cols, columns):
    minor = [[a[i-1][j-1] for j in cols] for i in rows]
    assert len(rows) == len(cols) == rank(minor, p) == rank(a, p)
    free = [j for j in range(1, 12) if j not in cols]
    residuals = []
    for j, x in zip(free, columns, strict=True):
        assert all(x[k-1] == int(k == j) for k in free)
        values = [dot(row, x) for row in a]
        assert all(y % p == 0 for y in values)
        assert all(values[i-1] % (p*p) == 0 for i in rows)
        residuals.append([y // p % p for y in values])
        print(" p", p, "free coordinate", j, "residuals",
              {i+1: y for i, y in enumerate(residuals[-1]) if y})
    return rank(residuals, p)


def check(changed):
    word = V + (-1,)*(240 if changed else 0) + backwards(V) + K
    rows, cores, travel, writhe = presentation(word, ALIGN)
    assert travel == [0, 5, 4, 3, 2, 1] and writhe == (278 if changed else 38)
    if changed:
        assert ends(cores[len(V)]) == "12345"
    a = [[x for j, x in enumerate(row) if j not in TREE] for row in rows]
    print("crossings", len(word), "writhe", writhe)
    first = [0, 6, 0, 8, 1, 0, 6, 0, 3, 0, 0]
    if changed:
        second = [3, 0, 0, 3, 0, 0, 0, 2, 0, 1, 0]
        fifth = [5, 20, 0, 10, 20, 0, 20, 4, 20, 1, 0]
    else:
        second = [3, 6, 0, 3, 0, 0, 6, 2, 6, 1, 0]
        fifth = [5, 15, 0, 20, 10, 0, 15, 4, 15, 1, 0]
    d3 = check_minor(a, 3, I3, J3, [first, second])
    d5 = check_minor(a, 5, I5, J5, [fifth])
    assert (d3, d5) == ((2, 0) if changed else (1, 1))
    assert (d3, d5) == (defect_at(rows, 3), defect_at(rows, 5))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check(False)
    check(True)
