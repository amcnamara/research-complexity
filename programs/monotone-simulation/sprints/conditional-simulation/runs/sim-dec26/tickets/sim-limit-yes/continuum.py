"""Exact adverse test over a continuum of no masses. Run python3 -B continuum.py.

Use one sign coordinate, unit address probabilities and a uniform clip.
Allow the unassigned background to move separately at every cell but
require it to be shared by both lists. All arithmetic is rational.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb


def columns(G, d, m):
    P = 1 << d
    n = G*(P-1)
    # The last two types are slack and unassigned. The latter uses
    # a free background, and has no weight in the target distribution.
    target = [F(1, 2*m)]*n + [1-F(n, 2*m), F(0)]
    rows = []
    for g in range(G):
        for t in range(P):
            lists = [[], []]
            for j in range(G):
                for level in range(d):
                    span = P >> level
                    for a in range(0, P, span):
                        first = F(int(t >= a)+int(t >= a+span), 2)
                        second = F(int(t >= a+span//2))
                        for row, bit in zip(lists, (first, second)):
                            row.append(bit if j == g else F(int(j < g)))
            for row in lists:
                row.extend([F(int(g > 0)), F(0)])
            rows.append([(r, sum(a*b for a, b in zip(r, target))) for r in lists])
    return rows


def roots(cells, r, clips):
    # h=(1-z)/clips. Minimize sum of h+max(h, |f-b|) for f in {f+, f-}.
    # Its center of symmetry, the midpoint of the two f's, is a minimizer.
    # Project onto [-r,1-z]. Enumerate all knots of the resulting cost.
    out = {F(0), F(1)}
    for pair in cells:
        def lines(z):
            h = (1-z)/clips
            a, c = [v-z*w for v, w in pair]
            mid = (a+c)/2
            yield mid+r
            yield mid-(1-z)
            for f in (a, c):
                for b in (-r, mid, 1-z):
                    yield f-b-h
                    yield f-b+h
        for x, y in zip(lines(F(0)), lines(F(1))):
            if x*y < 0:
                out.add(x/(x-y))
    return sorted(out)


def optimize(rows, counts, clips):
    u = sum(counts)
    r = F(counts[-1], u)
    cells = [[(sum(x*n for x, n in zip(row, counts))/u, target)
              for row, target in pair] for pair in rows]

    def value(z):
        h = (1-z)/clips
        score = F(0)
        for pair in cells:
            a, c = [v-z*w for v, w in pair]
            mid = (a+c)/2
            b = max(-r, min(mid, 1-z))
            for f in (a, c):
                score += max(0, h+f-b) + max(0, h-f+b)
        return score/(8*len(cells))

    points = roots(cells, r, clips)
    costs = [value(x) for x in points]
    for i, (x, y) in enumerate(zip(points, points[1:])):
        assert 2*value((x+y)/2) == costs[i] + costs[i+1], (counts, x, y, costs)
    best = min(costs)
    return best, best < min(costs[0], costs[-1]), len(points), points[costs.index(best)]


def main():
    cases = interior = knots = ties = 0
    for G, d, m, clips in ((1, 1, 1, 7), (2, 1, 3, 23), (1, 2, 4, 47),
                           (3, 1, 4, 53), (1, 2, 4, 7)):
        n = G*((1 << d)-1)
        rows = columns(G, d, m)
        walk = sum(F(comb(d, i)*abs(d-2*i), 1 << d) for i in range(d+1))
        floor = min(F(1, 4*clips), walk/(64*m))
        worst = []
        for u in range(1, m+1):
            for sample in combinations_with_replacement(range(n+2), u):
                counts = [sample.count(j) for j in range(n+2)]
                best, strict, num, where = optimize(rows, counts, clips)
                if (G, d, m, clips, sample) == (3, 1, 4, 53, (3, 4)):
                    assert strict and (best, where) == (F(1, 170), F(32, 85))
                assert best >= floor > 0
                cases += 1
                interior += strict
                knots += num
                worst.append(best)
        assert optimize(rows, [1]*n+[2*m-n, 0], clips)[0] == 0
        ties += 1
        print((G, d, m, clips), "minimum through m", min(worst), "bound", floor)
    assert (cases, interior, knots, ties) == (412, 317, 4597, 5)
    print("populations, strictly interior improvements, knots, ties", cases, interior, knots, ties)


if __name__ == "__main__":
    main()
