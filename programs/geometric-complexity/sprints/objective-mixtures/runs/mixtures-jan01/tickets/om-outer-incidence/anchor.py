"""Finite anchor span and one-matching restrictions of anchor.md."""
from itertools import combinations, product
from math import comb

from incidence import rank_of_ties


def span(r):
    """The off-anchor unit vectors leave only this principal block."""
    a = list(combinations(range(r), 2))
    rows = []
    for x in a:
        row = {e: 2-r*len(set(e) & set(x))+r*(r-1)*(x == e) for e in a}
        assert sum(row.values()) == 0
        rows.append(row)
    d = comb(3*r, 2)
    assert rank_of_ties(rows)+d-len(a) == d-1


def match(r):
    u = (r-2)//3
    # A relabeling of both bank and anchor is fixed throughout each test.
    labels = [(i*5 + 3) % (3*r) for i in range(3*r)]
    if len(set(labels)) < 3*r:
        labels = list(reversed(range(3*r)))
    anchor = set(labels[:r])
    pin = labels[0]
    pairs = list(zip(labels[r::2], labels[r+1::2]))
    fixed = set(labels[1:r-u-1]) | {pairs[3*u][0], pairs[3*u+1][0]}
    total = 0
    for selected_bits in product([0, 1], repeat=3*u):
        v = {i for i, b in enumerate(selected_bits) if b}
        for s, t in product(range(2), repeat=2):
            first = v | set(range(3*u, 3*u+s+1-t))
            w = {pin} | {pair[int(i not in first)] for i, pair in enumerate(pairs)}
            assert len(w) == r+1 and anchor & w == {pin}
            for a in combinations(range(3*u), u):
                mask = fixed | {pairs[i][0] for i in a}
                assert len(mask) == r and mask.isdisjoint([pin])
                z = len(mask & w)
                j = len(v.intersection(a))
                assert (z-1)*(z-2)//2 == t*(1-s)+(s-t)*j+comb(j, 2)
                total += 1
    return total


if __name__ == "__main__":
    for r in range(3, 16):
        span(r)
    print("13 spans. Direct entries", sum(match(r) for r in [8, 9, 10, 11, 12, 13]))
