"""Exact small tests of the interval, tie and sampled-rank controls."""
from itertools import product
from random import Random


def interval_checks():
    tied = 0
    # Two nonaggregate coordinates. All 441 central prices in this display.
    for x, y in product(range(-10, 11), repeat=2):
        w = (x, y, 4)
        terms = [(4 * w[i] - c * w[2], i, c)
                 for i in range(2) for c in range(-10, 11)]
        assert [(i, c) for z, i, c in terms if z == 0] == [(0, x), (1, y)]
        t = sum(max(z, 0) for z, _, _ in terms)
        assert max(t + x, t + y) - t == max(x, y)
        assert (t+x == t+y) == (x == y)
        tied += (x == y)
    for r in range(1, 13):
        # Scale the center and thresholds by 400*r. Probe a box via unit steps.
        a = [400*r + 4*(i+1) for i in range(r)]
        prices = [4*a[0] - 8] + [4*x + 8 for x in a]

        def differences(v):
            values = [sum(max(4*x-c*y, 0) for x in v for c in range(-10, 11))
                      for y in prices]
            return [b-a0 for a0, b in zip(values, values[1:])]

        base = differences(a)
        for i in range(r):
            moved = a.copy()
            moved[i] += 1
            delta = [b-a0 for b, a0 in zip(differences(moved), base)]
            assert delta == [-4 * (i == j) for j in range(r)]
    return tied


def subsets(n):
    for mask in range(1 << n):
        yield {i for i in range(n) if mask & (1 << i)}


def double_difference(matrix):
    # Keep rows 1..M-1 and columns 0..M-2. Apply a first difference on both sides.
    m = len(matrix)
    def entry(i, j):
        return matrix[i][j] if i > 0 and j < m-1 else 0
    return [[entry(i+1, j) - entry(i, j) - entry(i+1, j+1) + entry(i, j+1)
             for j in range(m-1)] for i in range(m-1)]


def cuts(m, rng):
    # Twelve cyclic permutations. Check expansion directly for these small sizes.
    edges = [(i, (i+t) % m) for t in range(12) for i in range(m)]
    sets = [{i, j, m+a} for a, (i, j) in enumerate(edges)]
    scale = 8 * 2**m
    weight = [1 << i for i in range(m)]
    weight += [-sum(1 << v for v in {i, j}) for i, j in edges]
    n = len(weight)
    samples = [{i} for i in range(n)]
    for side in subsets(m):
        if len(side) <= m//2:
            assert 2*len({i for i, j in edges if i in side and j not in side}) >= len(side)
        tail = {m+a for a, (i, _) in enumerate(edges) if i in side}
        samples.extend((side, side | set(range(m, n)), side | tail,
                        side | (set(range(m, n)) - tail),
                        side | {i for i in range(m, n) if rng.randrange(2)}))
    tests = largest = 0
    for side in samples:
        k = min(len(side), n-len(side))
        if not k:
            continue
        split = [group for group in sets if group & side and group - side]
        assert k <= 27*len(split)
        # Smaller sets first only to exercise larger triangular witnesses.
        used, parts = set(), []
        for group in sorted(split, key=len):
            if used.isdisjoint(group):
                used |= group
                x = sum(weight[i] for i in group & side)
                y = sum(weight[i] for i in group - side)
                assert x == -y and x != 0
                parts.append(x)
        assert 1296*len(parts) >= k
        values = sorted(sum(parts[i] for i in mask) for mask in subsets(len(parts)))
        M = len(values)
        assert len(set(values)) == M <= 2**m
        h = [[scale*max(i-j, 0) for j in values] for i in values]
        assert all(h[i][i] == 0 for i in range(M))
        d = double_difference(h)
        broken = double_difference([[x + rng.choice((-1, 1)) for x in row] for row in h])
        for i, row in enumerate(d):
            assert row[i] == scale*(values[i+1]-values[i])
            assert sum(abs(x) for x in row) == row[i]
            assert all(abs(x-y) <= 4 for x, y in zip(row, broken[i]))
            assert 2*broken[i][i] > sum(abs(x) for x in broken[i])
        largest = max(largest, M)
        tests += 1
    return tests, largest


if __name__ == "__main__":
    print("central outer ties", interval_checks())
    for size in (3, 4, 6):
        print("vertices, cut trials, max triangular size", size, cuts(size, Random(size)))
