"""Exact gradients of a wall-count control. No target evaluation."""
from itertools import product


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def difference(x, y):
    return tuple(a - b for a, b in zip(x, y, strict=True))


def check(k):
    weights = tuple(1 << i for i in reversed(range(k)))
    zero = (0,) * (k + 1)
    x, *z = [tuple(int(i == j) for j in range(k + 1)) for i in range(k + 1)]
    suffixes = []
    acc = zero
    for col in reversed(z):
        acc = add(acc, col)
        suffixes.append(acc)
    walls = {}
    for b in product((0, 1), repeat=k):
        j = sum(a * w for a, w in zip(b, weights, strict=True))

        def value(u):
            return u[0] * j - sum(t * w for t, w in zip(u[1:], weights, strict=True))

        l, r = x, zero
        for s in reversed(suffixes):
            left, right = add(r, r), add(add(l, l), s)
            assert value(left) != value(right)
            l, r = add(l, r), max(left, right, key=value)
        assert value(l) == value(r)
        before, after = sorted((l, r), key=lambda u: u[0])
        assert difference(after, before) == (1, *b)
        assert (before[0], after[0]) == (j, j + 1)
        assert j not in walls
        walls[j] = b
    assert len(set(walls.values())) == 2**k
    # All possible nonzero tag offsets, checking both low-bit choices.
    for d in range(1, 2**k):
        assert -2*d*d + d < 0 and -2*d*d - d < 0
    return len(walls)


if __name__ == "__main__":
    print("Walls for k = 1 through 10:", [check(k) for k in range(1, 11)])
