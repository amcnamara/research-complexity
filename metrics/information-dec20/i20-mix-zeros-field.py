"""Check a fixed planar frame against all six-vertex affine fits on four signs."""
from fractions import Fraction
from itertools import product, combinations


def rank(rows):
    work = [[Fraction(x) for x in row] for row in rows]
    k = 0
    for j in range(len(work[0])):
        pivot = next((i for i in range(k, len(rows)) if work[i][j]), None)
        if pivot is None:
            continue
        work[pivot], work[k] = work[k], work[pivot]
        for i in range(k+1, len(rows)):
            if work[i][j]:
                a = work[i][j] / work[k][j]
                for col in range(j, len(work[i])):
                    work[i][col] -= a*work[k][col]
        k += 1
    return k


def frame(t):
    return Fraction(1-t*t, 1+t*t), Fraction(2*t, 1+t*t)


def test(parameters):
    V = list(map(frame, parameters))
    assert all(x*x+y*y == 1 for x, y in V)
    X = list(product((-1, 1), repeat=len(parameters)))
    h = [sum(sum(a*b for a, b in zip(x, col))**2 for col in zip(*V)) for x in X]
    count = 0
    for I in combinations(range(len(X)), len(parameters)+2):
        rows = [[1, *X[i]] for i in I]
        extended = [[*row, h[i]] for i, row in zip(I, rows)]
        assert rank(extended) > rank(rows), I
        count += 1
    print("parameters and excluded sets", parameters, count)


if __name__ == "__main__":
    test([0, 2, 7, 29])
