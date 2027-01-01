"""Fixed-mask controls for positions.md. No comparison graph is evaluated."""
from itertools import combinations, product
from math import comb
from checks import loss
from refit import basis


def centres(r, u, spare):
    k = 3*r
    d = comb(k, 2)
    h = d-1-u-comb(u, 2)-int(spare)
    F = list(range(2, k-u))
    U = set(range(k-u, k))
    pairs = list(combinations(range(k), 2))
    a, b = F[:2]
    A = {0, a, b, *F[2:r-1]}
    B = {1, a, b, *F[r-1:2*r-4]}
    rest = sorted(set(F) - A - B)
    C = {0, *rest, *F[:r-1-len(rest)]}
    assert len(A) == len(B) == len(C) == r
    assert A & B == {a, b}
    assert A | B | C == set(range(k-u))
    def tight():
        for row in combinations(range(k), r):
            R = set(row)
            if not R & {0, 1} or len(R & (U | {0, 1})) > 2:
                continue
            if spare and min(U) in R and 0 not in R:
                continue
            yield R, [int(i in R and j in R) for i, j in pairs]
    rows = basis(tight())
    assert len(rows) == h
    masks = [R for R, _ in rows] + [A]*(3*h) + [B]*(3*h) + [C]*h
    counts = [sum(i in R and j in R for R in masks) for i, j in pairs]
    assert len(masks) == 8*h < 10*d
    assert counts[pairs.index((a, b))] >= 6*h
    assert max(v for e, v in zip(pairs, counts) if e != (a, b)) <= 5*h
    assert min(sum(i in R for R in masks) for i in range(k-u)) >= h
    print(r, u, spare, h, max(counts), len(masks))


def positions():
    total = empty = 0
    for names in [(None, 8, 3, None, 2), (1, 7, 6, 3, 4), (None,)*5]:
        for mask in combinations(range(9), 3):
            p = [int(i in mask) for i in names]
            for bits in product(range(3), repeat=5):
                U = [i for i, b in enumerate(bits) if b == 1]
                W = [i for i, b in enumerate(bits) if b == 2]
                I = U+W
                j = len({names[i] for i in I} & set(mask))
                f = loss(0, 1, j)
                assert f == 1-sum(p[i] for i in I)+sum(p[i]*p[t] for i, t in combinations(I, 2))
                miss = not any(p[i] for i in U)
                trace = sum(p[i] for i in W)
                assert f >= int(miss)*loss(0, 1, trace)
                # Deletion is by position, even for a padded empty slot.
                assert sum(loss(0, 1, j-p[i]) for i in I) == (len(I)-2)*f+2-j
                total += 1
                empty += (j == 0)
    print("position tests", total, "misses", empty)


if __name__ == "__main__":
    for r, u in [(4, 3), (5, 4), (6, 6)]:
        for spare in [False, True]:
            centres(r, u, spare)
    positions()
