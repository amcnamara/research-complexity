"""Exact checks on prescribed columns and fixed mask contrasts."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def fair(m):
    pools = range(1 << m)
    count = 0
    for h in (1, 2):
        edges = [((1 << h)-1) << i for i in range(0, m-h+1, h)]
        if not edges:
            continue
        # In units of 1/9 to keep the pool sums integral.
        def test(u):
            return sum(9*(-1)**(h-(u & e).bit_count())-9//(3**h) for e in edges)
        scores = list(map(test, pools))
        assert sum((1 << u.bit_count())*scores[u] for u in pools) == 0
        assert sum(1 << u.bit_count() for u in pools) == 3**m
        for w in pools:
            d = sum(9*int(e & w == e)-9//(3**h) for e in edges)
            assert sum(scores[u] for u in pools if w & u == w) == (1 << (m-w.bit_count()))*d
            count += 1
        for cutoff in range(-9*m, 9*m+1):
            lhs = sum(Q(1 << u.bit_count(), 2**m) for u in pools if scores[u] >= cutoff)
            rhs = Q(3, 2)**m * sum(Q(1 << u.bit_count(), 3**m)
                                   for u in pools if scores[u] >= cutoff)
            assert lhs == rhs
    return count


def fixture(r):
    # Fix r-3 core labels. For the remaining three slots take the mean
    # of the one-hit and two-hit layers, then subtract a disjoint layer.
    m = 2*r+3
    a = m//3
    b = m-a
    t = Q(1, 100*m*m)
    masses = [(0, -t), (1, (1+t)/2), (2, (1+t)/2)]
    p = [sum(q*(x if i < a else 3-x) for x, q in masses)/(a if i < a else b)
         for i in range(m)]
    edges = list(combinations(range(m), 2))
    y = {}
    for i, j in edges:
        h = (i < a)+(j < a)
        y[i, j] = sum(q*comb(x, h)*comb(3-x, 2-h) for x, q in masses) / (
            comb(a, h)*comb(b, 2-h))
        assert max(0, p[i]+p[j]-1) <= y[i, j] <= min(p[i], p[j])
    loads = p.copy()
    for i, j in edges:
        loads[i] += y[i, j]
        loads[j] += y[i, j]
    assert loads == [3*v for v in p]
    assert max(loads)*m <= 20
    assert sum(p) == sum(y.values()) == 3
    assert 1-sum(p[:a])+sum(y[i, j] for i, j in edges if j < a) == -t
    discrepancy = (sum(p[:a])-sum(p)/3 + sum(y.values())/9 -
                   sum(y[i, j] for i, j in edges if j < a))
    assert discrepancy == Q(1, 3)+t
    # Round at a coarser scale than in the theorem and test all charges.
    D = max(loads)
    unit = D/(100*m)
    copies = [(i, p[i]//unit, int(i < a)-Q(1, 3)) for i in range(m)]
    pairs = [(i, j, y[i, j]//unit, Q(1, 9)-int(j < a)) for i, j in edges]
    rounded = unit*(sum(h*v for i, h, v in copies)+sum(h*v for i, j, h, v in pairs))
    assert abs(rounded-discrepancy) <= m*m*unit
    degrees = [h for i, h, v in copies]
    for i, j, h, v in pairs:
        degrees[i] += h
        degrees[j] += h
    assert max(degrees) <= 100*m
    return len(pairs)+len(copies)


def exact():
    count = 0
    # Conditional residual bound over true masks by hit counts in U and R.
    for j in range(31):
        for h in range(31):
            c = (j-1)*(j-2)//2
            pos, neg = max(0, 1-j)*h, max(0, j-1)*h
            b = comb(h, 2)
            assert 4*pos <= b+10*c
            assert 99*(9*c-3*(pos-neg)+b) >= 18*(c+pos+neg+b)
            for s in range(h+1):
                assert (j+s-1)*(j+s-2)//2 == c+(j-1)*s+comb(s, 2)
                count += 1
    return count


if __name__ == "__main__":
    print("pool columns", sum(fair(m) for m in range(1, 11)))
    print("triple coefficients", sum(fixture(r) for r in (9, 10, 17, 25, 48)))
    print("pinned identities", exact())
