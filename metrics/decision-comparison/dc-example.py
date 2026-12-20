"""Exact four-report lower certificate. Run with Python 3.11+."""

from fractions import Fraction as F
from itertools import product

reports = range(4)
observations = range(6)
A = [[F(y == i or y >= 4, 3) for y in observations] for i in reports]
B = [[F(j != i, 3) for j in reports] for i in reports]


def binary(event):
    size = sum(event)
    if size in (0, 4):
        return [event[0]] * 6
    first = size == 3 or (size == 2 and event[0])
    return [1 - bit for bit in event] + [int(first), size - 1 - int(first)]


def main():
    assert all(min(row) >= 0 and sum(row) == 1 for row in A + B)
    events = list(product((0, 1), repeat=4))
    for event in events:
        rule = binary(event)
        assert set(rule) <= {0, 1}
        assert binary([1 - bit for bit in event]) == [1 - bit for bit in rule]
        for i in reports:
            assert sum(A[i][y] * rule[y] for y in observations) == sum(
                B[i][j] * event[j] for j in reports
            )

    # In the mean diagonal error, each observation contributes a convex
    # combination of four coefficients. Minimize each combination separately.
    assert all(B[i][i] == 0 for i in reports)
    minima = [min(A[i][y] / 4 for i in reports) for y in observations]
    assert minima == [0] * 4 + [F(1, 12)] * 2
    lower = sum(minima)
    assert lower == F(1, 6)

    # Each reveal row puts mass 1/2 on each of the next two reports.
    K = [[F((j - i) % 4 in (1, 2), 2) for j in reports] for i in reports]
    K.extend([[F(1, 4)] * 4 for _ in range(2)])
    assert all(min(row) >= 0 and sum(row) == 1 for row in K)
    for i in reports:
        row = [sum(A[i][y] * K[y][j] for y in observations) for j in reports]
        errors = [row[j] - B[i][j] for j in reports]
        assert sum(map(abs, errors)) / 2 == lower
        assert max(abs(sum(e * b for e, b in zip(errors, event, strict=True)))
                   for event in events) == lower
    print("64 event identities, 6 coefficient minima, 4 row TVs checked. Optimum = 1/6.")


if __name__ == "__main__":
    main()
