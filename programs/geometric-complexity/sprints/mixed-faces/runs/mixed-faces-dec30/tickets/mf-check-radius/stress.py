"""Exact tests for the common section, fractional lifts and signed variations."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import ceil


def words(m):
    return list(product((0, 1), repeat=m))


@lru_cache(None)
def parts(m, D, line, upper):
    color = tuple(i for i in range(m) if (line+i) % 2 == upper)
    t = max(0, ceil((len(color)-2-D)/2))
    groups = [color[2*i:2*i+2] for i in range(t)] + [color[2*t:]]
    assert 1 <= len(groups[-1]) <= 2+D
    return color, groups


def turn(block):
    s, x, y, Z = block
    return s, y, x, list(zip(*Z))


def slacks(block, D):
    """One label, homogeneous integer coordinates. No pooled bounds."""
    s, x, y, Z = block
    m = len(x)
    for t in (*x, *y):
        yield t
        yield s-t
    for a, b in product(range(m), repeat=2):
        z = Z[a][b]
        if (a+b) % 2:
            yield x[a]-z
            yield y[b]-z
        else:
            yield z
            yield z+s-x[a]-y[b]
    for _, own, other, mat in (block, turn(block)):
        for j, u in enumerate(own):
            z = mat[j]
            lo, groups = parts(m, D, j, 0)
            yield len(lo)*u - sum(z[i] for i in lo)
            for g in groups:
                yield sum(other[i]-z[i] for i in g)
            up, groups = parts(m, D, j, 1)
            yield sum(z[i]-u-other[i]+s for i in up)
            for g in groups:
                yield sum(z[i] for i in g)


def section():
    count = 0
    for m in (2, 3, 4):
        cube = words(m)
        for D in (Q(0), Q(m, 2), Q(m)):
            data = {}
            for x, y in product(cube, repeat=2):
                Z = [[a*b for b in y] for a in x]
                data[x, y] = tuple(slacks((1, x, y, Z), D))
                assert min(data[x, y]) >= 0
                count += 1
            # Opposite word fixed. Check affinity of the full slack vector.
            for side, fixed in product((0, 1), cube):
                def f(q):
                    return data[fixed, q] if side else data[q, fixed]

                base = f((0,)*m)
                units = [f(tuple(int(k == i) for k in range(m))) for i in range(m)]
                for q in cube:
                    rows = [units[i] for i, bit in enumerate(q) if bit]
                    assert f(q) == tuple(sum(values)-sum(q)*values[0]
                                        for values in zip(base, *rows, strict=True))
    print("atom sections", count)


def adverse(m, D, parity, bit):
    # Concentrate unit loss on one row. Use integer coordinates scaled by 4m.
    # For bit zero, other rows at one absorb negative entries in column parts.
    # For bit one, other rows at zero leave room in column upper sums.
    s = 4*m
    x = [s*(1-bit)]*m
    x[parity] = s-1 if bit else 1
    y = [s//2]*m
    Z = [[a//2]*m for a in x]
    row = [s//2-1 if bit else 1]*m
    _, groups = parts(m, D, parity, 1-bit)
    for g in groups:
        if len(g) > 2:
            row[g[0]] += (2*bit-1)*len(g)
    Z[parity] = row
    block = (s, x, y, Z)
    excess = sum(max(0, len(g)-2) for g in groups)
    assert sum(abs(r-bit*s//2) for r in row) == m+excess <= m+D
    return block, excess


def endpoints():
    tested = violations = 0
    for m in range(2, 23):
        for num in range(4*m+1):
            D = Q(num, 4)
            for parity, bit in product((0, 1), repeat=2):
                block, extra = adverse(m, D, parity, bit)
                vals = list(slacks(block, D))
                assert min(vals) >= 0
                assert len(vals) <= max(2*m*m, 3*m*m-2*m*D)+12*m
                violations += extra > 0
                tested += 1
    print("single-bit challenges", tested, "with individual envelope violations", violations)


def mixtures():
    trials = 0
    for m in (2, 3):
        for D in (Q(0), Q(m, 2), Q(m)):
            blocks = []
            for j in range(m):
                b, _ = adverse(m, D, j % 2, (j+1) % 2)
                blocks.append(turn(b) if j % 2 else b)
            # The common normalizing denominator is sum_j (j+1)*s_j.
            # Test all prescribed sides and words at the unequal weights.
            for test in product(product((0, 1), words(m)), repeat=m):
                L = 0
                A = [0]*(m*m)
                for j, (side, q) in enumerate(test):
                    s, x, y, Z = blocks[j]
                    L += (j+1)*sum(s-u if bit else u for bit, u in zip(q, (x, y)[side]))
                    for a, b in product(range(m), repeat=2):
                        r = x[a]*q[b] if side else q[a]*y[b]
                        A[a*m+b] += (j+1)*(Z[a][b]-r)
                assert sum(map(abs, A)) <= (m+D)*L
                trials += 1
    print("unequal-weight tests", trials)


def direction(rows, active):
    """Find a nonzero kernel vector when active columns outnumber rows."""
    mat = [[Q(row[i]) for i in active] for row in rows]
    pivots = []
    for j in range(len(active)):
        k = len(pivots)
        pivot = next((t for t in range(k, len(mat)) if mat[t][j]), None)
        if pivot is None:
            v = [Q(int(i == j)) for i in range(len(active))]
            for i, c in enumerate(pivots):
                v[c] = -mat[i][j]
            assert all(sum(a*b for a, b in zip(row, v)) == 0 for row in mat)
            return v if sum(v) <= 0 else [-a for a in v]
        mat[pivot], mat[k] = mat[k], mat[pivot]
        mat[k] = [a/mat[k][j] for a in mat[k]]
        for i in range(len(mat)):
            if i != k:
                mat[i] = [a-mat[i][j]*b for a, b in zip(mat[i], mat[k])]
        pivots.append(j)
    raise AssertionError("too few columns")


def challenge(rows):
    m = len(rows[0])
    deleted = set()
    multi = []
    for row in rows:
        pos = [i for i, a in enumerate(row) if a > 0]
        if len(pos) == 1:
            deleted.update(pos)
        if len(pos) > 1:
            multi.append(row)
    y = [Q(int(i in deleted)) for i in range(m)]
    ray = False
    while True:
        active = [i for i, a in enumerate(y) if a < 1]
        if len(active) <= len(multi):
            break
        v = direction(multi, active)
        steps = [(1-y[i])/a for i, a in zip(active, v) if a > 0]
        t = min(steps) if steps else Q(4*m)
        for i, a in zip(active, v):
            y[i] += a*t
        if not steps:
            ray = True
            break
    assert max(y) <= 1
    assert sum(abs(a) for a in y) >= 2*m-len(deleted)-2*len(multi)
    # Check the signed flip directly on binary atoms with the smallest
    # possible intercept for each row. The pre-flip slack is identically zero.
    weights = [1-sum(y)] + y
    for row in rows:
        offset = sum(max(-a, 0) for a in row)
        values = [offset] + [offset+a for a in row]
        assert sum(a*b for a, b in zip(weights, values)) >= 0
    return ray, min(y) < 0


def signed():
    # Affine functions with constant, singleton and multiple positive supports.
    cases = rays = negative = 0
    for w in product((-2, 0, 1), repeat=5):
        for other in ((2, 1, -1, -1, -2), (1, 2, 1, 2, 1), (0, 0, 0, 0, 0)):
            for single in ((0, 0, 0, 0, 0), (0, 1, -1, 0, -1)):
                ray, neg = challenge([w, other, single])
                cases += 1
                rays += ray
                negative += neg
    print("signed tests", cases, "rays", rays, "negative means", negative)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    section()
    endpoints()
    mixtures()
    signed()
