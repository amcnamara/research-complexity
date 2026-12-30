"""Integral checks for grouped sums, sharp points and the slot count."""
from itertools import product, combinations, combinations_with_replacement
from fractions import Fraction


def partition(m, k):
    parts = [list(range(i, m, k)) for i in range(k)]
    assert min(map(len, parts)) >= 2 or (m % 2 == 1 and k == (m+1)//2)
    return parts


def sharp(m, k):
    groups = partition(m, k)
    # Units 1/(2m), d=one unit, sole occupied label.
    unit = 2*m
    x, y = [unit-1]+[0]*(m-1), [m]*m
    z = [[0]*m for _ in range(m)]
    for part in groups:
        for i in part:
            z[0][i] = m-1
        if len(part) > 1:
            z[0][part[0]] += len(part)
    for a, b in product(range(m), repeat=2):
        assert z[a][b] >= max(0, x[a]+y[b]-unit)
    for fixed, free, lines in [(x, y, z), (y, x, zip(*z))]:
        for bit, row in zip(fixed, lines):
            assert sum(row) <= m*bit
            for block in groups:
                assert sum(row[i]-free[i] for i in block) <= 0
    # Pooled bounds after mixing equally with the second label (0,1,0).
    for i, j in product(range(m), repeat=2):
        X, Y = x[i], y[j]+unit
        assert max(0, X+Y-2*unit) <= z[i][j] <= min(X, Y)
    error = sum(abs(u-v) for u, v in zip(z[0], y))
    assert error == max(m, 2*m-2*k)


def vertices(t):
    # d=1. Include the all-zero vertex and every single large coordinate.
    C = max(t, 2*t-2)
    n = 0
    for signs in product([-1, 1], repeat=t):
        total = sum(signs)
        for i in range(t+1):
            g = [t*int(i == j) for j in range(t)]
            h = t-sum(g)
            W = [C+t*s-total for s in signs]
            assert min(W+[C-total]) >= 0
            assert h*(C-total)+sum(a*b for a, b in zip(g, W)) == t*(
                C+sum(s*(a-1) for a, s in zip(g, signs)))
            assert sum(abs(a-1) for a in g) <= C
            n += 1
    return n


def incidence():
    # All nonnegative separately affine functions on two bits per bank
    # with nonconstant coefficients in {-1,0,1} and smallest valid offset.
    words = list(product([0, 1], repeat=2))
    n, hit = 0, 0
    for coeff in product([-1, 0, 1], repeat=8):
        def mixed(i, j):
            return coeff[4+2*i+j]
        vals = {(x, y): sum(b*c for b, c in zip(x+y, coeff))
                + sum(mixed(i, j)*x[i]*y[j] for i, j in product(range(2), repeat=2))
                for x, y in product(words, repeat=2)}
        lo = min(vals.values())
        xset = [x for x in words if all(vals[x, y] == lo for y in words)]
        yset = [y for y in words if all(vals[x, y] == lo for x in words)]
        count = sum(x[i] for x in xset for i in range(2)
                    if min(mixed(i, j) for j in range(2)) < 0)
        count += sum(y[j] for y in yset for j in range(2)
                     if min(mixed(i, j) for i in range(2)) < 0)
        assert count <= 2
        hit += count == 2
        n += 1
    return n, hit


def extreme():
    # Construct support reductions directly for every binary pair of
    # nonnegative weight rows on four positions. Repeated and zero rows
    # are allowed. The search covers the nonzero 1x1 and 2x2 minors.
    n = 0
    m = 4
    for u, v in combinations_with_replacement(product([0, 1], repeat=m), 2):
        columns = list(zip(u, v))
        rank = int(any(u) or any(v))
        if any(a*d-b*c != 0 for (a, b), (c, d) in combinations(columns, 2)):
            rank = 2
        if (0, 0) in columns:
            z = [0]*m
            z[columns.index((0, 0))] = 2*m
        else:
            z = None
            for i, j in combinations(range(m), 2):
                a, b = columns[i]
                c, d = columns[j]
                A, B = sum(u), sum(v)
                det = a*d-b*c
                if not det:
                    continue
                s = Fraction(A*d-B*c, det)
                t = Fraction(a*B-b*A, det)
                if min(s, t) >= 0 and s+t >= m:
                    z = [0]*m
                    z[i], z[j] = s, t
                    break
            if rank == 1:
                z = [m, 0, 0, 0]
            assert z is not None and sum(t != 0 for t in z) <= rank
            for row in (u, v):
                assert sum(a*b for a, b in zip(row, z)) == sum(row)
        assert sum(abs(t-1) for t in z) >= 2*m-2*rank
        n += 1
    return n


if __name__ == "__main__":
    num = 0
    for m in range(1, 41):
        for k in range(1, (m+1)//2 + 1):
            sharp(m, k)
            num += 1
    print("sharp points", num)
    print("vertex and corner pairs", sum(vertices(t) for t in range(1, 13)))
    print("slots and sharp incidences", incidence())
    print("support reductions", extreme())
