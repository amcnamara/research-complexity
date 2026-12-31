"""Exact three-label fixtures for the small input displacement in the hour-four audit."""
from fractions import Fraction as Q
from itertools import product

# Prices in order a1, a2, J12, s, b1, b2. The six positive components
# have different powers of two and sum to less than one.
V = tuple(Q(2**i, 64) for i in range(6))


def hinges(u):
    *_, s, b1, b2 = u
    x, y = max(0, -b1), max(0, -b2)
    return x, y, max(0, s - x - y)


def move(u, eps):
    t = hinges(u)[-1]
    return tuple(x - eps * t * v for x, v in zip(u, V))


def scores(u):
    a, b, j, s, c, d = u
    return (0, a, b, a+b+j, s, s+a+c, s+b+d, s+a+b+c+d+j)


def check(u, eps):
    raw = scores(u)
    shifted = move(u, eps)
    changed = scores(shifted)
    x, y, t = hinges(u)
    assert all(0 <= a - b <= eps*t for a, b in zip(raw, changed))
    assert max(abs(a-b) for a, b in zip(u, shifted)) <= eps*max(map(abs, u))
    assert min(a-b for a, b in zip(raw[4:], raw[:4])) == u[3] - x - y
    if t > 0:
        assert all(a-b >= t for a, b in zip(raw[4:], raw[:4]))
    else:
        assert shifted == u
    assert max(max(changed), max(raw[4:])) == max(raw)
    return (t > 0, u[3] == x + y, raw.count(max(raw)) > 1, max(changed) < max(raw))


def check_patch(eps):
    q = (0, 0, 0, 1, 0, 0)
    old = scores(move(q, eps))
    assert len(set(old)) == 8
    for v in product((-1, 0, 1), repeat=3):
        scale = eps / 1024
        point = tuple(scale*x for x in v) + q[3:]
        after = scores(move(point, eps))
        # Every comparison between these eight scores stays on its side.
        assert all((a < b) == (c < d) for a, c in zip(old, after)
                   for b, d in zip(old, after))
        a, b, j = v
        assert max(scores(point)) == 1 + scale * max(0, a, b, a+b+j)


if __name__ == "__main__":
    rows = []
    sizes = (Q(1, 2), Q(1, 257), Q(1, 2**24))
    for e in sizes:
        check_patch(e)
        rows.extend(check(u, e) for u in product((-1, 0, 1), repeat=6))
    counts = tuple(map(sum, zip(*rows)))
    assert min(counts) > 0
    print(len(rows), "tests. Active, boundary, tied, changed", counts)
    print(27 * len(sizes), "local tests of comparisons and child values")
