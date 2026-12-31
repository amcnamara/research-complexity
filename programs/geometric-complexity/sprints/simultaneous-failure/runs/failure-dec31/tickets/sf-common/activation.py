"""Exact local checks with the rank helpers pinned by portfolio.py."""
from itertools import product
from fractions import Fraction as Q
from portfolio import (histories, cols, subsets, labels, rank, inc, fits, part,
                       reduction, basis_rows, matrix, index, context, T)


def late_support():
    # Select rows using future bits. Reveal just the augmenting basis indices
    # before comparing the two candidate increments. The decoder sees only
    # a flag for the specific row, not the other selected rows.
    hints, increments, groups = {}, {}, set()
    events = nontrivial = 0
    for sig in histories:
        B = matrix(index(sig))
        J = tuple(tuple(4*h+i for i in range(4)
                        if i != 2*sig[2][1] + sig[h][1]) for h in range(T))
        groups.add(J)
        old, basis = (), ()
        a = frozenset(range(len(cols)))
        stages = []
        for h, group in enumerate(J):
            child = frozenset(i for i in a if cols[i][1][h] == sig[cols[i][0]][h])
            prev_basis = basis
            for i in group:
                if not fits(B[i], tuple(B[j] for _,j in basis), child):
                    basis += ((h,i),)
            K = tuple(B[j] for _,j in basis)
            old += tuple(B[i] for i in group)
            assert rank(old,child) == rank(K,child)
            z = {i: reduction(K,sorted(child),tuple(list(B[i]))) for i in group}
            stages.append((a,child,group,K,z,tuple(B[j] for _,j in prev_basis)))
            a = child
        for train in subsets:
            for h,(a,child,group,K,z,old_K) in enumerate(stages):
                test = part(child,train)
                for j in sorted(labels-train):
                    ctx = (context(sig,train,h,j),basis)
                    C = [frozenset(i for i in part(a,{j}) if cols[i][1][h] == v)
                         for v in (0,1)]
                    new = tuple(inc(old_K,test,q) for q in C)
                    assert increments.setdefault(ctx,new) == new
                    v = sig[j][h]
                    opp = frozenset(i for i in C[1-v] if not any(cols[i][1][h+1:]))
                    pivots = basis_rows(tuple(z.values()),opp)
                    for f in pivots:
                        i = next(i for i in group if z[i] is f)
                        if fits(B[i],K,part(a,train)):
                            continue
                        assert fits(B[i],K,test|C[v])
                        if not fits(B[i],K,test|C[1-v]):
                            assert hints.setdefault((ctx,i),v) == v
                            nontrivial += 1
                    test |= C[v]
                    events += 1
    assert len(groups)>1 and nontrivial>0
    print("adaptive supports, cell tests, unique pivots",len(groups),events,nontrivial)


def payment():
    count = 0
    for w in product(range(9), repeat=4):
        if sum(w)!=8:
            continue
        for keep in product((0,1),repeat=4):
            discarded = sum(a for a,b in zip(w,keep) if not b)
            if not any(b and a>=1 for a,b in zip(w,keep)):
                assert discarded>=4
            count += 1
    print("discards",count)
    cases = 0
    for n in range(1,5):
        for J in product((0,1),repeat=n):
            # The displayed entries on the diagonal and earlier rows
            # are forced. Later rows may have signed changes.
            K = [i for i in range(n) if J[i]]
            for lower in product((-1,0,1),repeat=len(K)*(len(K)-1)//2):
                vals = iter(lower)
                rows = tuple(tuple(next(vals) if i>j else
                                   (Q(i+1,8) if i==j else 0) for j in K) for i in K)
                assert rank(rows,tuple(range(len(K)))) == len(K)
                cases += 1
    print("triangular minors",cases)


if __name__ == "__main__":
    late_support()
    payment()
