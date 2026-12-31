"""Exact checks of the selector classification and strict slack identities."""
from fractions import Fraction
from itertools import combinations, product


def pairs(n):
    return tuple(combinations(range(n), 2))


def panels(n):
    """One normalized price for each ray, including the two-label ties."""
    rows = set()
    for active in product((0, 1), repeat=n):
        if sum(active) < 2:
            continue
        for center, on in enumerate(active):
            if on:
                u = tuple(-a for a in active)
                b = tuple(
                    active[i] * active[j] * (2 if center in (i, j) else -2)
                    for i, j in pairs(n)
                )
                rows.add((u, b))
    return rows


def readings(u, b):
    """Return segment readings and the tested losses as (kind, index) tuples."""
    n = len(u)
    total = sum(u)
    incident = [0] * n
    values = list(u)
    tests = [(("pos", i),) for i in range(n)]

    def add(value):
        values.append(value)
        return len(values) - 1

    def nonzero(*indices):
        tests.append(tuple(("abs", i) for i in indices))

    for (i, j), edge in zip(pairs(n), b, strict=True):
        incident[i] += edge
        incident[j] += edge
        e = add(edge)
        nonzero(i, j, add(u[i] - u[j]))
        for k in (i, j):
            plus = add(edge + 2 * u[k])
            minus = add(edge - 2 * u[k])
            nonzero(e, plus, minus)
            if k == i:
                nonzero(i, j, plus, minus)
    center, leaf = [], []
    for i, degree in enumerate(incident):
        center.append(add(degree + 2 * (total - u[i])))
        leaf.append(add(degree - 2 * total + 6 * u[i]))
        nonzero(i, center[-1], leaf[-1])
    nonzero(*center)
    nonzero(*leaf)
    return values, tests


def violations(values, tests):
    for c, test in enumerate(tests):
        if all(values[i] > 0 if kind == "pos" else values[i] != 0
               for kind, i in test):
            yield c


def all_graphs(n):
    for active in product((0, 1), repeat=n):
        present = [a * b for a, b in combinations(active, 2)]
        for signs in product(*[(-2, 2) if flag else (0,) for flag in present]):
            yield tuple(-a for a in active), signs


def check_prices(n, rows, normalized):
    targets = panels(n)
    seen = set()
    count = 0
    for u, b in rows:
        if not (any(u) or any(b)):
            continue
        count += 1
        scale = 1 if normalized else max(map(abs, u)) or 1
        key = tuple(v // scale for v in u), tuple(v // scale for v in b)
        legal = key in targets and all(v % scale == 0 for v in u + b)
        values, tests = readings(u, b)
        passes = next(violations(values, tests), None) is None
        assert passes == legal, (u, b)
        if passes:
            seen.add(key)
    assert targets == seen
    return count


def check_reallocation():
    n = 4
    winners = panels(n)
    test_count = len(readings(*next(iter(winners)))[1])
    representatives = {}
    # Select each possible violation independently, including overlapping ones.
    for u, b in all_graphs(n):
        for scale in (-1, 1):
            vals, tests = readings(tuple(scale * v for v in u), b)
            for c in violations(vals, tests):
                representatives.setdefault(c, vals)
    for i in range(n):
        u = [0] * n
        u[i] = -3
        for j in range(n):
            if j == i:
                continue
            u[j] = -1
            for k in (0, 1, 2):
                vals, tests = readings(u, (k,) * len(pairs(n)))
                for c in violations(vals, tests):
                    representatives.setdefault(c, vals)
            u[j] = 0
    assert len(representatives) == test_count
    # Row weights are multiplied by four for the strictness calculation.
    trials = 0
    for p in winners:
        price, tests = readings(*p)
        coeff = {}
        for i, v in enumerate(price):
            point = 2 if v == 0 else (4 if v > 0 else 0)
            common = min(point, 4 - point) // 2
            coeff["abs", i] = common
            coeff["pos", i] = 4 - point - common
            coeff["neg", i] = point - common
        for c, row in representatives.items():
            terms = {}
            for i, v in enumerate(row):
                terms["pos", i] = max(v, 0)
                terms["neg", i] = max(-v, 0)
                terms["abs", i] = abs(v)
                assert sum(terms[k, i] * coeff[k, i] for k in ("pos", "neg", "abs")) == (
                    4 * max(v, 0) - v * (2 if price[i] == 0 else 4 * int(price[i] > 0))
                )
            # Unrelated factor slots, including zeros and an arbitrarily large entry.
            for i, value in enumerate((0, 1 + c, 10**20)):
                terms["base", i] = value
                coeff["base", i] = i % 2
            eps = Fraction(1, 10**24)
            debit = eps * sum(terms.values())
            old = sum(value * coeff[key] for key, value in terms.items())
            shifted = {key: coeff[key] + eps / 2 for key in terms}
            assert min(shifted.values()) > 0
            for test in tests:
                assert sum(coeff[k] for k in test) >= 1
            for key in tests[c]:
                terms[key] -= debit
            assert min(terms.values()) >= 0
            category = sum(shifted[key] for key in tests[c]) - Fraction(1, 2)
            assert category > 0
            new = sum(value * shifted[key] for key, value in terms.items())
            assert old == new + debit * category
            trials += 1
    return trials


def check_counts():
    for n in range(3, 500):
        pairs_count = n * (n - 1) // 2
        dim = n + pairs_count
        polygons = pairs_count // 2
        old = 40 * pairs_count
        special = 6 * old + 3 * (1 + 4*n + 3*n*(2*n-1)) + 2*n + 12*pairs_count
        segments = 3*n + 6*pairs_count
        tests = 2*n + 4*pairs_count + 2
        assert special == 288*pairs_count + 23*n + 3 <= 288*dim
        visible_extra = special + 2*old + 16*polygons + 4*segments
        assert visible_extra <= 400*dim
        for s in (dim, dim + 17, n**3, 2**n):
            h = (2*s + polygons - 1) // polygons
            complement = s + 4*polygons*(h+1) + 4*old + 6*segments + 2*tests
            assert complement + 2*s + visible_extra <= 619*s


def check_simplex():
    seen = 0
    for n in range(3, 9):
        for x in product((0, 1), repeat=n):
            if not any(x):
                continue
            z = x.index(1)
            data = [i for i in range(n) if i != z]
            a = data[:2] if all(x) else [x.index(0)]
            assert (x[z] - sum(x[i] for i in a)) ** 2 == 1
            seen += 1
    return seen


if __name__ == "__main__":
    grid = product(range(-2, 3), repeat=3)
    small = ((u, b) for u in grid for b in product(range(-4, 5), repeat=3))
    print("nonzero integer prices on three labels", check_prices(3, small, False))
    print("support and edge sign patterns", sum(
        check_prices(n, all_graphs(n), True) for n in range(2, 7)))
    print("strict reallocations", check_reallocation())
    print("detected nonzero simplex words", check_simplex())
    check_counts()
    print("cost arithmetic through n = 499 passed")
