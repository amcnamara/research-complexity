"""Finite checks for the coordinate and center conditions, using exact arithmetic."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def rank(rows):
    pivots = {}
    for row in rows:
        z = list(map(Q, row))
        for j in range(len(z)):
            entry = z[j]
            if not entry:
                continue
            if j in pivots:
                z = [x-entry*y for x, y in zip(z, pivots[j])]
            else:
                pivots[j] = [x/entry for x in z]
                break
    return len(pivots)


def check(t, p, q):
    n = t*p
    models = slack_checks = arms = 0
    rows = list(product((0, 1), repeat=n))
    # Witness matrix with one bounded product variable per triple.
    scale = 1 << p
    full = []
    for j0 in range(q):
        vectors, visible, hidden = [], [], []
        for a in rows:
            # Raw slopes of the four slacks, rescaled by a common power of two.
            weight = [(1 << h) * int(j == j0) for h in range(p) for j in range(q)]
            z = [0]*(t*q)
            v = []
            for i, h, j in product(range(t), range(p), range(q)):
                x = weight[h*q+j]
                u = a[i*p+h]*x
                assert sum(weight) < scale
                z[i*q+j] += u
                v.extend((u, -u, u-x, x-u))
            vectors.append(v)
            visible.append(weight+z)
            full.append(v)
            models += 1
        assert rank(vectors) == n+1 and rank(visible) == t+1
        assert len({tuple(z) for z in visible}) == 2**n
        assert 2**n <= sum(comb(4*n*q, h) for h in range(n+1))
        for i in range(t):
            for h in range(1, p):
                v1, v2 = vectors[1 << (n-1-i*p-h)], vectors[1 << (n-1-i*p)]
                hidden.append([x - y - (1 << h)*(z-y)
                               for x, y, z in zip(v1, vectors[0], v2)])
        assert rank(hidden) == n-t
    assert rank(full) == q*(n+1)
    for a in rows:
        for h, j, s in product(range(p), range(q), (-1, 1)):
            # A signed basis arm forces its first lookup and its output.
            selected = [a[i*p+h] for i in range(t)]
            out = [s*selected[i] if k == j else 0 for i in range(t) for k in range(q)]
            assert all(abs(selected[i]-a[i*p+g]) <= 1-int(h == g)
                       for i in range(t) for g in range(p))
            assert all(abs(out[i*q+k]-v*selected[i]) <= 2*(1-int((k,v) == (j,s)))
                       for i, k, v in product(range(t), range(q), (-1,1)))
            assert all(abs(out[i*q+k]) <= int(k == j) for i in range(t) for k in range(q))
            arms += 1
    # At zero, place half mass on each sign at (0,0) with all A bits zero.
    assert all(abs(Q(1,2)*int(k == 0)) <= min(int(k == 0),2*(1-Q(1,2)*int(k == 0))) for k in range(q))
    # Check the scale on each possible local extremal signed slack.
    for a, b in product(rows, repeat=2):
        dist = sum(x != y for x, y in zip(a,b))
        for signs in product((-1,1), repeat=p*q):
            err = [sum((a[i*p+h]-b[i*p+h])*signs[h*q+j] for h in range(p))
                   for i in range(t) for j in range(q)]
            assert sum(map(abs, err)) <= q*dist
            slack_checks += 1
    return models, arms, slack_checks


if __name__ == "__main__":
    for shape in [(2,2,2), (2,3,2), (3,2,1)]:
        print(shape, check(*shape))
