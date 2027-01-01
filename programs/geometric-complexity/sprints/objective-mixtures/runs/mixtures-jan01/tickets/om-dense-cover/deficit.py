"""Finite checks for the signed activity and partial-spanning estimates."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as F


def activity():
    # A row space consists of coordinates copying one of three
    # independent values. A few labels are zero throughout.
    tests = 0
    for pairs in range(1,7):
        for seed in range(31):
            rows = [((i*i+(seed+3)*i+seed**2) % 7 + seed) % 4 for i in range(2*pairs)]
            # Integers -1,0,1 suffice to witness a nonvanishing group
            # under equations of equality, opposition or zero.
            initial = list(product((-1,0,1), repeat=3))
            initial = {tuple(((0,)+x)[k] for k in rows) for x in initial}
            rank = len(set(rows)-{0})
            assert 3**rank == len(initial)
            live = finish = 0
            for sig in product((-1,1),repeat=pairs):
                pool = set(initial)
                for i,s in enumerate(sig):
                    a,b = 2*i,2*i+1
                    yes = any(x[a] or x[b] for x in pool)
                    pos = {x for x in pool if x[a] == x[b]}
                    neg = {x for x in pool if x[a] == -x[b]}
                    if yes:
                        assert 3*min(len(pos),len(neg)) <= len(pool)
                    live += int(yes)
                    pool = pos if s == 1 else neg
                finish += sum(any(x[i] or x[i+1] for x in pool)
                              for i in range(0,2*pairs,2))
                tests += 1
            assert finish <= live <= 2*rank*2**pairs
    return tests


def partners():
    # Zero earlier coefficients, repeated pivots on the same
    # partner labels in every tested row. Their span is common
    # across all rows and correlated with the residual form.
    tested = 0
    for b in range(2,5):
        cols = set(combinations(range(b),2)) | {(j,j) for j in range(b)}
        for length in range(1,6):
            masks = Counter(frozenset(a) for a in product(range(b),repeat=length))
            high = set(range(b))
            left = holes = 0
            for Y,f in masks.items():
                holes += (b-len(Y))*f
                for seen,g in masks.items():
                    V = {(i,j) for i,j in cols if not ((i in seen and j in Y)
                                                     or (j in seen and i in Y))}
                    loss = sum(sum(i in seen2 and j in Y or j in seen2 and i in Y
                                   for i,j in V) for seen2 in ({k} for k in high))
                    assert 2*loss >= len(V)-b*(b-len(Y))
                    left += len(V)*f*g
                    tested += 1
            rho = F(2*b-1,2*b)
            assert F(holes,b**length) <= b*rho**length
            assert F(left,b**(2*length)) <= 2*b*b*rho**length
    return tested


if __name__ == "__main__":
    print("sign lists:", activity())
    print("correlated joint support pairs:", partners())
