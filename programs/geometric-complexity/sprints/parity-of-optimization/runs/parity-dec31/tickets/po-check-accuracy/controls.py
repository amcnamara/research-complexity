"""Fixed structural checks for the two-bit apex and the published pair fixture.

Run from the repository root with python3 -B. No working copy of the
reviewed ticket is imported. No graph or target output is synthesized.
"""

from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
import sys


REV = "3383abdb236b32a7d2bcea2534994f72bce66141"
PARENT = "programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers"
DIGEST = {
    "replay": "5366334db20aea0a69db1a0c9ba93d371e40b7d1f56471388e256a1aa5440965",
    "mirrors": "00506b0d4f17e348a93c629880d74b96d63b8dfdd2592c6bd88b3d6c1a27a649",
    "precision": "6d70a4e88b61ea53c8e348069290c156bb4cb0e805d42d6a4869013287fe0e50",
}
I = range(4)
SIGNS = (-1, 1)
EPS = F(1, 2)


def dot(x, y):
    assert len(x) == len(y)
    return sum(a*b for a, b in zip(x, y))


def cut_vertices(m):
    # In the basis H_x = e-c_x the cut is a box with one corner
    # removed. Every new vertex lies on an old edge.
    cap = sum(m)-1
    for v in product(*[(0, side) for side in m]):
        if sum(v) <= cap:
            yield v
        for i in I:
            h = cap-sum(v)+v[i]
            if 0 < h < m[i]:
                yield v[:i]+(h,)+v[i+1:]


def apex_test():
    # In order 00, 10, 01, 11. The corresponding change of price
    # coordinates is triangular with diagonal 1,-1,-1,-1.
    H = ((1, 0, 0, 0), (1, -1, 0, 0), (1, 0, -1, 0), (1, -1, -1, -1))
    prices = list(product((-1, 0, 1, 2), repeat=4))
    for a, b, c, d in prices:
        w = (a, a-b, a-c, b+c-a-d)
        assert tuple(dot(h, w) for h in H) == (a, b, c, d)
    fixtures = list(product((0, 1, 2), repeat=4))
    # Four NONLATTICE controls for the unit jump premise.
    fixtures.extend(tuple(F(1, 2) if i == j else 1 for i in I) for j in I)
    good = failures = empty = 0
    for m in fixtures:
        # Remove the common translations of the maximum segments and
        # of the two base polytopes. R is the residual support candidate.
        def residual(y):
            return sum(z*max(a, 0) for z, a in zip(m, y)) - max(min(y), 0)

        q = set(cut_vertices(m))
        assert bool(q) == (sum(m) >= 1)
        empty += not q
        holds = bool(q)
        for y in prices:
            if q:
                val = max(dot(v, y) for v in q)
                assert val <= residual(y)
                holds &= val == residual(y)
        for i in I:
            # One simple wall at zero. Other word gaps are strict.
            left, center, right = [residual(tuple(t if j == i else 2 for j in I))
                                   for t in (-1, 0, 1)]
            assert right - 2*center + left == m[i]-1
        assert holds == (min(m) >= 1)
        if F(1, 2) in m:
            assert min(m) > 0 and not holds
            failures += 1
        else:
            good += holds
    assert (good, failures, empty) == (16, 4, 1)
    print("81 integral boxes, identities", good, "empty cuts", empty,
          "fractional failures", failures, "prices per box", len(prices))


