"""Exact checks of the physical price variations and the separate counting step."""
from collections import defaultdict
from itertools import product
from math import prod

from grid import P, Q, R, arrays, bits, categories, cells, wins


def price(mu, row, word, varied):
    # In quarters. Each varied entry goes from 1 to 5/4.
    u, y = word[:P], word[P:]
    weight = lambda a, j: 4 + int((a, j) == varied)
    prefix = lambda j, s: sum(weight(a, j) for a in range(s))
    penalty = 4 * (2 * P * Q + 1)
    value = -penalty * sum((1-u[a])*u[b] for b in range(P) for a in range(b))
    if row < R:
        tags = mu[row * Q:(row + 1) * Q]
        A = [sum(max(0, prefix(j, s) - prefix(j, tags[j])) for j in range(Q))
             for s in range(P + 1)]
        value -= sum((A[a+1] - A[a]) * bit for a, bit in enumerate(u))
    else:
        level = row - R + 1
        value -= penalty * sum(bit != (a < level) for a, bit in enumerate(u))
        tags = [level] * Q
    for j, bit in enumerate(y):
        value += bit * (sum(weight(a, j) * u[a] for a in range(P)) - prefix(j, tags[j]))
    return value


def variations():
    directions = list(product(range(P), range(Q)))
    rows = {}
    for mu, l, x in product(arrays, categories, bits):
        vals = [price(mu, l, x, entry) for entry in [None] + directions]
        assert all(t <= 0 and (t == 0) == wins(mu, l, x) for t in vals)
        # Negative of price changes. Column-independent constants cancel below.
        rows[mu, l, x] = [vals[0] - v for v in vals[1:]]
    checks = 0
    for tag, mu in product(arrays, repeat=2):
        for (l, j), level, other in zip(cells, tag, mu):
            x = tuple(int(a < level) for a in range(P)) + tuple(
                int(level > k) for k in tag[l*Q:(l+1)*Q])
            x1 = x[:P+j] + (1,) + x[P+j+1:]
            d = R + level - 1
            z = [rows[mu, s, word] for s, word in [(l, x1), (l, x), (d, x1), (d, x)]]
            actual = [a - b - c + e for a, b, c, e in zip(*z)]
            assert actual == [int(k == j) * ((a < other) - (a < level)) for a, k in directions]
            checks += 1
    print("weighted scores, full vector identities", len(rows)*(len(directions)+1), checks)


def splitting():
    # Abstract example of (18) only. Two slots per cell and nontrivial threshold.
    # A slot with column 1[tag < h] is used if mu >= h, and conversely.
    # Keep selected thresholds in the first part; the other terms are the residual.
    thresholds = list(product(range(len(cells)), range(2, P+1)))
    classes = total = 0
    for mask in product((False, True), repeat=len(thresholds)):
        groups = defaultdict(list)
        for mu in arrays:
            key = tuple((s, mu[c] >= h)
                        for s, (c, h) in enumerate(thresholds) if mask[s])
            groups[key].append(mu)
        S = mask.count(False)  # disjoint missing unit differences per length group
        N = len(cells)
        for key, group in groups.items():
            fixed = group[0]
            ds = [len({u[c] for u in group}) for c in range(N)]
            assert sum(d-1 for d in ds) <= S
            assert len(group) <= prod(ds)
            assert len(group)*N**N <= (N+S)**N
            for s, high in key:
                c, h = thresholds[s]
                assert all((u[c] >= h) == high for u in group)
            for u in group:
                assert all(mask[s] is False or (u[c] >= h) == (fixed[c] >= h)
                           for s, (c, h) in enumerate(thresholds))
            classes += 1
        total += 1
    print("two-part tests, classes", total, classes)


if __name__ == "__main__":
    variations()
    splitting()
