"""Exact contact and tangent identities for the centered comparison proof."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

from contacts import layer


def edge(i, j):
    return (i, j) if i < j else (j, i)


def verify(r, m, kind):
    n = 12*r
    k = 3*r
    a, b = tuple(range(m)), tuple(range(m, k))
    reserve = [a[:3], b[:3]]
    kept = (a[3:]+b[3:])[:k-6]
    indices = tuple(combinations(range(k), 2))
    data = tuple(combinations(kept, 2))
    assert len(data) == comb(k-6, 2)
    j = 2 if kind == 1 else 0
    h = 1 if kind == 1 else 0
    den = 2*len(a)*(len(a)-1)*len(b)*(len(b)-1)
    values = [(x+y)*den/2 for x, y in zip(layer(r, m, h)[2:], layer(r, m, h+1)[2:])]
    assert all(t.denominator == 1 for t in values)
    assert den < n**4
    assert 4*(len(data)+1)*den < 2*n**8
    baseline = {e: int(values[sum(t >= m for t in e)]) for e in indices}
    low, high = min(baseline.values()), max(baseline.values())
    spread = high-low
    assert 0 < spread <= den
    move = dict.fromkeys(indices, 0)
    for step, (x, y) in enumerate(data, 1):
        u, v = reserve[int(x >= m)][0], reserve[int(y >= m)][1]
        omit = {x, y, u, v}
        ca = j - int(x < m) - int(y < m)
        cb = r-2-ca
        assert 0 <= ca <= len(set(a)-omit)
        assert 0 <= cb <= len(set(b)-omit)
        for i, l, sign in ((x, y, 1), (u, v, 1), (x, u, -1), (y, v, -1)):
            move[edge(i, l)] += sign*step
    assert all(sum(move[edge(i, l)] for l in range(k) if i != l) == 0 for i in range(k))
    assert [move[e] for e in data] == list(range(1, len(data)+1))
    fixed = list(combinations(reserve[0]+reserve[1], 2))
    fixed = [e for e in fixed if all(len(gu) < 3 or not set(gu[:2]) >= set(e)
                                   for gu in reserve)
             and not (e[0] == a[0] and e[1] == b[1])]
    assert all(move[e] == 0 for e in fixed)
    p = min(fixed, key=baseline.get)
    q = max(fixed, key=baseline.get)
    assert baseline[p] < baseline[q]
    lows = {move[e] for e in indices if baseline[e] == low}
    highs = {move[e] for e in indices if baseline[e] == high}
    # The two most separated changes in each tie class also test sign reversals.
    tests = 0
    for i in {min(highs), max(highs)}:
        for j in {min(lows), max(lows)}:
            Y = {e: spread*(move[e]-j) - (i-j)*(baseline[e]-low) for e in indices}
            s = F(Y[p]-Y[q], baseline[p]-baseline[q])
            assert s == j-i
            for e in data:
                assert Y[e]-Y[q]-s*(baseline[e]-baseline[q]) == spread*move[e]
                tests += 1
    return len(data), tests


if __name__ == "__main__":
    cases = [verify(r, m, kind) for r in range(4, 13)
             for m, kind in [(2, 2)] + [(s, 1) for s in range(2, 2*r+1)]]
    print("centers", len(cases), "directions", sum(x for x, _ in cases),
          "coordinate identities", sum(y for _, y in cases))
