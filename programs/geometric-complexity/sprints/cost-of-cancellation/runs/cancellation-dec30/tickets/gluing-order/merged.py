"""Price identifications. Values are doubled to keep all tests integral."""

from itertools import permutations, product
from math import factorial


def local(a, b, c):
    # Original three double prices are a+b, a-b, 2c.
    return tuple(max((a+b)*u+(a-b)*v+2*c*w
                     for u, v, w in product(range(2), repeat=3)
                     if u ^ v ^ w == z) for z in (0, 1))


def identified(a, b, c):
    return a+max(abs(a), abs(b)+2*c), a+max(abs(b), abs(a)+2*c)


def all_pairs(x):
    return sum(rank * value for rank, value in enumerate(sorted(x)))


def compare_grid():
    n = 3
    count = 0
    for row in product((-2, 0, 1), repeat=n):
        for col in product((-1, 0, 2), repeat=n):
            for c in range(-2, 3):
                x = list(map(abs, row))
                y = [abs(b)+2*c for b in col]
                base = n * sum(row) + all_pairs(x+y) - all_pairs(x) - all_pairs(y)
                raw = [local(a, b, c) for a in row for b in col]
                assert raw == [identified(a, b, c) for a in row for b in col]
                assert base == sum(h[0] for h in raw)
                for j, (even, odd) in enumerate(raw):
                    assert base + odd - even == sum(h[i == j] for i, h in enumerate(raw))
                count += 1
    print(count, "base and", n*n*count, "single changes")


def check_separation(n):
    for r, s in product(range(n), repeat=2):
        changes = [0] * (n*n)
        for i, j, t in product(range(2), repeat=3):
            for x, y in product(range(n), repeat=2):
                h0, h1 = local(4*i*(x == r), 2*j*(y == s), t)
                changes[n*x+y] += (-1)**(3-i-j-t) * (h1-h0)
        assert changes == [2 * (k == n*r+s) for k in range(n*n)]
    print(n*n, "mixed differences give twice the identity")


def check_interleavings(n):
    col = list(range(1, 2*n, 2))
    slopes = set()
    for row in permutations(range(2, 2*n+1, 2)):
        slopes.add(tuple(sum(1 for b in col if a > b) for a in row))
    assert len(slopes) == factorial(n)
    print(len(slopes), "interleaved strict slopes")


if __name__ == "__main__":
    compare_grid()
    check_separation(5)
    check_interleavings(7)
