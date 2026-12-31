"""Exact, finite checks for the extraction proof. Standard library only."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def cube():
    singletons = pinned = 0
    for n in range(1, 7):
        for k in range(1, n + 1):
            # By permutation symmetry take the first k labels.
            best = n * n
            for coeff in product(range(3), repeat=n):  # twice each cube coefficient
                q = [(n + 1) * a - sum(coeff) for a in coeff]
                gaps = [2 * n - q[i] for i in range(k)]
                assert max(gaps) >= 2 * (k - 1)
                if coeff == (2,) * k + (0,) * (n - k):
                    assert set(gaps) == {2 * (k - 1)}
                best = min(best, max(gaps))
                singletons += k
            assert best == 2 * (k - 1)
            if k == n:
                continue
            for a in range(1, 1 << k):
                active = [i for i in range(k) if a >> i & 1]
                for x in product((0, 1), repeat=n):
                    t = sum(x[i] for i in active)
                    score = sum(x[i] * x[k] for i in active)
                    score -= 2 * sum(x[i] * x[j] for i, j in combinations(active, 2))
                    assert score <= 1
                    assert 1 - score == (1 - t) ** 2 if x[k] else score <= 0
                    pinned += 1
    print(f"moving cube: {singletons} singleton gaps, {pinned} pinned scores")


def moments():
    # Dense orthonormal edge rows from a reflection, scaled by the edge count.
    n, r = 7, 6
    edges = list(combinations(range(n), 2))
    den = len(edges)
    z = [[den * int(i == j) - 2 for j in range(r)] for i in range(den)]
    a = [[[0] * n for _ in range(n)] for _ in range(r)]
    for row, (i, j) in zip(z, edges, strict=True):
        for b, value in enumerate(row):
            a[b][i][j] = a[b][j][i] = value
    g = [[sum(dot(mat[i], mat[j]) for mat in a) for j in range(n)] for i in range(n)]
    assert max(sum(map(abs, row)) for row in g) ** 2 <= 16 * r * den**4  # P = Id
    expected = 0
    for c, d in product(a, repeat=2):
        x = [[dot(ci, dj) for dj in d] for ci in c]
        tr = sum(x[i][i] for i in range(n))
        assert tr == (2 * den**2 if c == d else 0)
        expected += tr**2 + sum((x[i][j] + x[j][i]) ** 2 for i, j in edges)
    first = second = subsets = 0
    for signs in product((-1, 1), repeat=n):
        v = [[signs[i] * dot(mat[i], signs) for mat in a] for i in range(n)]
        first += sum(dot(col, col) for col in v)
        second += sum(dot(x, y) ** 2 for x, y in product(v, repeat=2))
        # Average all three sums on one band of nonzero columns, m = 3.
        band = [i for i in range(n) if den**2 < dot(v[i], v[i]) <= 2 * den**2]
        if len(band) < 3:
            continue
        sample = [0, 0, 0]

        def scores(indices):
            gram = sum(
                dot(v[i], v[j]) ** 2 for i, j in product(indices, repeat=2) if i != j
            )
            sums = [gram, 0, 0]
            for i in indices:
                for j, other in combinations(indices, 2):
                    sums[1 if i in (j, other) else 2] += (
                        dot(v[i], z[edges.index((j, other))]) ** 2
                    )
            return sums

        full = scores(band)
        for choice in combinations(band, 3):
            sample = [x + y for x, y in zip(sample, scores(choice), strict=True)]
            subsets += 1
        for total, part, size in zip(full, sample, (2, 2, 3), strict=True):
            assert part == total * comb(len(band) - size, 3 - size)
    assert first == (1 << n) * 2 * r * den**2
    assert second == (1 << n) * expected
    assert expected <= 4 * r * den**4 + 2 * sum(dot(row, row) for row in g)
    assert subsets > 0
    # Full star, one observation per spoke. G = diag(r,1,...,1).
    # Removing the hub column leaves orthogonal rows. TT' = Id + ss'.
    spokes = 400
    cap = 16 * 20
    assert spokes > 4 * 20 and spokes + 1 > cap
    assert spokes - 1 + cap >= spokes - F(spokes, 4 * cap) >= F(3 * spokes, 8)
    print(
        f"moments: {1 << n} sign words, {subsets} subsets, one clipped {spokes}-spoke star"
    )


def hidden_triple():
    # Three original bits and three stored products. Four more bits stay zero.
    labels = (1, 2, 4, 3, 5, 6)  # bit masks on the primary word
    m, n = len(labels), 10
    pairs = list(combinations(labels, 2))
    assert n * (n + 1) // 2 >= m + 3 * len(pairs)
    legal = 0
    for x in product((0, 1), repeat=n):
        penalty = sum(x[m:])
        for (i, j), z in zip(combinations(range(3), 2), x[3:m], strict=True):
            penalty += x[i] * x[j] - 2 * (x[i] + x[j]) * z + 3 * z
        intended = all(
            x[i] * x[j] == z
            for (i, j), z in zip(combinations(range(3), 2), x[3:m], strict=True)
        ) and not any(x[m:])
        assert penalty >= 0 and (penalty == 0) == intended
        legal += intended
    assert legal == 8
    # Two observations tilt off the anchor edges onto pairs reading the triple.
    t = 8192
    a, b = F(t * t - 1, t * t + 1), F(2 * t, t * t + 1)
    assert a * a + b * b == 1
    tilted = {1: (1, 6), 6: (3, 6)}
    u = {pair: [b if tilted.get(i) == pair else 0 for i in labels] for pair in pairs}
    v = {
        i: [
            (a if h in tilted else 1) * (i == h)
            + sum(u[pair][j] for pair in pairs if i in pair)
            for j, h in enumerate(labels)
        ]
        for i in labels
    }
    scale = F(3, 4)
    assert all(scale < dot(x, x) <= 2 * scale for x in v.values())
    gram = sum((dot(v[i], v[j]) / scale) ** 2 for i in labels for j in labels if i != j)
    costs = [F(0), F(0)]
    for i in labels:
        for pair in pairs:
            costs[int(i not in pair)] += (dot(v[i], u[pair]) / scale) ** 2
    assert gram + 256 * m * m * costs[0] + 256 * m**3 * costs[1] <= F(1, 4)
    # An actual hidden direction in the span of the product face.
    c = 2 * b / (a + b)
    d = {i: F(0) for i in labels}
    d[6], d[1] = c, c * (1 - c / 2)
    delta = {0: F(0), **d, 7: F(1)}
    weights = [
        sum(
            (-1) ** (j.bit_count() - i.bit_count()) * delta[j]
            for j in range(8)
            if i & j == i
        )
        for i in range(8)
    ]
    for mask in range(8):
        assert sum(weights[x] for x in range(8) if x & mask == mask) == delta[mask]
    changes = {pair: delta[pair[0] | pair[1]] for pair in pairs}
    for j in range(m):
        assert 2 * sum(v[i][j] * d[i] for i in labels) == 4 * sum(
            u[pair][j] * changes[pair] for pair in pairs
        )
    assert changes[1, 6] == 1
    scores = []
    for row in range(1, 8):
        w = {i: (1 if i.bit_count() == 1 else -2) * (row & i == i) for i in labels}
        for x in range(8):
            value = sum(w[i] for i in labels if x & i == i)
            assert 1 - value == (1 - (row & x).bit_count()) ** 2
        scores.append(sum(w[i] * d[i] for i in labels))
    # Both signs move, and tightening just the pair bounds enforces |motion| ≤ 1.
    assert min(scores) * t < -1 < 1 < max(scores) * t
    assert max(map(abs, scores)) == 2 * c < 1
    print(
        f"hidden triple: {1 << n} full words, {legal} legal, 56 row scores, max change {2 * c}"
    )


def blocks():
    # Two chosen independent edges, three representatives plus one anchor.
    # All signs and all alternative assignments on five unused labels.
    n, t = 9, 4
    trials = hits = 0
    outcomes = {}
    for state in product(range(-t, t), repeat=n - t):
        block = list(range(t)) + [v if v >= 0 else -1 - v for v in state]
        sign = [1] * t + [1 if v >= 0 else -1 for v in state]

        # Rows supported on selected edges and mixed edges to extra labels.
        def pull(i, j, extra, target):
            return int((i, j) == target) + sum(
                sign[h] * sign[other]
                for h, other in extra
                if tuple(sorted((block[h], block[other]))) == target
            )

        a, b = (0, 1), (1, 2)
        col1 = [pull(*a, ((0, 4), (1, 5), (6, 7)), p) for p in (a, b)]
        col2 = [pull(*b, ((1, 6), (2, 7), (5, 8)), p) for p in (a, b)]
        ok = col1[0] * col2[1] != col1[1] * col2[0]
        if all(h == t - 1 for h in block[t:]):
            assert ok
        trials += 1
        hits += ok
        outcomes[state] = ok
    assert trials > hits >= trials // 16
    # On each fair-bit subcube the alternatives have the prescribed signs.
    least = 2 ** (n - t)
    for alt in outcomes:
        anchor = [t - 1 if v >= 0 else -t for v in alt]
        good = sum(
            outcomes[choice] for choice in product(*zip(alt, anchor, strict=True))
        )
        least = min(least, good)
    assert least * 16 >= 2 ** (n - t)
    print(
        f"determinant: {hits}/{trials} uniform hits, minimum {least}/{2 ** (n - t)} on fair bits"
    )


def frustum():
    # Every edge (x,1) meets each of the chosen endpoint equalities.
    tests = 0
    for dim in range(2, 10):
        for x in product((0, 1), repeat=dim - 1):
            ends = []
            for t in (0, 1):
                z = tuple((1 + t) * bit for bit in x)
                slacks = (t, 1 - t) + tuple(v for zi in z for v in (zi, 1 + t - zi))
                assert min(slacks) == 0
                assert all(slacks[2 + 2 * i + bit] == 0 for i, bit in enumerate(x))
                ends.append(z + (t,))
            assert tuple(b - a for a, b in zip(*ends, strict=True)) == x + (1,)
            tests += 1
    print(f"frustum: {tests} edge directions")


if __name__ == "__main__":
    cube()
    moments()
    hidden_triple()
    blocks()
    frustum()
