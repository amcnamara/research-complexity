"""Finite checks for the single price on the number of selected rims."""

from itertools import product
from math import comb


def det(x, y, z):
    return sum(x[i] * (y[(i+1) % 3] * z[(i+2) % 3] -
                       y[(i+2) % 3] * z[(i+1) % 3]) for i in range(3))


def delta(x, y):
    return tuple(a-b for a, b in zip(x, y))


def winners(x):
    def score(w):
        return sum(w) % 2 + sum(a*b for a, b in zip(w, x))
    words = list(product(range(2), repeat=3))
    top = max(map(score, words))
    return frozenset(w for w in words if score(w) == top)


def check_corners():
    points = [(0, 0, 0)] + [p for p in product((-1, 1), repeat=3)
                            if sum(v == 1 for v in p) % 2 == 0]
    count = {w: 0 for w in product(range(2), repeat=3)}
    for x in points:
        a, b, c, d = winners(x)
        assert det(delta(b, a), delta(c, a), delta(d, a))
        for w in (a, b, c, d):
            count[w] += 1
    assert all(n == (4 if sum(w) % 2 else 1) for w, n in count.items())
    print("5 full-dimensional ties. Incidences per triple:", list(count.values()))


def check_shared_price():
    # Within each product of open leaves the strict branches define an affine
    # form. Check its slacks and interpolation on the five priced tie points.
    points = [(0, 0, 0)] + [p for p in product((-1, 1), repeat=3)
                            if sum(v == 1 for v in p) % 2 == 0]
    incidences = 0
    for signs in product((0, 1), repeat=5):
        def path(x):
            a, b, c = x
            slacks = []

            def choose(j, left, right):
                s = (2*signs[j]-1)*(right-left)
                slacks.append(s)
                return (left, right)[signs[j]]

            p = choose(0, 0, a+b)
            q = choose(1, a, b)
            even = choose(2, p, q+c)
            odd = choose(3, q, p+c)
            answer = choose(4, even, odd+1)
            return slacks, answer

        incident = []
        for x in points:
            slack, value = path(x)
            if min(slack) < 0:
                continue
            assert slack.count(0) >= 3
            assert value == max(sum(w) % 2 + sum(a*b for a, b in zip(w, x))
                                for w in product(range(2), repeat=3))
            incident.append({i for i, s in enumerate(slack) if s > 0})
        for i, active in enumerate(incident):
            assert all(not active <= other for j, other in enumerate(incident) if i != j)
        incidences += len(incident)
    # Weak branch records can include lower-dimensional cells.
    print("weak record incidences (including degenerate records):", incidences)


def required_extra(m):
    partial = 0
    for s in range(m+1):
        partial += comb(m, s)*3**s
        if 2**s * partial >= 5**m:
            return s
    raise AssertionError("no bound")


if __name__ == "__main__":
    check_corners()
    check_shared_price()
    assert 2**142 * 517**517 < 5**250 * 142**142 * 375**375
    for m in range(1, 101):
        assert 2 * required_extra(m) > m
    for m in (1, 2, 3, 8, 16, 64, 256, 1024):
        print("rims", m, "necessary excess", required_extra(m))