def grid_test(mirrors):
    # Replay the published first tie on the strictly neighboring grid
    # rays, with one coordinate outside [-1,1] at the two ends.
    for B in (0, 1, 8, 32):
        D = B+2
        den = 2**D
        count = 0
        for v in (F(-1), F(-5, 7), F(-1, den), F(0), F(1, den), F(1, 3), F(1)):
            for s, a, side in product(SIGNS, SIGNS, (0, 1)):
                t = a*((a*v*den)//1+1)
                assert 0 < a*(F(t, den)-v) <= F(1, den)
                pair = (s*den, t)
                if side:
                    pair = pair[::-1]
                assert max(map(abs, pair)) <= 2**(D+1)
                row = mirrors.two_coordinates(pair, D+1)
                assert dot(row, pair) == 0 and abs(row[1-side]) >= 1
                count += 1
        print("B", B, "strict neighboring rays", count)


def half_box(w, bound):
    # One halfspace cuts the 4-cube. Include every retained corner
    # and every new intersection along an edge.
    vertices = set()
    for corner in product(SIGNS, repeat=4):
        z = dot(w, corner)
        if z <= bound:
            vertices.add(corner)
        for i, a in enumerate(w):
            if a:
                t = corner[i] + (bound-z)/a
                if abs(t) <= 1:
                    hit = corner[:i]+(t,)+corner[i+1:]
                    assert dot(hit, w) == bound
                    vertices.add(hit)
    assert vertices and any(dot(w, v) == bound for v in vertices)
    return vertices


def second_price_test(precision):
    assert precision.N == 4 and precision.B == 1 and precision.EPS == EPS
    assert precision.BUDGET == 4

    @lru_cache(None)
    def face(w):
        # With the first price component nonzero, tie-breaking by
        # the second coordinate in both directions gives both endpoints.
        # If only the second is nonzero swap the chart, not the wiring.
        assert any(w)
        if w[0]:
            return {precision.endpoint(*w, s, False) for s in SIGNS}
        return {precision.endpoint(*w[::-1], s, True)[::-1] for s in SIGNS}

    @lru_cache(None)
    def pair_slack(w, y):
        if not any(w) or not any(y):
            return 0
        values = {dot(q, y) for q in face(y)}
        assert len(values) == 1
        # Minimize slack over the WHOLE original exposed face.
        excess = values.pop() - max(dot(p, y) for p in face(w))
        assert excess >= 0
        return excess

    def axis_slack(w, y):
        # Difference of supports for [0,8] and its w-face.
        return 8*abs(y) if w*y < 0 else 0

    # Explicit simple wall for 11. Only the apex-coordinate price
    # varies. The same exposed points persist through the crossing.
    M = 2**256
    height = 1+M+M*M
    residuals, traces = [], []
    for shift in (-1, 0, 1):
        z = (height+shift, 1, M, M*M)
        table = {(i,j): face((z[i], z[j])) for i in I for j in range(i+1, 4)}
        assert all(len(f) == 1 for f in table.values())
        traces.append(table)
        aggregate = 8*sum(z) + sum(dot(next(iter(f)), (z[i], z[j]))
                                     for (i,j), f in table.items())
        residuals.append(aggregate-max(shift, 0))
    assert traces[0] == traces[1] == traces[2]
    defect = 2*residuals[1]-residuals[0]-residuals[2]
    assert defect == 1
    print("weight-two apex, twice the midpoint excess", defect)

    prices = {tuple(map(F, signs)) for signs in product(SIGNS, repeat=4)}
    for seed in [(1, -1, F(1, 3), 0), (1, 0, 0, 0), (1, 1, 0, 0),
                 (1, F(-3, 8), F(1, 2), F(5, 7))]:
        for r, s in product(I, SIGNS):
            prices.add(tuple(s*F(v) for v in seed[r:]+seed[:r]))

    cases = negative = boundary = 0
    for w in sorted(prices):
        assert max(map(abs, w)) == 1
        pivots = [i for i in I if abs(w[i]) == 1]
        full, deep = half_box(w, 0), half_box(w, -EPS)
        tests = set(product(SIGNS+(0,), repeat=4))
        tests |= {w, tuple(-x for x in w)}
        # Nearly coincident supports in both directions at each pivot.
        for r, t in product(pivots, SIGNS):
            tests.add(tuple(4096*a + (t if i == r else 0) for i, a in enumerate(w)))
        for y in tests:
            pairs = {(i,j): pair_slack((w[i], w[j]), (y[i], y[j]))
                     for i in I for j in range(i+1, 4)}
            slack = sum(pairs.values()) + sum(axis_slack(*z) for z in zip(w, y))
            tangent = max(dot(y, u) for u in full)
            inward = max(dot(y, u) for u in deep)
            for r in pivots:
                A = w[r]*y[r]
                for i in I:
                    if i != r:
                        d = y[i] - A*w[i]
                        assert abs(d) - max(0, A)*F(1, 8) <= pairs[min(i, r), max(i, r)]
                # Both inequalities include the sliced faces themselves.
                assert tangent - EPS*A <= slack and inward <= slack
                if y == w:
                    assert slack == tangent == 0 and inward == -EPS
                    boundary += 1
                cases += 1
                negative += A < 0
    print("original prices", len(prices), "support and pivot tests", cases,
          "negative pivot", negative, "equal price", boundary)


def main():
    apex_test()
    with TemporaryDirectory() as tmp:
        for stem, digest in DIGEST.items():
            name = stem + ".py"
            raw = check_output(["git", "show", REV+":"+PARENT+"/"+name])
            assert sha256(raw).hexdigest() == digest
            (Path(tmp)/name).write_bytes(raw)
        sys.path.insert(0, tmp)
        import mirrors
        import precision
        grid_test(mirrors)
        second_price_test(precision)


if __name__ == "__main__":
    main()
