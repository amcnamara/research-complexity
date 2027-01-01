"""Check common zero ranks in moment coordinates and the edge support test."""
from itertools import combinations
from math import comb


def rank_mod(rows):
    basis = {}
    for values in rows:
        row = [z % 1009 for z in values]
        while any(row):
            j = next(i for i, z in enumerate(row) if z)
            if j not in basis:
                t = pow(row[j], -1, 1009)
                basis[j] = [t*z % 1009 for z in row]
                break
            row = [(a-row[j]*b) % 1009 for a, b in zip(row, basis[j])]
    return len(basis)


def clique(mask):
    return frozenset(combinations(sorted(mask), 2))


def check(r):
    k = 3*r
    pairs = list(combinations(range(k), 2))
    a = set(range(r))
    d = len(pairs)
    # Row coefficients scaled by r(r-1). Each endpoint is in the kernel.
    for s in range(r+1):
        b = set(range(r-s, 2*r-s))
        rows = []
        for edge in set(pairs) - (clique(a) | clique(b)):
            rows.append([int(p == edge) for p in pairs])
        for t in (1, 2, 3):
            for v0 in combinations(range(k), t):
                v = set(v0)
                if len(v & a) in (1,2) and len(v & b) in (1,2):
                    rows.append([2-r*((i in v)+(j in v))+r*(r-1)*(i in v and j in v)
                                 for i,j in pairs])
        assert rank_mod(rows) == d - (1 if s == r else 2)
    masks = [clique(m) for m in combinations(range(k),r)]
    assert rank_mod([[int(e in m) for e in pairs] for m in masks]) == d
    print("size", r, "dimension", d, "overlap tests", r+1)
    if r <= 3:
        total = 0
        for i,j in combinations(range(len(masks)),2):
            g = masks[i] | masks[j]
            assert [n for n,m in enumerate(masks) if m <= g] == [i,j]
            total += 1
        assert total == comb(len(masks), 2)
        print("two-clique supports", total)


if __name__ == "__main__":
    for size in (2,3,4):
        check(size)
