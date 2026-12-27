"""Exact small checks for the optional second stage bound."""
from fractions import Fraction as F
from itertools import product
from math import factorial


def solve(rows, rhs):
    """Gauss-Jordan on the finite projection equations."""
    a = [list(row)+[r] for row, r in zip(rows, rhs)]
    for i in range(len(a)):
        j = next(j for j in range(i, len(a)) if a[j][i])
        a[i], a[j] = a[j], a[i]
        a[i] = [x/a[i][i] for x in a[i]]
        for j in range(len(a)):
            if i != j and a[j][i]:
                a[j] = [x-a[j][i]*y for x, y in zip(a[j], a[i])]
    return [row[-1] for row in a]


def subtract(x, y):
    return [a-b for a, b in zip(x, y)]


def projection_check():
    states = list(product(range(3), range(3)))
    n = len(states)
    raw = [2, 3, 1, 8, 1, 4, 1, 9, 7]
    w = [F(t, sum(raw)) for t in raw]*2
    v = [F(i-1) for i, _ in states]+[F(0)]*n

    def swap(a):
        return a[n:]+a[:n]

    def dot(a, b):
        return sum(p*x*y for p, x, y in zip(w, a, b))

    def labels(t):
        # A supplier bit, a reverse bit depending on the first,
        # then refinement to the two full inputs.
        def info(i, j):
            return (i == 0, j == (1 if i == 0 else 2), i, j)[:t]
        return [(side, (i, j)[side], info(i, j))
                for side in (0, 1) for i, j in states]

    def proj(t, a):
        keys = labels(t)
        sums, mass = {}, {}
        for key, p, x in zip(keys, w, a):
            sums[key] = sums.get(key, 0)+p*x
            mass[key] = mass.get(key, 0)+p
        return [sums[k]/mass[k] for k in keys]

    basis = [[F(i == j) for i in range(2*n)] for j in range(2*n)]
    eqs = 0
    for z in (F(-1, 3), -F(1, 4096), F(0), F(1, 4096), F(1, 3)):
        def form(t, a):
            return [x-z*y for x, y in zip(a, proj(t, swap(a)))]

        def energy(a):
            return dot(a, a)-z*dot(a, swap(a))

        u = []
        for t in range(5):
            matrix = zip(*(form(t, col) for col in basis))
            x = solve(matrix, v)
            assert proj(t, x) == x and form(t, x) == v
            u.append(x)
        total = 0
        for t, (a, b) in enumerate(zip(u, u[1:])):
            diff = subtract(b, a)
            assert energy(diff) == energy(b)-energy(a)
            left = form(t+1, diff)
            right = subtract(proj(t+1, swap(a)), proj(t, swap(a)))
            assert left == [z*y for y in right]
            total += dot(left, left)
            eqs += 1
        assert total <= ((1+abs(z))/(1-abs(z)))**2
    print("projected increments and nested energy identities", eqs)


def interpolation_check():
    tested = 0
    for d in (4, 8, 12, 16, 20, 24):
        nodes = [F(2*i, d)-1 for i in range(d+1)]
        basis = []
        for i, x in enumerate(nodes):
            poly = [F(1)]
            for j, y in enumerate(nodes):
                if i == j:
                    continue
                poly = [(b-y*a)/(x-y) for a, b in zip(poly+[0], [0]+poly)]
            basis.append(poly)
        assert sum(abs(a) for row in basis for a in row) <= F((2*d)**d, factorial(d)) <= 6**d
        for a, b in product(range(d+1), repeat=2):
            assert sum(p[b]*x**a for p, x in zip(basis, nodes)) == int(a == b)
            tested += 1
    k = 10**10
    assert 2*k < 2**35 and 35+4-24*k < -400 and 2**400 > 10**100
    print("Lagrange coefficient identities", tested)


if __name__ == "__main__":
    projection_check()
    interpolation_check()
