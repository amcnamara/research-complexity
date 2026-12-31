"""Check fixed four-coordinate fans. Only exact tie, rank and margin tests."""
from collections import Counter
from itertools import product


def add(x, y):
    return tuple(a+b for a, b in zip(x, y, strict=True))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y, strict=True))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def rank(rows):
    # Integer elimination over the rationals, for the four columns here.
    pivots = {}
    for x in rows:
        for i, v in enumerate(x):
            if x[i]:
                if i not in pivots:
                    pivots[i] = x
                    break
                y = pivots[i]
                x = tuple(y[i]*a-x[i]*b for a, b in zip(x, y, strict=True))
    return len(pivots)


# Leaves 0 through 4 are the origin and coordinate points.
SIMPLEX = (("m", 0, 1), ("m", 2, 3), ("m", 5, 6), ("m", 7, 4))
# Duplicated inputs, independent interior tied terms, coincident gaps,
# a bypassed comparison, and a translated sum sharing a prefix.
STRESS = SIMPLEX + (("+", 5, 5), ("+", 1, 0), ("m", 9, 10),
                    ("m", 6, 6), ("m", 1, 4), ("+", 8, 11),
                    ("+", 8, 9), ("m", 14, 15))
SQUARE = (("m", 1, 2), ("m", 3, 4), ("+", 5, 6))


def fixture(gates, u):
    fields = [{tuple(int(i == j) for j in range(1, 5))} for i in range(5)]
    values = [0, *u]
    gaps = []
    for op, i, j in gates:
        a, b = values[i], values[j]
        if op == "+":
            values.append(a+b)
            fields.append({add(x, y) for x in fields[i] for y in fields[j]})
        else:
            gaps.append(a-b)
            values.append(max(a, b))
            fields.append(fields[i] if a > b else fields[j] if a < b else fields[i] | fields[j])
    differences = [sub(x, next(iter(f))) for f in fields for x in f]
    assert all(dot(x, u) == 0 for x in differences)
    return gaps, differences


def frozen(gates, choices, keep):
    slopes = [tuple(int(i == j) for j in range(1, 5)) for i in range(5)]
    rows = []
    t = 0
    for op, i, j in gates:
        a, b = slopes[i], slopes[j]
        if op == "+":
            slopes.append(add(a, b))
        else:
            if keep[t]:
                rows.append(sub(a, b))
            slopes.append(a if choices[t] else b)
            t += 1
    return rows


def trials(gates, u, gaps):
    result = []
    for r in {2*max(map(abs, u))} | {2*abs(v) for v in gaps}:
        q = [6*v for v in gaps]
        c = min([r] + [max(0, r-abs(v), abs(v)-2*r) for v in q])
        if not c:
            continue
        small = [min(c, max(0, r-abs(v))) for v in q]
        left = [min(c, max(0, v-2*r)) for v in q]
        assert all(x in (0, c) for x in small+left)
        assert all((v > 0) == bool(b) for v, b, s in zip(q, left, small) if not s)
        rows = frozen(gates, left, small)
        result.append((rank(rows), c, r, rows, small))
    return result


def audit(gates):
    tally = Counter()
    # The additional wide gaps create noncentral small rows.
    for u in product((-8, -2, -1, 0, 1, 2, 8), repeat=4):
        gaps, diffs = fixture(gates, u)
        k = rank(diffs)
        exact = frozen(gates, [v > 0 for v in gaps], [v == 0 for v in gaps])
        assert rank(exact) == rank(exact+diffs) == k
        assert any(a % 2 for x in exact for a in x) == any(a % 2 for x in diffs for a in x)
        if not any(u):
            continue
        tests = trials(gates, u, gaps)
        tally["centers"] += 1
        for j in range(5):
            rho = max([0] + [c for l, c, *_ in tests if l <= j])
            assert (rho > 0) == (k <= j)
        for l, c, r, rows, small in tests:
            assert rank(rows+diffs) == l
            actual = [v == 0 for v in gaps]
            if l == k:
                assert list(map(bool, small)) == actual
                assert all(dot(u, x) == 0 for x in rows)
                assert all(not v or 3*abs(v) > r >= c for v in gaps)
                tally["tight"] += 1
            else:
                assert l > k and list(map(bool, small)) != actual
                tally["overrank"] += 1
    return dict(tally)


if __name__ == "__main__":
    for name, diagram in (("simplex", SIMPLEX), ("stress", STRESS), ("square", SQUARE)):
        print(name, audit(diagram))
