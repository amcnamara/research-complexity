"""Test the projected price identities for three readings over the rationals.

Only subspace calculations and the size counter are used.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from random import Random


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def residual(base, row):
    for x in base:
        c = F(dot(x, row), dot(x, x))
        if c:
            row = [v-c*u for v, u in zip(row, x)]
    return row


def orthogonal(rows):
    base = []
    for x in rows:
        y = residual(base, x)
        if any(y):
            base.append(y)
    return base


def inverse(rows, vanish):
    """Dual unit prices on rows while killing the span of vanish."""
    base = vanish.copy()
    for row in rows:
        u = residual(base, row)
        assert any(u)
        base.append(u)
    prices = []
    for j in range(len(rows)):
        price = [F(0)] * len(rows[0])
        for i, (row, u) in enumerate(zip(rows, base[len(vanish):])):
            step = F((i == j)-dot(price, row), dot(u, row))
            price = [x+step*y for x, y in zip(price, u)]
        assert all(not dot(price, z) for z in vanish)
        assert all(dot(price, y) == (i == j) for i, y in enumerate(rows))
        prices.append(price)
    return prices


def sample(seed, mode):
    rng = Random(seed)
    groups = [list(range(3*i, 3*i+3)) for i in range(8)]
    selectors, payloads, count = groups[:3], groups[3:6], groups[6:]
    # A repeated endpoint denotes a singleton coordinate.
    internal = [list(combinations_with_replacement(g, 2)) for g in groups]
    nuisance = internal + [list(product(a, b))
                           for a, b in combinations(payloads+count, 2)]
    nuisance += [list(product(a, b)) for a in selectors for b in count]
    cells = [list(product(a, b)) for a in selectors for b in payloads]
    count_pairs = [list(combinations(g, 2)) for g in count]
    count_pairs.append(list(product(*count)))
    ordinary = [(i, j) for i in range(18) for j in range(i, 24)]
    rng.shuffle(ordinary)
    assert len(ordinary) % 3 == 0

    if mode == "blocked":
        ordinary = cells[seed] + [e for e in ordinary if e not in cells[seed]]
    triples = [ordinary[i:i+3] for i in range(0, len(ordinary), 3)]
    axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    rotation = [(1, 2, 2), (2, 1, -2), (2, -2, 1)]
    frames = [axes if mode == "coordinate" else rotation for _ in triples]
    if mode == "blocked":
        # The first kernel misses the entire designated all-ones cell sum.
        frames[:3] = [[(1, -1, 0), (1, 1, 0), (0, 0, 1)] for _ in range(3)]
    if mode == "overlap":
        frames[:12] = [[rotation[0]]*3 for _ in range(12)]
    else:
        assert all(dot(a, b) == 0 for frame in frames for a, b in combinations(frame, 2))
    # Orthogonal bases inside each kernel. The reserve adds disjoint unit axes.
    kernels = [[dict(zip(tr, frame[i])) for tr, frame in zip(triples, frames)]
               for i in range(3)]
    reserve = [[{s[i]: 1} for s in count_pairs] for i in range(3)]
    assert len({next(iter(x)) for sub in reserve for x in sub}) == 9

    def restriction(kernel, support):
        return [sum(v.get(e, 0) for e in support) for v in kernel]

    z = [orthogonal(restriction(k, s) for s in nuisance) for k in kernels]
    tests = [[restriction(k, s) for s in cells] for k in kernels]
    span = [rows.copy() for rows in z]
    selected, weight = [], F(0)
    for j in range(len(cells)):
        # Reserve axes have zero pairing with all ordinary cells.
        norms = [sum(F(c*c, 9*sum(a*a for a in v.values()))
                     for c, v in zip(rows[j], k)) for rows, k in zip(tests, kernels)]
        weight += min(norms)
        remainders = [residual(base, rows[j]) for rows, base in zip(tests, span)]
        if all(map(any, remainders)):
            selected.append(j)
            for base, u in zip(span, remainders):
                base.append(u)
    # The ordinary part alone prices cells while annihilating all terms of Z.
    assert weight <= 3*len(selected) + sum(map(len, z))
    for rows, base, extra in zip(tests, z, reserve):
        inverse([rows[i] for i in selected], base)
        # Prices on the reserve witness pairs give the height independently.
        count_rows = [restriction(extra, s) for s in count_pairs]
        units = inverse(count_rows, [])
        height = [x+4*y+4*z for x, y, z in zip(*units)]
        assert all(not any(restriction(extra, s)) for s in cells)
        for size in range(4):
            low, high = size % 2, size // 2
            bits = (low, high, low*high)
            assert sum(q*dot(height, row) for q, row in zip(bits, count_rows)) == size**2
    if mode == "blocked":
        assert seed not in selected
    return len(selected)


if __name__ == "__main__":
    for family in ("coordinate", "rotated", "overlap", "blocked"):
        sizes = [sample(seed, family) for seed in range(4)]
        print(family, "retained", sizes, "unit cell prices", 3*sum(sizes),
              "height tests", 4*3*len(sizes))
