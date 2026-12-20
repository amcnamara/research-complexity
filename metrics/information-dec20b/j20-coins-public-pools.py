"""Exact public pool checks. One column of the data at a time."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import prod


def projections():
    # Denominator 12 includes all one-letter masses from both previous blocks.
    n, den = 4, 12
    signs = list(product((-1, 1), repeat=n))
    pairs = list(combinations_with_replacement(range(n), 2))
    states = []
    for outcomes in product((0, 1), repeat=n):
        for s in signs:
            plus = sum(x for x, b in zip(outcomes, s) if b == 1)
            minus = sum(x for x, b in zip(outcomes, s) if b == -1)
            u = [b*(plus-minus) for b in s]
            states.append((outcomes, u+[u[i]*u[j] for i, j in pairs]))
    count = 0
    for p in product((0, 3, 4, 6, 12), repeat=n):
        accum = [0]*(n+len(pairs))
        for outcomes, v in states:
            wt = prod(a if x else den-a for a, x in zip(p, outcomes))
            for i, x in enumerate(v):
                accum[i] += x*wt
        norm = den**n * len(signs)
        assert accum[:n] == [a*norm//den for a in p]
        assert accum[n:] == [(sum(p)*norm//den if i == j else
                               2*p[i]*p[j]*norm//den**2) for i, j in pairs]
        count += len(states)
    return count


def block(counts):
    rows = []
    for k, total in enumerate(counts, 1):
        sets = list(combinations(range(4), k))
        assert total % len(sets) == 0
        rows.extend([tuple(F(int(i in s), k) for i in range(4))
                     for s in sets] * (total//len(sets)))
    return rows


def check_blocks():
    low, high = block((4,0,108,0)), block((0,48,0,64))
    for j in range(4):
        for indices in combinations_with_replacement(range(4), j):
            def moment(rows):
                return sum(prod(r[i] for i in indices) for r in rows)
            assert moment(low) == moment(high)
    for rows, expected in [(low, 0), (high, F(1,448))]:
        n = len(rows)
        assert n == 112
        q = [prod(r) for r in rows]
        assert sum(q)/n == expected
        masses = [sum(r[a] for r in rows) for a in range(4)]
        for m in (1,2,7,213):
            # Compute second moment both by pair type and full ordered sum.
            u = F(1,m)
            total = F(0)
            for i, x in enumerate(rows):
                for j, y in enumerate(rows):
                    raw = masses if i == j else [2*a*b for a, b in zip(x,y)]
                    total += prod(u*z+(1-u)*a*b for z, a, b in zip(raw, x, y))
            diag = sum(prod(u*z+(1-u)*a*a for z, a in zip(masses, x)) for x in rows)
            assert total == diag + (1+u)**4*(sum(q)**2-sum(x*x for x in q))
            assert total/n**2-expected**2 <= (1+n*u)**4/n+((1+u)**4-1)*expected**2


if __name__ == "__main__":
    print("probability arrays × signs × outcomes", projections())
    check_blocks()
    print("matched degree-three blocks, eight second moments")
    for j in range(10, 20):
        n, m = 2**(4*j), 128*2**(3*j)
        assert 4*m < n
        v = (1+F(n,m))**4/n + (1+F(1,m))**4-1
        assert 3*1024**2*v < 1
    print("ten sublinear budget checks")
