"""Rational adverse tests for the fixed common-winner mixture display only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def order():
    # Toy local levels. First increments are positive integers, later ones
    # can be maximally adverse. Test real-valued estimates on exact grids.
    m, e, H = F(1, 8), F(1, 4), 2
    C = 145  # equality in the margin bound
    assert (2+e)*H + e*m == C*e*m
    qs = [1, 2, 1, 3]
    levels = []
    for first in range(4):
        for lead in [1, H*qs[first]]:
            for signs in product([-1, 1], repeat=3-first):
                a = [0]*first + [lead]
                for j, sign in enumerate(signs, first + 1):
                    a.append(qs[j]*(C*a[-1]+sign*H))
                levels.append(a)
    cols = {tuple(F(0) for _ in qs)}
    for i, a in enumerate(levels):
        alt = [levels[(i+7) % len(levels)], [0]*4]
        for b in alt:
            for t in (m, F(1, 2), 1-m, F(1)):
                cols.add(tuple(t*x+(1-t)*y for x, y in zip(a, b)))

    def key(v):
        j = next((i for i, x in enumerate(v) if x), len(qs))
        return (-j, v[j] if j < len(qs) else 0)

    tests = 0
    for x, y in combinations(sorted(cols, key=key), 2):
        for a, b in zip(x, y):
            assert a <= (1+e)*b
            if b:
                assert a + e*m <= (1+e)*b
            tests += 1
    return len(cols), tests


def box(r, n):
    core = set(range(r-2))
    pairs = list(combinations(range(r-2, 3*r), 2))[:n+1]
    assert len(pairs) == n+1
    for i, a in enumerate(pairs):
        mask = core.union(a)
        for j, b in enumerate(pairs):
            assert comb(len(mask.intersection(b)), 2) == (i == j)
    # The negative readings are zero, w_(i+1)-w_i for 0 <= i < n,
    # and -w_n. The uniform tail has full support on all masks.
    gap = F(1, 5)
    e = gap/(4*n)
    c = e/32
    t = [c**j for j in range(1, n+1)]
    alpha = t[-1]/(4*n)
    tau = t[-1]*e/8
    base = tau*F(comb(r, 2), comb(3*r, 2))

    def target(z):
        u = [v*x-base for v, x in zip(t, z)]
        w0 = 1-tau-sum(u)
        assert w0 > F(1, 2) and min(u) > 0
        freq = [w0+base] + [v+base for v in u]
        assert all(x > y for x, y in zip(freq, freq[1:]))
        return freq[1:]

    rows = [target([F(1) if i == j else e for j in range(n)]) for i in range(n)]
    count = 0
    for z in product([gap, F(1)], repeat=n):
        col = target(z)
        for v, w, x in zip(t, col, z):
            assert 0 < alpha/v < 1 and (alpha/v)*w == alpha*x
        b = e*sum(z)/(1+(n-1)*e)
        a = [(x-b)/(1-e) for x in z]
        coeff = [alpha*u/v for u, v in zip(a, t)]
        assert min(coeff) > 0 and sum(coeff) < 1
        for row, x in zip(rows, z):
            assert sum(u*v for u, v in zip(row, coeff)) == alpha*x
            count += 1
    return 2**n, 2*count


if __name__ == "__main__":
    print("columns and ordered level inequalities", order())
    for r, n in [(2, 8), (3, 10)]:
        print("r, levels, corners, entries in both directions", r, n, *box(r, n))
