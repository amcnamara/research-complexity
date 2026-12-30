"""Finite checks for conditional mean loss. All estimates use integer units."""

from itertools import combinations, combinations_with_replacement, product
from math import prod


def middle_bins():
    digits = point_checks = 0
    for bins, width in ((2, 4), (4, 4), (8, 8), (16, 4)):
        for cut, a in product(range(bins), range(width * bins)):
            if a // width == cut:
                continue
            for j in range(width // 4, width * 3 // 4):
                q = cut * width + j
                c = 2 * q + 1 - 2 * a
                assert (c > 0) == (a // width < cut) and abs(c) >= width // 2
                digits += 1
    # Rounded outputs include both endpoints and the midpoint.
    # Enumerate all sets of up to half as many predictions as patterns.
    for k in (1, 2, 3):
        answers = list(product(range(3), repeat=k))
        targets = list(product((0, 2), repeat=k))
        for m in range(1, 2 ** (k - 1) + 1):
            for outputs in combinations(answers, m):
                worst = [min(sum(abs(x - y) for x, y in zip(t, a))
                             for a in outputs) for t in targets]
                assert sum(worst) >= len(targets) - m
                point_checks += 1
    return digits, point_checks


def check_shattering():
    # Every family of 4-bin tuples of a single parity on two banks.
    # Also test every family of 8-bin tuples of a single fixed parity.
    count = 0
    for h, parity in ((4, (0, 0)), (4, (0, 1)), (4, (1, 0)),
                      (4, (1, 1)), (8, (0, 1))):
        tuples = list(product(*(range(z, h, 2) for z in parity)))
        cuts = [list(range(z + 1, h - 1, 2)) for z in parity]
        for bits in range(1, 1 << len(tuples)):
            rows = [v for i, v in enumerate(tuples) if bits >> i & 1]
            sh = [1, 0, 0]
            for j in (1, 2):
                for idx in combinations(range(2), j):
                    for c in product(*(cuts[i] for i in idx)):
                        traces = {tuple(v[i] < x for i, x in zip(idx, c)) for v in rows}
                        sh[j] += len(traces) == 2**j
            assert len(rows) <= sum(sh)
            count += 1
    return count


def encode(a, length, base, theta):
    """Return a partition into leaves and the charged internal node count."""
    leaves = []
    internal = 0
    g = len(a)

    def visit(start, depth, values):
        nonlocal internal
        width = 1 << (length - depth)
        if not values:
            return
        if depth == length or (1 << depth) >= (1 << base) * (1 + len(values)) ** theta:
            leaves.append((start, width, len(values)))
            return
        internal += 1
        mid = start + width // 2
        visit(start, depth + 1, [x for x in values if x < mid])
        visit(mid, depth + 1, [x for x in values if x >= mid])

    visit(0, 0, a)
    assert internal <= g * (base + 2 * theta)
    assert sum(z[2] for z in leaves) == g
    return leaves


def intervals(leaves, q):
    # Only the stored leaf records are available to the decoder.
    lo = uncertain = 0
    for start, width, size in leaves:
        if start + width <= q + 1:
            lo += size
        elif start <= q:
            uncertain += size
    return lo, lo + uncertain


def check_control():
    banks = queries = 0
    for length, groups, base, theta in ((4, 3, 2, 1), (4, 4, 2, 2),
                                         (6, 2, 1, 2), (7, 2, 2, 1)):
        n = 1 << length
        for a in combinations_with_replacement(range(n), groups):
            enc = encode(a, length, base, theta)
            total = 0
            for q in range(n):
                l, r = intervals(enc, q)
                assert l <= sum(x <= q for x in a) <= r
                total += (1 + r - l)**theta
                queries += 1
            assert (total - n) * (1 << base) <= n * groups
            banks += 1
    return banks, queries


def joint_lists():
    count = misses = 0
    for groups, length, t, m, theta in ((3, 7, 2, 2, 1), (4, 7, 2, 3, 1),
                                          (2, 6, 2, 1, 2), (2, 5, 3, 5, 1)):
        n = 1 << length
        base = (t * groups - 1).bit_length()
        for step in (0, 1, 4, n // groups):
            a = [tuple(sorted((u * step + j * 3) % n for u in range(groups)))
                 for j in range(t)]
            data = [encode(v, length, base, theta) for v in a]
            sizes = [[1 + hi - lo for lo, hi in (intervals(d, q) for q in range(n))]
                     for d in data]
            moment = lost = 0
            for s in product(*sizes):
                p = prod(s)
                moment += p**theta
                lost += p > m
                count += 1
            assert moment == prod(sum(z**theta for z in s) for s in sizes)
            assert lost * (m + 1)**theta <= moment <= 3 * n**t
            misses += lost
    assert misses > 0
    return count, misses


def coarse_grid():
    checks = 0
    for r, w in ((4, 3), (8, 2), (16, 1)):
        n = r * w
        for query in product(*(range(i*w, (i+1)*w) for i in range(r))):
            for a, b in combinations(range(n), 2):
                if b - a < 4*w:
                    continue
                assert any(a+w <= q <= b-w for q in query)
                checks += 1
    return checks


def budget():
    checks = 0
    for m in range(1, 258):
        k = (2*m - 1).bit_length()
        t = 2*k
        assert 9**t <= 8**t * (m+1)
        for g, u in product((1, 2, 3, 10, 128, 3000), (0, 1, 4, 20, 64, 201)):
            base = (8*g - 1).bit_length()
            theta = 1
            while (m+1)**(theta-1) < (1 << u)*g*t:
                theta += 1
            scale = 1 << base
            assert (scale + g)**t * g*t * (1 << u) <= scale**t * (m+1)**theta
            checks += 1
    return checks


if __name__ == "__main__":
    print("gap tests and fractional lists", middle_bins())
    print("families", check_shattering())
    print("sorted banks and interval readings", check_control())
    print("joint queries and overflows", joint_lists())
    print("grid separations and moment budgets", coarse_grid(), budget())
