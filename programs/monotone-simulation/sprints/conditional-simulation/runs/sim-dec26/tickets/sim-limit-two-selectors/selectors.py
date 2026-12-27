"""Exact checks of the placement comparison. Run python3 -B selectors.py."""
from fractions import Fraction as F
from itertools import product
from math import comb


def tables():
    cases = lost = 0
    for a, b, c, d, t in product(range(-3, 4), range(-3, 4), range(-3, 4),
                                  range(-3, 4), range(11)):
        p = F(t, 10)
        A = p*a+(1-p)*c
        B = p*b+(1-p)*d
        avg = p*max(a, b)+(1-p)*max(c, d)
        regret = (p*max(0, b-a)+(1-p)*max(0, d-c) if A >= B else
                  p*max(0, a-b)+(1-p)*max(0, c-d))
        assert avg-max(A, B) == regret
        cases += 1
        lost += min(max(a, b), max(c, d)) > 0 >= max(A, B)
    return cases, lost


def correction():
    # Both offsets and both no maximizers may differ.
    grid = list(product(range(5), range(5)))
    cases = 0
    for a, b in product(grid, repeat=2):
        yes = [a, b]
        no = [(1, 0), (0, 2), (0, 0)]
        def margin(Y, N):
            ceilings = [max(col) for col in zip(*N)]
            return min(max(t-c for t, c in zip(row, ceilings)) for row in Y)

        gap = margin(yes, no)
        for signs in product((-1, 1), repeat=4):
            def corrected(rows, err):
                return [tuple(8*x+o+s for x, o, s in zip(row, (3, 11), err))
                        for row in rows]
            Y = corrected(yes, signs[:2])
            N = corrected(no, signs[2:])
            assert abs(margin(Y, N)-8*gap) <= 2
            if gap > 0:
                # Shift yes down one and no up one as a worst empirical error.
                thresholds = [max(col)+3 for col in zip(*N)]
                assert all(any(t-1 >= c for t, c in zip(row, thresholds)) for row in Y)
                assert not any(t+1 >= c for row in N for t, c in zip(row, thresholds))
            cases += 1
    return cases


def mixture(P):
    # Integrate Bin(P,p) over p uniform on [5/32,7/32] by differentiating
    # Pr[Bin(P+1,p) > k]. Keep a common integer denominator.
    def tails(a):
        out = []
        total = 0
        for k in range(P+1, 0, -1):
            total += comb(P+1, k)*a**k*(32-a)**(P+1-k)
            out.append(total)
        return out[::-1]
    vals = [v-u for v, u in zip(tails(7), tails(5))]
    scale = 2*(P+1)*32**P
    assert sum(vals) == scale and min(vals) > 0
    assert sum(i*a for i, a in enumerate(vals))*16 == 3*P*scale
    return [F(v, scale) for v in vals]


def cut():
    # Check the count subproblem, without conditioning on G.
    # Offset i labels the inserted input, t labels the position in its clip.
    P, n = comb(32, 2), 3
    probs = mixture(P)
    q = 3*P//16
    low, high = sum(probs[:q-n+1]), sum(probs[q+1:])
    assert min(low, high) > F(1, 3)
    checks = 0
    for i, t in product(range(n+1), range(4)):
        first = second = F(0)
        for k, v in enumerate(probs):
            z = k+i
            # Subtract join and fixed source offsets from the clip start.
            start = 2*P
            outside = start+t-z
            small = outside >= start-q
            large = z >= q+1
            assert small == (z <= q+t)
            assert small or large
            if k <= q-n:
                assert small
            if k > q:
                assert large
            first += v*small
            second += v*large
            checks += 1
        assert max(first, second) < F(3, 4)
        assert max(first, second) >= F(1, 2)
    return checks, round(float(low), 6), round(float(high), 6)


if __name__ == "__main__":
    print("two-row mixtures and losses of strict coverage", *tables())
    print("branch and empirical threshold comparisons", correction())
    print("count checks and masses of the two filters", *cut())
