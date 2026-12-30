"""Check the signed certificate and the averaged roots independently, with integers."""
from itertools import combinations
from math import comb


def check(n, s):
    # Each row is a subset of a fixed cycle. Its final edge is absent in the path.
    vertices = range(n)
    pairs = list(combinations(vertices, 2))
    path = [(i, i + 1) for i in range(n - 1)]
    cycle = path + [(0, n - 1)]
    m = comb(n, s)
    scale = m * (s - 1) * (n - s - 1)
    total = shifted = negatives = 0
    patterns = {pair: [0] * 4 for pair in pairs}
    for row in combinations(vertices, s):
        x = set(row)
        k = sum(i in x and j in x for i, j in cycle)
        weight = scale // m + (n - 2) * ((n - 1) * k - s * (s - 1))
        total += weight
        negatives += weight < 0
        for i, j in pairs:
            patterns[i, j][2 * (i in x) + (j in x)] += weight
        slack = s - 1 - sum(i in x and j in x for i, j in path)
        # Independently orient the path to each root. Scale the uniform shift by n.
        entries = sum(i in x and i != r and (i + (1 if i < r else -1)) not in x
                      for r in vertices for i in vertices)
        assert entries == n * slack + n - s
        shifted += weight * entries
    assert total == scale and negatives > 0 and shifted == 0
    for pair, (a, b, c, d) in patterns.items():
        assert min(a, b, c, d) >= 0 and a + b + c + d == scale
        assert (b + d) * n == (c + d) * n == s * scale
        if pair in cycle:
            assert b == c == 0
        else:
            assert d * n * (n - 3) == s * (s - 3) * scale
    return m


if __name__ == "__main__":
    cases = [(n, s) for n in range(6, 13) for s in range(3, n - 2)] + [(24, 3)]
    count = sum(check(n, s) for n, s in cases)
    print(f"{len(cases)} layers, {count} rows, all pair marginals and rooted path identities pass")
