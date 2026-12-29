"""Exact adverse checks of the correlation depth reduction. Use python3 -B."""

from fractions import Fraction
from itertools import product
from math import comb


def normal(weights, size):
    """Single prices have keys (i,i). Pair prices have keys (i,j), i<j."""
    a = list(weights) + [-(1 << j) for j in range(size)]
    return {(i, j): -(1 if i == j else 2) * a[i] * a[j]
            for j in range(len(a)) for i in range(j + 1)}


def extend(bits, weights, size):
    value = sum(x * w for x, w in zip(bits, weights, strict=True))
    assert 0 <= value < 2**size
    return bits + tuple((value >> i) & 1 for i in range(size))


def score(prices, bits):
    return sum(c * bits[i] * bits[j] for (i, j), c in prices.items())


def coordinate_comparisons():
    # One gate max(0, price) for every coordinate. Fixing the final bits
    # would leave all comparisons on the kept coordinates tied at zero.
    n = 16
    budget = n + comb(n, 2)
    size = (2 * n * budget).bit_length()
    m = n - size
    assert m == 3
    w = (1, 2, 3)
    u = normal(w, size)
    assert len(u) == budget and all(u.values())
    plain = {(i, i): -1 for i in range(m, n)}
    assert all(plain.get((i, j), 0) == 0 for (i, j) in u if j < m)
    for x in product((0, 1), repeat=m):
        assert score(u, extend(x, w, size)) == 0
    print("All", budget, "coordinate comparisons separated, retaining", m, "bits")


def grid_boundary():
    # B distinct visible comparisons cover the entire grid of size 2B.
    # The last of 2B+1 candidate weights alone escapes. No bias is needed.
    n, budget = 7, 4
    size = (2 * n * budget).bit_length()
    assert n - size == 1
    survivors = []
    for w in range(2 * budget + 1):
        u = normal((w,), size)
        values = []
        for j in range(budget):
            r = 2 * j
            value = (2 * u[0, 0] + (2 * r + 1) * u[0, 1]
                     + 2 * r * (r + 1) * u[1, 1])
            assert value == -2 * (w - r) * (w - r - 1)
            values.append(value)
        if all(values):
            survivors.append(w)
    assert survivors == [2 * budget]
    print("Escaping one-variable weights", survivors)


def layer_example():
    # The old support is max(0, hidden, direct, direct + p00).
    # An actual constant maximum and a repeated slot occur before pruning.
    n = 24
    budget = sum(comb(s, 2) for s in (2, 3, 2, 3))
    size = (2 * n * budget).bit_length()
    m, k = n - size, n - 2 * size
    assert (budget, size, m, k) == (8, 9, 15, 6)

    def net(p):
        first = max(0, p[0, 0])
        hidden = 4 * p[m, m] - p[m + 1, m + 1]
        tied = max(0, hidden, hidden)
        const = max(2, -1)
        direct = p[0, 0] - p[1, 1]
        outer = max(tied + const - 2 - first, direct, direct)
        result = first + outer
        assert result == max(0, hidden, direct, direct + p[0, 0])
        return result

    # Enumerate paths in the actual DAG. One path skips every first maximum.
    pred = {"a": ("p",), "b": ("p",), "c": ("constant",), "h": ("p",),
            "outer": ("a", "b", "c", "h"), "out": ("a", "outer")}

    def paths(node):
        if node not in pred:
            yield (node,)
        for parent in pred.get(node, ()):
            for prefix in paths(parent):
                yield prefix + (node,)

    first = {"a", "b", "c"}
    old = first | {"outer"}
    routes = list(paths("out"))
    assert ("p", "h", "outer", "out") in routes
    assert max(len(old.intersection(path)) for path in routes) == 2
    assert max(len((old - first).intersection(path)) for path in routes) == 1

    # At the first normal, every outer slot ties. Both possible visible
    # slopes are needed. The hidden direction remains tied for every weight.
    first_weights = (1,) * m
    u = normal(first_weights, size)
    step = Fraction(1, 8)
    assert net(u) == 0
    assert 4 * u[m, m] == u[m + 1, m + 1]
    directions = list(product(range(-2, 3), repeat=3))
    for a, b, c in directions:
        p = dict(u)
        for key, change in [((0, 0), a), ((1, 1), b), ((0, 1), c)]:
            p[key] += step * change
        # Retaining only the first tied slot would always give zero.
        assert (net(p) - net(u)) / step == max(0, a - b)
    assert any(a > b for a, b, _ in directions) and any(a < b for a, b, _ in directions)

    # In the smaller space both strict outcomes can be forced. Check the
    # two successive directional restrictions directly on the original DAG.
    checked = 0
    for pair in ((1, 2), (2, 1)):
        weights = pair + (1,) * (k - 2)
        v = normal(weights, size)
        for x in product((0, 1), repeat=k):
            y = extend(x, weights, size)
            z = extend(y, first_weights, size)
            assert score(u, z) == score(v, y) == 0
        outer_step = Fraction(1, 2**20)
        base = dict(u)
        for ij, val in v.items():
            base[ij] += outer_step * val
        val0 = max(0, v[0, 0] - v[1, 1])
        assert (net(base) - net(u)) / outer_step == val0
        for a, b, c in directions:
            p = dict(base)
            for key, change in [((0, 0), a), ((1, 1), b), ((0, 1), c)]:
                p[key] += outer_step * step * change
            expected = a - b if val0 else 0
            assert (net(p) - net(base)) / (outer_step * step) == expected
            checked += 1
    print("Bypass, signed reuse and ties checked on", len(directions), "first and",
          checked, "second directions")


def endpoint():
    # A lineality space, an affine equality x+s=1 and exactly two
    # inequalities x,s >= 0. Use a different free t for each lifted bit.
    points = [(0, 1, -13), (1, 0, 29)]
    assert all(x + s == 1 and min(x, s) >= 0 for x, s, _ in points)
    rectangles = []
    for i in range(2):
        rows = {0} | ({1} if points[1][i] == 0 else set())
        cols = {x for x in (0, 1) if points[x][i] > 0}
        rectangles.append(set(product(rows, cols)))
    assert set.union(*rectangles) == {(0, 0), (0, 1), (1, 0)}
    print("One remaining bit, two inequalities, empty row covered")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    coordinate_comparisons()
    grid_boundary()
    layer_example()
    endpoint()
