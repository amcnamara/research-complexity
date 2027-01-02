"""Paired ternary flips, local false positives and the finite sample argument."""
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'cc-design-bundle'))
from toggles import grid, fields, set_local


def test_grid():
    pts, color, star, lines = grid(4)
    s = len(pts)
    W, z, smoothed, rho, uniform = fields(s, lines)
    a = [pts.index(p) for p in ((0, 0, 0, 0), (1, 1, 2, 2), (2, 2, 1, 1))]
    assert all(color[i] == 0 for i in a)
    picks = [star[i][j] for j, i in enumerate(a)]
    rng = Random(6040)
    bits = list(product(range(2), repeat=3))
    markers = set(range(s, 2*s))
    trials = cells = local_only = 0

    def cost(A, data):
        return sum(data[e] for e in combinations(sorted(A), 2))

    def pair(i, j):
        return z[min(i, j), max(i, j)]

    for roles in product(range(3), repeat=3):
        for m in (3, 5, 8):
            inside = {e[j] for j, e in zip(roles, picks)}
            rest = sorted(set(range(s)).difference(*picks))
            inside.update(rng.sample(rest, m-3))
            # All markers are in the group in this test.
            G = inside | markers
            configs = {}
            slopes = {}
            for v in bits:
                cut = [int(c == 0) for c in color]
                y = [set_local(star, cut, e, j, b) for e, j, b in zip(picks, roles, v)]
                assert not set(y) & G
                for j in y:
                    cut[j] = 0
                base = {j for j in range(s) if cut[j]}
                outside = base-G
                configs[v] = outside
                for j, k in enumerate(y):
                    u = W*sum(pair(i, k) for i in outside)
                    assert u.denominator == 1 and slopes.setdefault((j, v[j]), u) == u
                for toggles in bits:
                    A = base | {k for k, b in zip(y, toggles) if b}
                    assert all(1 <= len(A.intersection(L)) <= 2 for _, L in lines)
            orient = [int(slopes[j, 0] > slopes[j, 1]) for j in range(3)]
            D = [abs(slopes[j, 0]-slopes[j, 1]) for j in range(3)]
            assert min(D) >= 1
            raw = {}
            false_positive = False
            for x in bits:
                v = tuple(i ^ j for i, j in zip(orient, x))
                for t in bits:
                    U = configs[v] | {k for k, b in zip(y, t) if b}
                    R = W*cost(U, z)
                    assert W*(cost(U, smoothed)-rho*uniform*len(U)*(len(U)-1)/2)/(1-rho) == R
                    raw[x, t] = R
                    # Shared rank-one correction on the outside option count.
                    # Every one-flip neighbor is safe. A swap may be unsafe.
                    C = W*s*s
                    assert all(W*cost(U ^ {i}, z) - R + C >= 0
                               for i in y)
                    for i, j in combinations(y, 2):
                        if (i in U) != (j in U):
                            false_positive |= W*cost(U ^ {i, j}, z) < R
                    cells += 1
            zeros = (0, 0, 0)
            for (x, t), value in raw.items():
                mixed = value-raw[x, zeros]-raw[zeros, t]+raw[zeros, zeros]
                assert mixed == sum(a*b*c for a, b, c in zip(D, x, t))
            assert false_positive
            local_only += false_positive
            trials += 1
    return trials, cells, local_only


def det(u, v):
    return u[0]*v[1]-u[1]*v[0]


def captured(cols, v):
    """Return a combination with each coefficient bounded by one if
    maximal minors certify it. Includes repeated and singular samples."""
    pairs = list(combinations(range(len(cols)), 2))
    i, j = max(pairs, key=lambda e: abs(det(cols[e[0]], cols[e[1]])))
    u, w = cols[i], cols[j]
    if det(u, w):
        terms = [(i, Q(det(v, w), det(u, w))), (j, Q(det(u, v), det(u, w)))]
    else:
        k = max(range(len(cols)), key=lambda h: sum(x*x for x in cols[h]))
        u = cols[k]
        if u == (0, 0):
            return v == u
        if det(u, v):
            return False
        pos = int(u[0] == 0)
        terms = [(k, Q(v[pos], u[pos]))]
    assert all(sum(a*cols[t][b] for t, a in terms) == v[b] for b in range(2))
    return all(abs(a) <= 1 for _, a in terms)


def sample():
    # The table d(x,y)+A(x,y), d(x,y)=weighted intersection.
    # The rank-two A is a large positive term on most entries. Tight
    # pairs have zero intersection and an unobserved outside coordinate.
    m = 4
    cube = list(product(range(2), repeat=m))
    columns = [(y[0], y[1]+2*y[2]+3*y[3]) for y in cube]
    n = len(cube)
    rows = [(2**501*(1+x[0]), (1+x[2])*Q(1, 256)) for x in cube]
    def a(i, j):
        return sum(b*c for b, c in zip(rows[i], columns[j]))
    def h(i, j):
        return a(i, j) + sum((1+2*k)*b*c for k, (b, c) in enumerate(zip(cube[i], cube[j])))
    good = [{j for j in range(n) if 0 <= h(i, j) <= Q(1, 8)} for i in range(n)]
    union = sorted(set.union(*good))
    totals = [0]*n
    seen = set()
    # Order is immaterial. Use ordered samples to check the averaging count.
    acc = 0
    for S in product(union, repeat=4):
        samples = [columns[j] for j in S]
        C = {j for j in union if captured(samples, columns[j])}
        seen.clear()
        for i in range(n):
            if not set(S) <= good[i]:
                continue
            key = tuple(a(i, j)*32//1 for j in S)
            for j in C & good[i]:
                diff = tuple(b-c for b, c in zip(cube[i], cube[j]))
                assert (key, diff) not in seen
                seen.add((key, diff))
                totals[i] += 1
        acc += len(seen)
    assert all(2*cnt >= len(row)**5 for cnt, row in zip(totals, good))
    assert sum(totals) == acc
    assert 2*acc*n**4 >= sum(map(len, good))**5
    # Check genuinely two-dimensional cases independently of the tight columns.
    count = 0
    for ix in product([0, 1, 4, 8, 12, 15], repeat=5):
        v = [columns[i] for i in ix]
        assert sum(captured(v[:j]+v[j+1:], v[j]) for j in range(5)) >= 3
        count += 1
    return sum(map(len, good)), acc, count


if __name__ == '__main__':
    print('partitions, paired cuts, unsafe swaps', *test_grid())
    print('light pairs, captured incidences, omission tests', *sample())
