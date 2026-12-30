"""Exact small checks for three potential failures of the incidence argument."""
from itertools import combinations, permutations, product
from math import comb, factorial


def signature(x):
    return x + tuple(a * b for a, b in combinations(x, 2))


def rank(rows):
    """Integer elimination with nonzero pivot rescalings."""
    pivots = {}
    for row in rows:
        while any(row):
            i = next(i for i, v in enumerate(row) if v)
            if i not in pivots:
                pivots[i] = row
                break
            p = pivots[i]
            row = tuple(p[i] * v - row[i] * w for v, w in zip(row, p, strict=True))
    return len(pivots)


def diff(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def localization(n, distance):
    # Representatives with first endpoint zero and the other of weight distance.
    t, m = n // 2, n - n // 2
    r = (t - 1) * (m - 1)
    words = list(product((0, 1), repeat=n))
    u, v = words[0], (1,) * distance + (0,) * (n - distance)

    def pivot(x):
        if distance <= m:
            return x
        return (x[0],) + tuple(x[0] ^ a for a in x[1:])

    order = sorted(range(n), key=lambda i: pivot(v)[i])
    order = order[:t] + order[t:][::-1]

    def change(x):
        x = pivot(x)
        return (1 - x[order[0]],) + tuple(x[j] for j in order[1:])

    length = sum(pivot(v))
    assert change(u) == (1,) + (0,) * (n - 1)
    assert change(v) == (1,) + (0,) * (t - 1) + (1,) * length + (0,) * (m - length)
    assert len(set(map(change, words))) == len(words)
    families = set()
    for tail in product(permutations(range(m)), repeat=t - 1):
        orders = (tuple(range(m)),) + tail
        # On a tied prefix use a second score of zero for the chosen
        # lengths and minus one elsewhere. Its first differences give
        # the selector-payload coefficients of that score.
        keep = [{0, length}] + [set(range(1, m)) for _ in tail]
        weights = [[0 if j in allowed else -1 for j in range(m + 1)]
                   for allowed in keep]
        expected = set()
        for i in range(t):
            for j in keep[i]:
                expected.add(tuple(int(a == i) for a in range(t)) +
                             tuple(int(a in orders[i][:j]) for a in range(m)))

        def price(word):
            y, x = word[:t], word[t:]
            main = sum(x) ** 2 - (m * m + 1) * (sum(y) - 1) ** 2
            second = 0
            for i, active in enumerate(y):
                if not active:
                    continue
                second += weights[i][0]
                for j, column in enumerate(orders[i], start=1):
                    main -= (2 * j - 1) * x[column]
                    second += (weights[i][j] - weights[i][j - 1]) * x[column]
            return (t * (m + 1) + 1) * main + second

        values = {w: price(change(w)) for w in words}
        assert max(values.values()) == 0
        face = frozenset(w for w in words if values[w] == 0)
        assert u in face and v in face and {change(w) for w in face} == expected
        assert len(face) == r + 2
        assert rank(diff(signature(w), signature(u)) for w in face) == r + 1
        families.add(face)
    assert len(families) == factorial(m) ** (t - 1)
    return len(families)


def parallel_fibers():
    points = {signature(x) for x in product((0, 1), repeat=4)}
    zero = (0,) * 10
    d = (1,) + (0,) * 9
    h = (0,) * 9 + (1,)
    wall = (0, -2, -2, -2) + (0,) * 6
    q = {plus(a, b) for a in (zero, d) for b in (h, diff(zero, h))}
    sums = {plus(a, b) for a in points for b in q}

    def winners(p, w):
        top = max(dot(x, w) for x in p)
        return {x for x in p if dot(x, w) == top}

    edges = set()
    for side in (-1, 0, 1):
        w = plus(wall, tuple(side * x for x in h))
        assert winners(points, w) == {zero, d}
        fiber = winners(q, w)
        projected = {x[1:] for x in fiber}
        face = winners(sums, w)
        assert len(fiber) == 2 * len(projected)
        base = next(iter(face))
        assert rank(diff(x, base) for x in face) == len(projected)
        if side:
            assert len(projected) == 1
            edges.add(frozenset(face))
        else:
            assert len(projected) == 2
    assert len(edges) == 2


def dependent_rows():
    # Barycentric lift over 16 words. Remove the first endpoint coefficient
    # with the sum equation and the implicit zero variable with aff Z.
    # Remaining coordinates: 15 coefficients, two square axes and one free line.
    axis = [tuple(int(i == j) for i in range(18)) for j in range(18)]
    # Index 0 is the other endpoint. Index 1 controls the square width.
    rows = [tuple(-a for a in axis[j]) for j in range(2, 15)]
    for j in (15, 16):
        for sign in (-1, 1):
            rows.append(diff(tuple(sign * a for a in axis[j]), axis[1]))
    rows.extend([rows[0], (0,) * 18, (0,) * 18])
    assert len(rows) == 20 and rank(rows) == 16
    assert comb(20, 16) == 4845
    assert sum(rank(s) == 16 for s in combinations(rows, 16)) == 8


if __name__ == "__main__":
    for n in (4, 5, 6):
        print(n, [localization(n, d) for d in range(1, n + 1)])
    parallel_fibers()
    dependent_rows()
    print("Two edge witnesses and a tie of dimension two.")
    print("20 active rows, rank 16, 8 independent bases among 4845 subsets.")
