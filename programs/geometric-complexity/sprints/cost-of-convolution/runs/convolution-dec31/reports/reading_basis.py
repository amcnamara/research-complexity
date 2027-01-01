"""Exact controls for variation measurements on a fixed table, with no LP calls."""
from fractions import Fraction as F
from itertools import product


def mixed(table, x, q):
    zero = (0, 0)
    return table[x, q] - table[x, 0] - table[zero, q] + table[zero, 0]


def affine(table, q):
    return table[(1, 1), q] - table[(1, 0), q] - table[(0, 1), q] + table[(0, 0), q]


def square(scale):
    # Square and horizontal unit segment with independent hidden intervals.
    # The three readings below lie in [0,4]. Complements are their upper slacks.
    X = list(product(range(2), repeat=2))
    V = range(2)
    pairs = list(product(X, V))
    rows = [{}, {}, {}]
    for (x, y), q in pairs:
        v = (1+x*y+q*(x-y), q*(x+y), q*(x+y)+F(q*y, scale))
        for i, val in enumerate(v):
            assert 0 <= val <= 4
            rows[i][(x, y), q] = val
    N = len(pairs)
    step = F(1, 2*N)
    cases = 0
    for r in rows:
        base = sum(r.values()) / N
        columns = [mixed(r, (1, 0), 1), mixed(r, (0, 1), 1), affine(r, 0)]
        for j, diff in enumerate(columns):
            # All changes use a common set and preserve negative masses.
            delta = {k: F(0) for k in pairs}
            if j < 2:
                a = (1-j, j)
                for x, q, sig in ((a, 1, 1), (a, 0, -1), ((0, 0), 1, -1), ((0, 0), 0, 1)):
                    delta[x, q] += step * sig
            else:
                for x, y in X:
                    delta[(x, y), 0] = step * (1 if x == y else -1)
            assert all(sum(delta[x, q] for x in X) == 0 for q in V)
            if j < 2:
                assert all(sum(delta[x, q] for q in V) == 0 for x in X)
            for coord in range(2):
                assert sum(delta[x, q] * x[coord] for x, q in pairs) == 0
            assert all(F(1, N) + val > 0 for val in delta.values())
            assert sum(delta[p] * r[p] for p in pairs) == step * diff
            assert step * abs(diff) <= base/2
        # The corner coefficients in the chosen basis are q*x, q*y.
        # The slice coefficient is x*y. Check both extensions.
        for errors in product((-1, 0, 1), repeat=3):
            for use_slice in (0, 1):
                changed = {}
                for (x, y), q in pairs:
                    h = x*q*errors[0]+y*q*errors[1]+use_slice*x*y*errors[2]
                    changed[(x, y), q] = r[(x, y), q]+h
                    assert abs(h) <= 2+use_slice
                for x, y in X:
                    assert mixed(changed, (x, y), 1) == (
                        (columns[0]+errors[0])*x + (columns[1]+errors[1])*y)
                assert affine(changed, 0) == columns[2]+use_slice*errors[2]
                cases += 1
    return cases


def tall_segment(m, L):
    # Height zero or one, simplex vertex j (j=m means zero), segment endpoint q.
    results = {}
    for h, j, q in product(range(2), range(m+1), range(2)):
        H = h + L*q
        z = [int(i == j)+q for i in range(m)]
        assert max(0, F(H-1, L), F(sum(z)-1, m)) <= min(1, F(H, L), *z)
        Y = [int(h == 0 and q == 1 and j == i) for i in range(m)]
        pay = [H - sum(Y), *Y]
        assert min(pay) >= 0 and all(L*y <= H for y in Y)
        results[h, j, q] = pay
    for j in range(m):
        signs = ((j, 1, 1), (j, 0, -1), (m, 1, -1), (m, 0, 1))
        diff = [sum(t*results[0, i, q][r] for i, q, t in signs) for r in range(m+1)]
        assert diff == [-1] + [int(j == i) for i in range(m)]
    assert max(F(sum(pay[1:]), sum(pay)) for pay in results.values() if sum(pay)) <= F(m, L)
    return len(results)


if __name__ == "__main__":
    print("Transport checks", sum(square(K) for K in (1, 2, 10**30)))
    print("Segment columns", sum(tall_segment(m, L) for m in range(2, 23)
                                 for L in (m, m**3, 10**24)))
