"""Exact adversarial checks for positive squares and mixed binary wires."""

from fractions import Fraction as Q
from itertools import combinations, product


def ordered_square(m):
    # Integer entries after multiplying the table by D^3.
    D = m*m
    scale = D**3
    ids = range(D)

    def cell(i, j):
        if i == j:
            return scale
        return scale**2 if i//m > j//m else 1

    assert all(cell(i, j)*cell(j, k)*cell(k, i) <= scale**2
               for i, j, k in combinations(ids, 3))
    # Each entry stores the greatest payment from any one product.
    paid = [[0]*(D*D) for _ in range(D*D)]
    count = 0

    def add(left, right):
        nonlocal count
        count += 1
        for i, a in left.items():
            for j, b in right.items():
                paid[i][j] = max(paid[i][j], a*b)

    for i, j, s in product(range(m), range(m), range(2*m-1)):
        line = {(x*m+i)*D + ((s-x)*m+j): scale for x in range(m) if 0 <= s-x < m}
        add(line, line)

    rows = [({i: 1}, {j: cell(i, j) for j in ids}) for i in ids]
    all_ones = dict.fromkeys(ids, 1)
    strips = [(all_ones, all_ones)]
    for x in range(1, m):
        strips.append(({i: scale**2 for i in ids if i//m == x},
                       {j: 1 for j in ids if j//m < x}))

    def pair(u, v):
        return {i*D+j: a*b for i, a in u.items() for j, b in v.items()}

    for (u, v), (a, b) in product(strips, rows):
        add(pair(u, a), pair(v, b))
        add(pair(a, u), pair(b, v))
    assert count == (4*m-1)*D
    for i, j, k, l in product(ids, repeat=4):
        assert paid[i*D+k][j*D+l] == cell(i, j)*cell(k, l)
    assert Q(D**2, 9*count) >= Q(m, 36)
    return D**4


def vertex(equations):
    # Solve four log-linear equalities with right sides given as exponents
    # of 2 and 3. Rational exponent pairs preserve comparisons exactly once
    # reduced to integers.
    rows = [list(map(Q, row)) for row in equations]
    for i in range(4):
        pivot = next((j for j in range(i, 4) if rows[j][i]), None)
        if pivot is None:
            return None
        rows[i], rows[pivot] = rows[pivot], rows[i]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for j in range(4):
            if i != j:
                rows[j] = [a-rows[j][i]*b for a, b in zip(rows[j], rows[i])]
    assert all(e.denominator == 1 for row in rows for e in row[4:])
    return tuple(Q(2)**int(a) * Q(3)**int(b) for *_, a, b in rows)


def two_wires():
    # After exponent 1/2 on the wire parameters 1/9 and 4/9.
    t, u = Q(1, 3), Q(2, 3)
    ids = range(4)
    pairs = list(combinations(ids, 2))

    def cross(i, j):
        return (t if i//2 != j//2 else 1)*(u if i%2 != j%2 else 1)

    # d_i in [(tu)^2,1] and d_i d_j <= cross(i,j)^2.
    constraints = []
    for i in ids:
        basis = [int(k == i) for k in ids]
        constraints += [basis+[2, -4], basis+[0, 0]]
    for i, j in pairs:
        a, b = int(i//2 != j//2), int(i%2 != j%2)
        constraints.append([int(k in (i, j)) for k in ids]+[2*b, -2*(a+b)])

    feasible = set()
    for choice in combinations(constraints, 4):
        v = vertex(choice)
        if v and min(v) >= (t*u)**2 and max(v) <= 1:
            if all(v[i]*v[j] <= cross(i, j)**2 for i, j in pairs):
                feasible.add(v)
    optimum = (1+t*t)*(1+u*u)
    assert max(map(sum, feasible)) == optimum
    # Product of the two mixtures of column squares.
    for i, j in product(ids, repeat=2):
        assert sum(cross(i, k)*cross(j, k) for k in ids) >= optimum*cross(i, j)
    assert Q(4)/optimum == Q(162, 65)
    return len(feasible)


def powered_merge():
    # Two different diagonal scalings and different mixtures, including
    # zero rows/columns. Original matrix L T R has T as a submatrix.
    left = [(0, 0), (1, 0), (0, 1), (1, 3), (1, 10**6)]
    right = [(0, 1), (1, 0), (10**5, 2), (0, 0)]
    count = 0
    for t in [Q(1, 10**6), Q(1, 3), Q(1)]:
        T = (1, t*t, t*t, 1)
        for (a, b), (c, d) in product(left, right):
            weights = (a*c, a*d, b*c, b*d)
            total = sum(w*x for w, x in zip(weights, T))
            if total == 0:
                continue
            law = [Q(w*x, total) for w, x in zip(weights, T)]
            for row in [(1, 0), (1, t), (t, 1), (0, t)]:
                for col in [(1, t), (t, 1), (0, 1)]:
                    atom = [x*y for x in row for y in col]
                    shares = [Q(x, z) for x, z in zip(atom, [1, t, t, 1])]
                    if max(shares) > 1:
                        continue
                    # Compare squared shares for the transformed atom.
                    actual = sum(w*x*x for w, x in zip(weights, atom))/total
                    expected = sum(p*s for p, s in zip(law, shares))
                    assert expected**2 <= actual <= 1
                    count += 1
    assert (1 + Q(1, 3))**2 > 1 + Q(1, 9)  # powering does not commute with summing rows
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    print("Table-square cells checked:", sum(ordered_square(m) for m in range(2, 6)))
    print("Distinct feasible vertices:", two_wires())
    print("Powered merge comparisons:", powered_merge())
