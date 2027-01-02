"""Exact tests of repeated diagonal shifts in fixed-size mask moments."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def observed(r, masks, uniform):
    k = 3*r
    rows = [[F(uniform) for _ in range(k)] for _ in range(k)]
    for a, weight in masks:
        assert len(a) == len(set(a)) == r and weight > 0
        for i, j in combinations(sorted(a), 2):
            rows[i][j] += weight
            rows[j][i] += weight
    for i, row in enumerate(rows):
        row[i] = (sum(row) - row[i])/(r-1)
    return rows


def diagonal(rows, labels, h):
    """Only the observed moment entries enter the test."""
    *active, ref = labels
    assert len(active) > 2*h
    a = {(i, j): rows[i][j]-rows[ref][j] for i in active for j in active}
    count = 0
    while True:
        pivot = next(((i, j) for i in active for j in active if i != j and a[i, j]), None)
        if pivot is None:
            break
        if count == h:
            return None, count
        i, j = pivot
        active = [v for v in active if v not in pivot]
        a = {(u, v): a[u, v]-a[u, j]*a[i, v]/a[i, j] for u in active for v in active}
        count += 1
    d, freq = Counter(a[i, i] for i in active).most_common(1)[0]
    if freq*2 <= len(active):
        return None, count
    return d, count


def positive_residual(s):
    n = 3**s
    r, k = 2*n, 6*n
    groups = [list(range(g*n, (g+1)*n)) for g in range(6)]
    h = 15+3*s
    L = 16*(1 << h)
    masks = [(u+v, L+(1 << j)) for j, (u, v) in enumerate(combinations(groups, 2))]
    for a, b in product(range(s), range(3)):
        mask = [i for i in range(k) if i//(3**a) % 3 == b]
        masks.append((mask, 1 << len(masks)))
    assert len(masks) == h
    offset = 2**257+1
    rows = observed(r, masks, offset)
    assert len({rows[i][i] for i in range(k)}) == k
    minimum = min(rows[i][j] for i, j in combinations(range(k), 2))
    assert minimum >= L+offset
    d, pivots = diagonal(rows, list(range(k)), h)
    assert d*(r-1)/(k-r) == offset and pivots <= h
    # The alternative minimum-entry subtraction gives a strict violation.
    trans = range(0, k, n)
    mass = sum(rows[i][j]-minimum for i, j in combinations(range(k), 2))*2/(r*(r-1))
    single = sum(rows[i][i]-F((k-1)*minimum, r-1) for i in trans)
    inside = sum(rows[i][j]-minimum for i, j in combinations(trans, 2))
    assert mass-single+inside < -L
    return k, h, pivots


def independent_shifts():
    rng = Random(121)
    checks = pivots = 0
    for h in (1, 2, 4, 7):
        r = 2*h+3
        k = 3*r
        pad = list(range(r-1))
        blocks = [list(range(start, start+r-1)) for start in (r-1, 2*r-2)]
        weights = (7, 2**129+3)
        base = [(pad+[i], w) for block, w in zip(blocks, weights) for i in block]
        for trial in range(12):
            uniform = 0 if trial == 0 else 2**trial+17
            rest = [(rng.sample(range(k), r), 1 << (50*i)) for i in range(trial % (h+1))]
            rows = observed(r, base+rest, uniform)
            delta, p = diagonal(rows, pad, h)
            assert delta*(r-1)/(k-r) == uniform
            pivots += p
            for block, w in zip(blocks, weights):
                d, p = diagonal(rows, block, h)
                assert d-delta == w
                pivots += p
            checks += 3
    return checks, pivots


def parity():
    r, k = 10, 30
    seen = []
    for tag in (0, 1):
        masks = [(list(range(6, r+3))+[2*i+b for i, b in enumerate(bits)], 3)
                 for bits in product(range(2), repeat=3) if sum(bits) % 2 == tag]
        rows = observed(r, masks, 31)
        seen.append(rows)
        d, p = diagonal(rows, list(range(k)), 4)
        assert d*(r-1)/(k-r) == 31 and p <= 4
    assert seen[0] == seen[1]


def boundary():
    # At m=2h, two genuine arrays have the same rectangular contrasts.
    for h in range(1, 6):
        m = 2*h
        r, ref = m+1, 2*m
        pad = list(range(ref+1, ref+r-1))
        plus = [(pad+[j, m+j], 1) for j in range(m)]
        minus = [([ref, m+j]+[i for i in range(m) if i != j], 1) for j in range(m)]
        a = observed(r, plus[:h], 0)
        b = observed(r, plus+minus[h:], 0)
        assert a != b
        for i, j in product(range(m), repeat=2):
            for rows in (a, b):
                assert rows[i][m+j]-rows[ref][m+j] == int(i == j < h)


if __name__ == "__main__":
    parity()
    boundary()
    print("known components, pivots", independent_shifts())
    print("positive clean arrays (k, cap, pivots)", [positive_residual(s) for s in (2, 3)])
