"""Finite arithmetic controls for positive score cuts under a fixed external law.

No circuit search. Enumerate count intervals, their neighbours and the
prescribed two-weight example.
"""
from itertools import product


def prefix(length, rows):
    return tuple((length + rows - 1 - i) // rows for i in range(rows))


def check_intervals():
    intervals = rises = 0
    for rows in range(1, 13):
        for cap in range(6):
            for u in range(rows * cap + 1):
                for v in range(u, u + rows + 1):
                    a, b = prefix(u, rows), prefix(v, rows)
                    assert sum(a) == u and sum(b) == v
                    assert all(0 <= x <= cap and x <= y <= x + 1
                               for x, y in zip(a, b))
                    intervals += 1
                    if u < rows * cap and u < v:
                        assert all(x <= y for x, y in zip(a, prefix(u + 1, rows)))
                        rises += 1
                    if v < u + rows:
                        assert all(x <= y for x, y in zip(b, prefix(v + 1, rows)))
                        rises += 1
    return intervals, rises


def check_counts():
    examples = 0
    for t in range(1, 11):
        heavy = 3 * t + 1
        e = 2 * t + 1
        for a, b in product(range(2), range(heavy + 1)):
            assert (a + 2 * b <= e) == (b <= t)
            assert (a + 2 * b >= 2 * e) == (b >= 2 * t + 1)
            examples += 1
        for q in range(1, 10):
            cap = 2 ** q - 1
            assert heavy * cap // (t + 1) == 3 * cap - (2 * cap + t) // (t + 1)
    return examples


def check_columns():
    # Every possible count sequence for one class on six score columns.
    tests = 0
    for rows in range(1, 6):
        for counts in product(range(rows + 1), repeat=6):
            loss = sum(max(a - b, 0) for a, b in zip(counts, counts[1:]))
            cap = (loss + rows - 1) // rows
            u = 0
            previous = (0,) * rows
            for i, n in enumerate(counts):
                if i:
                    u += max(counts[i - 1] - n, 0)
                r = prefix(u, rows)
                s = prefix(u + n, rows)
                scores = tuple(x + y for x, y in zip(r, s))
                assert sum(x % 2 for x in scores) == n
                assert all(a <= b <= 2 * cap + 1 for a, b in zip(previous, scores))
                previous = scores
            tests += 1
    return tests


if __name__ == "__main__":
    print("intervals and single increments", check_intervals())
    print("two-mass column counts", check_counts())
    print("six-column sequences", check_columns())
