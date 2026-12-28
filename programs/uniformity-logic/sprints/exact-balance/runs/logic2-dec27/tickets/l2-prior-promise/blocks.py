"""Finite arithmetic checks for the transfer. No CLOCK evaluation."""
from itertools import product


def grids():
    total = 0
    # Fractions include every grid boundary, the two endpoints, and interior points.
    for q in (2, 4, 8):
        den = 4 * q
        for t in range(den + 1):
            for replies in product((0, 1), repeat=q - 1):
                wrong = sum((t <= 4 * (i - 1) and bit == 1)
                            or (t >= 4 * (i + 1) and bit == 0)
                            for i, bit in enumerate(replies, 1))
                assert abs(4 * sum(replies) - t) <= 4 * (2 + wrong)
                total += 1
    print(total, "grid and forced-error cases")


def images():
    total = 0
    for q in (2, 4, 8, 16, 32):
        for k in range(1, 15):
            n = 1 << k
            if 2 * q * q > n:
                continue
            ls = {2 * r + 2 * q * q - 1 for r in range(n, 2 * n)}
            assert len(ls) == n and max(ls) < 5 * n
            # A prefix density budget can put all its errors in this one image.
            b = 5 * n // (8 * q)
            assert 2 * n + (q - 1) * b < 3 * n
            total += 1
    print(total, "dyadic image and error budgets")


def trust():
    # Three arbitrary vectors on a two-point block, in units of 1/4.
    # Bounds sum over the block, so scaling cancels in all comparisons.
    pts = tuple(product(range(5), repeat=2))
    d = {(x, y): sum(abs(a - b) for a, b in zip(x, y)) for x in pts for y in pts}
    bound = (4, 2, 1)
    total = 0
    for vs in product(pts, repeat=3):
        s = max(j for j in range(3)
                if all(d[vs[i], vs[j]] <= 2 * bound[i] for i in range(j)))
        for target in pts:
            for j in range(3):
                if d[vs[j], target] > bound[j]:
                    break
                assert s >= j and d[vs[s], target] <= 3 * bound[j]
                total += 1
    print(total, "accurate prefixes with arbitrary later reports")


def dense():
    total = 0
    for k in range(2, 15):
        n = 1 << k
        values = range(n)
        middle = sum(n < 3 * m < 2 * n for m in values)
        errors = sum((3 * m <= n and 2 * m >= n)
                     or (3 * m >= 2 * n and 2 * m < n) for m in values)
        assert abs(3 * middle - n) <= 2 and errors == 0
        # Two disagreeing completions both have zero error on the promise.
        assert sum((3 * m > n) != (3 * m >= 2 * n) for m in values) == middle
        total += n
    print(total, "dense control lengths with zero promised errors")


if __name__ == "__main__":
    grids()
    images()
    trust()
    dense()
