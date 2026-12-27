"""Finite checks of split.md and shared.md. No circuit minimization or oracle."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import isqrt
from random import Random


def ceil_log(x):
    assert x > 0
    return (x - 1).bit_length()


def grid(vmax, m):
    """Conservative integer roundings of the proof's packing parameters."""
    v = vmax - 20 * m
    h = v.bit_length() - 1
    b = ceil_log(h + 1)
    rb = h - 3 * b
    rows = 1 << rb
    groups = (v >> rb) - 16 * (h + 1)
    size = 2 * ((h - 9 * b) // 2)
    cols = groups * size
    cb = ceil_log(cols)
    assert groups > 0 and size > 0 and cols % 2 == 0
    assert rb + cb + 1 + 3 <= m - 1 and 2 * cb + 3 <= m - 1
    prep = 2 * (rb + cb) * (rows + cols) + (cols << size)
    full = prep + rows * (groups + 1)
    half = prep + (rows // 2) * (groups + 1)
    assert full <= v
    return rows * cols, half + 20 * m


def gates(power):
    # Only gate counts and logarithms of cardinalities are materialized.
    ell = 2**20
    s = 1 << ell
    m = 16 * ell if power else 1 << (ell // 2)
    assert (s == 1 << (m // 16)) if power else (s == m * m)
    for fixed in (False, True):
        t = s // 6 if fixed else s // isqrt(ell)
        r = s // 8 if fixed else t // 2
        u = (s - t - 8) // 2
        w, _ = grid(t, m)
        p, half = grid(u, m)
        assert t + 2 * u + 8 <= s and t + u + 4 < s
        assert 2 * t + u + half + 12 < s
        assert 2 * t + 2 * u + 12 <= s + t + 4

        def log_upper(x):
            return ceil_log(x + 1) + (x + 1) * (4 + ceil_log(m + x + 2))

        # Pay generously for all choices of cost and address, and d_E <= 1 + M^3.
        margin = 16 * (ell + 1) + 2 * ceil_log(m) + 32
        assert w + p > log_upper((s + r) // 2) + margin
        assert w + 2 * p > log_upper(s - r) + margin
        assert 2 * w + 2 * p > log_upper(s + r) + margin
        assert p > 3 * m + margin
        assert w + 2 * p <= log_upper(s)
        print("gate checks", "power" if power else "quadratic",
              "linear" if fixed else "shrinking", "OK")


def recovery():
    # Addresses have t and nine other bits. The final three are spare.
    # Singleton integer bits name arbitrary independent data symbols.
    def payload(z, side):
        a, b = (0, 2) if side == 0 else (2, 4)
        if any(z[i] != z[a] for i in range(9) if i not in range(a, b + 2)):
            return 0
        if z[b] == z[b + 1]:  # Used complementary strings 01 and 10.
            return 0
        return 1 << (8 * side + 4 * z[a] + 2 * z[a + 1] + z[b])

    assert set(range(2, 4)).isdisjoint(range(4, 6))
    checked = 0
    for cross in (False, True):
        data = []
        for t, *z in product((0, 1), repeat=10):
            w = 2 * (z[0] ^ z[2]) + (z[1] ^ z[2])
            shared = 1 << (16 + 4 * t * cross + w)
            private = payload(z, t)
            data.append(((t, *z), shared, private, shared ^ private))
        for i, v in product(range(10), (0, 1)):
            half = [x for x in data if x[0][i] == v]
            visible = {a for _, a, b, _ in half if not b}
            assert visible == {a for _, a, _, _ in half}
            assert len(visible) == (8 if cross and i else 4)
            payloads = [y ^ a for _, a, b, y in half if b]
            assert len(payloads) == len(set(payloads)) == 8
            assert all(x.bit_count() == 1 for x in payloads)
            if i:
                assert sum(x < 256 for x in payloads) == 4
            checked += 1
    print("cofactor recovery", checked, "halves OK")


def switch(d):
    rng = Random(10_000 + d)
    s = 16
    costs = [11] * (2 * d) + [12] * (2 * d) + [0, 1, 4, 5, 6, 11, 12, 15, 16, 17]
    n = len(costs)
    pairs = list(product(range(n), repeat=2))

    def homogeneous(i):
        return (costs[i], i // d if i < 4 * d else 4)

    def allowed(x, y):
        return max(costs[x], costs[y]) < s or x == y and costs[x] <= s

    def forced(x, y):
        return costs[x] + costs[y] + 4 <= s or x == y and costs[x] <= s

    def group(x, y):
        return x < 2 * d and 2 * d <= y < 4 * d

    # The predicate is synthetic. These labels only exercise the cost-cell logic.
    actual, protected, bad = set(), set(), set()
    cells = defaultdict(list)
    for x in range(n):
        protected.update((x, y) for y in (x, n - 1 - x, rng.randrange(n)))
    for x, y in pairs:
        cells[homogeneous(x), homogeneous(y)].append((x, y))
        if group(x, y):
            same = x // d + 2 == y // d
            if same or rng.randrange(6 * d) == 0:
                actual.add((x, y))
            if same and rng.randrange(6 * d) == 0:
                bad.add((x, y))
        elif forced(x, y) or allowed(x, y) and rng.randrange(7) == 0:
            actual.add((x, y))

    low = actual & protected
    for block in cells.values():
        free = [x for x in block if x not in protected]
        low.update(free[:sum(x in actual for x in free)])
        assert len(low.intersection(block)) == len(actual.intersection(block))

    H = [[1 - 2 * ((x & y).bit_count() % 2) for y in range(d)] for x in range(d)]
    for i, j in product(range(d), repeat=2):
        assert sum(a * b for a, b in zip(H[i], H[j])) == d * (i == j)
    high, altered = low.copy(), actual.copy()
    exceptions = flips = 0
    for x, y in product(range(d), repeat=2):
        diag = {(x, y + 2 * d), (x + d, y + 3 * d)}
        off = {(x, y + 3 * d), (x + d, y + 2 * d)}
        assert diag <= actual and diag <= low
        if (diag | off) & protected or diag & bad or off & actual or off & low:
            exceptions += 1
        elif H[x][y] == -1:
            for table in (high, altered):
                table.difference_update(diag)
                table.update(off)
            flips += 1
    assert exceptions * 2 < d * d and flips > 0

    def margins(table):
        return (Counter((x, costs[y]) for x, y in table),
                Counter((costs[x], y) for x, y in table))

    assert margins(high) == margins(low)
    assert margins(altered) == margins(actual)
    for table in (actual, low, high, altered):
        assert not ((table ^ actual) & protected)
        assert all(allowed(*k) for k in table)
        assert all(k in table for k in pairs if forced(*k))
        assert Counter((costs[x], costs[y]) for x, y in table) == Counter(
            (costs[x], costs[y]) for x, y in actual)
    assert len(altered ^ actual) == len(high ^ low) == 4 * flips
    for table in (high, altered):
        for reply in (True, False):
            score = sum(H[x % d][y % d] * (1 if x // d + 2 == y // d else -1)
                        for x in range(2 * d) for y in range(2 * d, 4 * d)
                        if ((x, y) in table) == reply)
            assert (score if reply else -score) >= 2 * d * d - 4 * exceptions
    print("order", d, "exceptions", exceptions, "switched", flips, "OK")


def matchings():
    # One excluded tile of an order-eight sign test. Sample
    # order-four minors by counting even and odd permutations directly.
    d, k = 8, 4
    square = range(2 * d)
    edges = set()
    for row, col in product(square, repeat=2):
        i, j = row % d, col % d
        opposite = (i & j).bit_count() % 2 == 1 and (i, j) != (1, 1)
        if (row // d != col // d) == opposite:
            edges.add((row, col))
    assert len(edges) == 2 * d * d and 16 / d <= d - k
    # Swapping two selected rows must flip the signed count.
    perms = [(perm, (-1) ** sum(perm[i] > perm[j] for i in range(k) for j in range(i+1, k)))
             for perm in permutations(range(k))]
    sets = list(combinations(square, k))
    rng = Random(41)
    for reply in (True, False):
        def excess(rows, cols):
            return sum(sign for perm, sign in perms
                       if all(((rows[i], cols[perm[i]]) in edges) == reply for i in range(k)))

        peak = 0
        for _ in range(1600):
            rows, cols = rng.choice(sets), rng.choice(sets)
            score = excess(rows, cols)
            assert score == -excess((rows[1], rows[0], *rows[2:]), cols)
            peak = max(peak, abs(score))
        assert peak > 1
        print("matching excess", reply, "sample maximum", peak)


if __name__ == "__main__":
    gates(False)
    gates(True)
    recovery()
    matchings()
    for order in (8, 16, 32, 64, 128):
        switch(order)
