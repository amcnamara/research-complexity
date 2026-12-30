"""Exact binary prices for the tree and its complement. No numerical tolerances."""
from itertools import combinations, product
from math import comb, factorial

from readouts import exact_rank


def labels(n):
    if n == 0:
        yield ()
        return
    for p in labels(n - 1):
        for j in range(max(p, default=-1) + 2):
            yield p + (j,)


def components(n, present):
    ids = list(range(n))
    for v, w in present:
        a, b = ids[v], ids[w]
        if a != b:
            ids = [a if i == b else i for i in ids]
    return len(set(ids))


def mobius(values, m):
    y = values.copy()
    for i in range(m):
        for s in range(1 << m):
            if s & (1 << i):
                y[s] -= y[s ^ (1 << i)]
    return {s: a for s, a in enumerate(y) if a}


def weights(n):
    edges = list(combinations(range(n), 2))
    m = len(edges)
    p, r = [], []
    for s in range(1 << m):
        present = [e for i, e in enumerate(edges) if not s & (1 << i)]
        p.append(components(n, present) - 1)
        r.append(comb(s.bit_count() + 1, 2))
    q = [a - b for a, b in zip(r, p)]
    predicted = {}
    for part in labels(n):
        k = len(set(part))
        if k >= 2:
            mask = sum(1 << i for i, (u, v) in enumerate(edges) if part[u] != part[v])
            assert mask not in predicted and mask.bit_count() >= n - 1
            predicted[mask] = (-1) ** k * factorial(k - 2)
    assert mobius(p, m) == predicted
    q_weights = mobius(q, m)
    if n >= 4:
        assert all(q_weights[s] == -a for s, a in predicted.items())
        assert len(q_weights) == len(predicted) + m + comb(m, 2)
    print(f"K{n}: {len(p)} price subsets, {len(predicted)} nonzero multicut coefficients")
    return p, q, r


def masks(indices):
    xs = [0]
    for i in indices:
        xs += [x + (1 << i) for x in xs]
    return xs


def splits(n, values):
    m = comb(n, 2)
    ranks = []
    for red in combinations(range(m), m // 2):
        rows = masks(red)
        cols = masks(set(range(m)) - set(red))
        rp, rq, rr = (exact_rank([[vals[i | j] for j in cols] for i in rows])
                      for vals in values)
        assert abs(rp - rq) <= rr <= 3
        ranks.append((rp, rq))
    print(f"K{n}: {len(ranks)} balanced splits, min ranks P,Q = "
          f"{tuple(map(min, zip(*ranks)))}")


def anchors():
    # Four vertices per anchor: red choice, blue choice, red wire, blue wire.
    allowed = ((0, 1), (1, 2), (0, 2), (0, 1, 2))
    k = 3
    n = 4 * k + len(allowed)
    fixed = [(4 * i + j, 4 * i + j + 1) for i in range(k) for j in range(3)]
    choices = {}
    for blocks in labels(k):
        for x in product(*allowed):
            key = blocks + tuple(blocks[j] for j in x)
            choices[key] = x
    family = sorted(choices, key=lambda p: -len(set(p)))

    def selected(key, side):
        wires = [(4 * i + 2 + side, 4 * j + 2 + side) for i, j in combinations(range(k), 2)
                 if key[i] == key[j]]
        return wires + [(4 * choices[key][v] + side, 4 * k + v) for v in range(len(allowed))]

    red = [selected(key, 0) for key in family]
    blue = [selected(key, 1) for key in family]
    red_edges = set(e for r in red for e in r)
    blue_edges = set(e for b in blue for e in b)
    assert not (red_edges & blue_edges or set(fixed) & (red_edges | blue_edges))
    assert max(len(red_edges), len(blue_edges)) <= comb(n, 2) // 2
    table = [[components(n, fixed + a + b) - 1 for b in blue] for a in red]
    assert exact_rank(table) == len(family) - 1

    def refines(x, y):
        return all(x[i] != x[j] or y[i] == y[j] for i, j in combinations(range(len(x)), 2))

    zeta = [[int(refines(x, y)) for y in family] for x in family]
    coeff = [(-1) ** j * factorial(j - 2) if j > 1 else 0
             for j in (len(set(y)) for y in family)]
    assert table == [[sum(a * b * c for a, b, c in zip(r, s, coeff))
                      for s in zeta] for r in zeta]
    print(f"K{n}: {len(family)} anchor partitions, rank {exact_rank(table)}")


if __name__ == "__main__":
    for size in range(3, 7):
        data = weights(size)
        if size <= 5:
            splits(size, data)
    anchors()
    # The positive part of one separated gap need not have small rank.
    assert exact_rank([[max(i - j + 1, 0) for j in range(32)] for i in range(32)]) == 32
