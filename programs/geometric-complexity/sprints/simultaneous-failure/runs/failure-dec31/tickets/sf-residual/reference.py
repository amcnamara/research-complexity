"""Finite tests for reference.md. All arrays are tests of the rank and
prediction inequalities only. No feasibility in a geometric lift is assumed.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb


P, T, M = 3, 2, 2
labels = set(range(P))
subsets = [frozenset(i for i in labels if z >> i & 1) for z in range(2**P)]
cols = tuple(product(range(P), product(range(2), repeat=T), range(M)))
histories = tuple(product(product(range(2), repeat=T), repeat=P))


def restrict(row, a):
    return tuple(row[i] for i in a)


def reduction(rows, a, f):
    """Subtract rows to cancel f on a. Track the entire corrected vector."""
    basis = {}
    for v in (*rows, f):
        u = tuple(map(Q, v))
        for c, b in basis.items():
            if u[c]:
                u = tuple(x-u[c]*y for x, y in zip(u, b))
        if v is f:
            return u
        c = next((i for i in a if u[i]), None)
        if c is not None:
            basis[c] = tuple(x/u[c] for x in u)
    raise AssertionError


@lru_cache(None)
def rank(rows, a):
    basis = {}
    for f in rows:
        v = list(map(Q, restrict(f, a)))
        for c, b in basis.items():
            if v[c]:
                v = [x-v[c]*y for x,y in zip(v,b)]
        c = next((i for i,x in enumerate(v) if x), None)
        if c is not None:
            basis[c] = [x/v[c] for x in v]
    return len(basis)


def inc(k, a, b):
    return rank(k, a | b)-rank(k, a)


def fits(f, k, a):
    return rank(k+(f,), a) == rank(k, a)


def basis_rows(rows, a):
    chosen = ()
    for f in rows:
        if not fits(f, chosen, a):
            chosen += (f,)
    return chosen


def part(a, s):
    return frozenset(i for i in a if cols[i][0] in s)


def density(s):
    """Probability of one particular subset, averaged over [1/4,1/2]."""
    k = len(s)
    return 4*sum((-1)**i * comb(P-k,i)*(Q(1,2)**(k+i+1)-Q(1,4)**(k+i+1))
                 / (k+i+1) for i in range(P-k+1))


def check(B):
    n = len(B)
    order = tuple(range(n))
    stages = (order[:n//2], order[n//2:])
    e_pre = e_change = e_amb = e_unique = e_gain = e_raw = 0
    e_parent = 0
    for sig in histories:
        a = frozenset(range(len(cols)))
        old = ()
        g = 0
        losses = {s:0 for s in subsets}
        for h, group in enumerate(stages):
            child = frozenset(i for i in a if cols[i][1][h] == sig[cols[i][0]][h])
            k = old
            for i in group:
                if not fits(B[i], k, child):
                    k += (B[i],)
            fresh = len(k)-len(old)
            g += fresh
            # Force distinct objects even when a row appears in k.
            z = {i:reduction(k, sorted(child), tuple(list(B[i]))) for i in group}
            assert all(not any(restrict(u, child)) for u in z.values())
            for s in subsets:
                wt = density(s)
                ss = part(a,s)
                prev = part(child,s)
                losses[s] += rank(k, ss)-rank(k, prev)
                for j in sorted(labels-s):
                    correct = part(child,{j})
                    wrong = part(a-child,{j})
                    opp = frozenset(i for i in wrong if not any(cols[i][1][h+1:]))
                    picked = basis_rows(tuple(z.values()), opp)
                    e_raw += wt*len(picked)
                    counters = [0,0,0,0]
                    for f in picked:
                        i = next(i for i in group if z[i] is f)
                        assert fits(B[i], k, prev|correct)
                        if fits(B[i], k, ss):
                            tag = 0 if fits(B[i],k,ss|correct|wrong) else 1
                        else:
                            tag = 2 if fits(B[i],k,prev|wrong) else 3
                        counters[tag] += 1
                    early, turning, amb, predicted = counters
                    assert early <= rank(k,ss|correct|wrong)-rank(k,part(child,s)|correct)
                    assert amb <= inc(k,prev,wrong) <= fresh+inc(old,prev,wrong)
                    e_parent += wt*(inc(old,prev,wrong)-inc(old,prev,correct))
                    e_pre += wt*early
                    e_change += wt*turning
                    e_amb += wt*amb
                    e_unique += wt*predicted
                    prev |= correct
            old += tuple(B[i] for i in group)
            a = child
        e_gain += g
        assert all(l <= g for l in losses.values())
        assert g <= rank(B,frozenset(range(len(cols))))
    assert e_parent == 0
    assert e_pre <= 3*P*e_gain
    assert e_change <= 4*n*len(histories)
    assert e_amb <= (P+T)*e_gain
    assert e_unique <= (2*n+2*M)*len(histories)+2*M*(1+(n*T).bit_length())*e_gain
    assert e_raw == e_pre+e_change+e_amb+e_unique
    return e_pre,e_change,e_amb,e_unique


def monotone():
    """Exhaust all increasing events on the training labels."""
    masks = range(2**P)
    total = 0
    for code in range(1 << (2**P)):
        f = [code >> i & 1 for i in masks]
        if any(f[a] > f[a | 1<<j] for a in masks for j in labels):
            continue
        def prob(q):
            return sum(f[i]*q**len(s)*(1-q)**(P-len(s)) for i,s in enumerate(subsets))
        turns = sum(density(s)*(f[a | 1<<j]-f[a]) for a,s in enumerate(subsets)
                    for j in labels if j not in s)
        assert turns <= 4*(prob(Q(1,2))-prob(Q(1,4))) <= 4
        total += 1
    return total


def main():
    assert sum(map(density,subsets)) == 1
    print('Increasing events',monotone())
    results = []
    for m in range(1,33):
        for w in range(m+1):
            assert 1-(1-Q(1,m))**w >= Q(w,2*m)
    for mode in range(4):
        rows = []
        for h in range(T):
            for y, orientation in product(range(M),range(2)):
                def value(j,x,k):
                    z = (k==y)*(x[h]-orientation)
                    if mode == 0:
                        return z
                    if mode == 1:
                        return z if j != y else 0
                    if mode == 2:
                        return z + (k == h)*(j==orientation)*(x[1-h]-1)
                    return int((j+k+h+orientation) % 2 == x[h] and y==k)
                rows.append(tuple(value(j,x,k) for j,x,k in cols))
        results.append(check(tuple(rows)))
        rank.cache_clear()
    means = [sum(case)/len(histories) for case in zip(*results)]
    print('Reference arrays, histories and splits',len(results),len(histories),len(subsets))
    print('Weighted cases',list(map(str,means)))
    assert all(x>0 for x in means)


if __name__ == '__main__':
    main()
