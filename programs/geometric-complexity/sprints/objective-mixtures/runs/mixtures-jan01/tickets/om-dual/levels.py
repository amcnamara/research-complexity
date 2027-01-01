"""Exact checks of two-level incidences and quadratic tests. No optimization."""

from itertools import combinations, permutations, product
from math import factorial


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def check_orders(m, t):
    h = 2 * m + t
    units = tuple(tuple(int(i == j) for j in range(h)) for i in range(h))
    words = tuple(product((0, 1), repeat=h))
    # Every saturated row is ternary by differences of successive prefixes.
    # Record incidence columns as bits, to check both closures independently.
    relation = {}
    for a in product((-1, 0, 1), repeat=h):
        relation[a] = sum(1 << k for k, b in enumerate(words) if dot(a, b) in (0, 1))

    def columns(rows):
        mask = (1 << len(words)) - 1
        for a in rows:
            mask &= relation[a]
        return mask

    left, right = range(t, t + m), range(t + m, h)
    orders = [sum(zip(p, q), ()) for p in permutations(left) for q in permutations(right)]
    different = set()
    for array in product(orders, repeat=t):
        rows = set(units)
        for i in left:
            for j in right:
                d = tuple(int(order.index(i) > order.index(j)) for order in array)
                rows.add(d + tuple((k == i) - (k == j) for k in range(t, h)))
        B = columns(rows)
        A = {a for a, s in relation.items() if s & B == B}
        assert rows <= A and columns(A) == B
        for r, order in enumerate(array):
            onehot = {b for k, b in enumerate(words) if b[:t] == units[r][:t] and B >> k & 1}
            expected = {units[r][:t] + tuple(int(j in order[:l]) for j in range(t, h))
                        for l in range(2 * m + 1)}
            assert onehot == expected
        different.add(B)
    assert len(different) == len(orders)**t == factorial(m)**(2 * t)
    print("modes", t, "bank", m, "distinct labeled closures", len(different))


def short_test(B):
    C, sums = [], {(0, 0, 0)}
    for b in B:
        extra = {tuple(x + y for x, y in zip(b, s, strict=True)) for s in sums}
        if sums.isdisjoint(extra):
            C.append(b)
            sums.update(extra)
    assert len(sums) == 2**len(C) <= (len(C) + 1)**3
    assert set(B) <= {tuple(x - y for x, y in zip(s, t, strict=True))
                      for s in sums for t in sums}
    return C


def check_quadratics():
    cube = list(product((0, 1), repeat=3))
    pairs = [(i, j) for i in range(3) for j in range(i, 3)]
    tests = 0
    for n in range(9):
        for B in combinations(cube, n):
            C = short_test(B)
            # For all seven nonzero words, the lift of 111 is the sum
            # of the pair lifts minus the singleton lifts.
            S = [b for b in B if any(b)][:6]
            L = [sum(b[i]*b[j] for b in S) for i, j in pairs]
            for a in product(range(-6, 7), repeat=3):
                # a is twice the test point. The sum below is scaled by four.
                value = sum(z * (a[i]*(a[i]-2) if i == j else 2*a[i]*a[j])
                            for z, (i, j) in zip(L, pairs, strict=True))
                hits = [dot(a, b) for b in B]
                assert value == sum(dot(a, b)*(dot(a, b)-2) for b in S)
                passes = all(dot(a, c) in (0, 2) for c in C)
                if passes:
                    assert all(z % 2 == 0 for z in hits) and value >= 0
                assert (passes and value == 0) == all(z in (0, 2) for z in hits)
                tests += 1
    # A single unguarded quadratic sum can vanish at nonbinary readings.
    hits = [dot((1, 1, 1), b) for b in cube]
    assert sum(z*(z-2) for z in hits) == 0 and 1 in hits
    print("subset/point pairs", tests, "and unguarded cancellation")


if __name__ == "__main__":
    check_orders(2, 3)
    check_orders(3, 1)
    check_quadratics()
