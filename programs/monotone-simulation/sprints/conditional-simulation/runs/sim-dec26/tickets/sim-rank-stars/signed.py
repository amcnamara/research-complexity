"""A boundary control for signed degree indicators on a promise."""

from itertools import combinations
from math import comb


def trial(v):
    h = (v + 1) // 2
    pairs = list(combinations(range(v), 2))
    # Shifted signed contributions from the stated list of thresholds.
    val = [sum(d <= k for k in range(h - 2))
           + (2 * h - 3) * (d >= h - 1)
           + sum(d >= k for k in range(h, v)) - (h - 2) for d in range(v)]
    assert val == [d if d >= h - 1 else -d for d in range(v)]
    graphs = positive = 0
    for code in range(1 << len(pairs)):
        deg = [0] * v
        edges = []
        for i, (x, y) in enumerate(pairs):
            if code & (1 << i):
                edges.append((x, y))
                deg[x] += 1
                deg[y] += 1
        high = {x for x in range(v) if deg[x] >= h - 1}
        hh = sum(x in high and y in high for x, y in edges)
        ll = sum(x not in high and y not in high for x, y in edges)
        score = sum(val[d] for d in deg)
        assert score == 2 * (hh - ll)
        accept = len(high) <= h and score >= h * (h - 1)
        assert accept == (len(high) == h and hh == comb(h, 2) and ll == 0)
        graphs += 1
        positive += accept
    print(v, graphs, positive)


if __name__ == "__main__":
    for v in (5, 6, 7):
        trial(v)
