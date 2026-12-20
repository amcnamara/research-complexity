"""Stress tests for a nonface with index three, unequal classes and ordered leakage."""
from itertools import product, permutations, combinations
from fractions import Fraction as F
from math import comb, factorial, prod, lcm
from random import Random


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


u = [(0,)*4]*2 + [tuple(int(i != j) for i in range(4)) for j in range(4)]
v = [tuple(1-x for x in row) for row in u]
r = len(u)


def lattice():
    A = u[2:]
    det = sum((-1)**sum(i > j for i, j in combinations(p, 2)) *
              prod(A[i][j] for i, j in enumerate(p)) for p in permutations(range(4)))
    assert abs(det) == 3
    assert all(sum(row)%3 == 0 for row in u)
    assert all(sum(row)%3 == 1 for row in v)
    assert all(sum(x[i]*x[j] for x in u) == sum(x[i]*x[j] for x in v)
               for i, j in product(range(4), repeat=2))
    return det


def score(seed):
    rng = Random(seed)
    sizes = [3+rng.randrange(2) for _ in range(r)]
    sizes[:2] = 3, 4
    M = lcm(*sizes)*10**150
    operators = []
    colors = []
    for c, count in enumerate(sizes):
        for t in range(count):
            base = M//count
            operators.append([[base*(a+1)*(i-2)+rng.randint(-2, 2)
                               for i in range(4)] for a in range(2)])
            colors.append(c)
    flips = len(colors)
    for _ in range(5):
        operators.append([[rng.randint(-10**40, 10**40) for _ in range(4)]
                          for _ in range(2)])
        colors.append(None)
    fields = [[rng.randint(-10**130, 10**130) for _ in range(16)] for _ in colors]
    primitive = [tuple(sum(v[i][j]-u[i][j] for i in range(c)) for j in range(4))
                 for c in range(r)]
    origin = [10**200, -10**190]

    def measure(x, a):
        return sum(dot(B[a], s) for B, s in zip(operators, x, strict=True))

    def val(x):
        single = sum(dot(row, [b*d for b in s for d in s]) for row, s in zip(fields, x))
        return 2*single+sum((-1)**a*(origin[a]+measure(x, a))**2 for a in range(2))

    # Inactive exterior coordinates can depend on the word but remain fixed.
    diff = 0
    residual = 0
    for j in range(r):
        x = [u[(c+j)%r] if c is not None else u[rng.randrange(r)] for c in colors]
        y = [v[(c+j)%r] if c is not None else s for c, s in zip(colors, x)]
        diff += val(y)-val(x)
        for a in range(2):
            z = lambda k: sum(dot(B[a], primitive[(c+j+k)%r])
                              for B, c in zip(operators[:flips], colors[:flips]))
            delta = measure(y, a)-measure(x, a)
            assert delta == z(1)-z(0)
            center = 3*M*(a+1)*sum(i-2 for i in range(4))
            residual += (-1)**a*delta*(2*(measure(x, a)-center)+delta)
    assert residual == diff and abs(diff) < 10**50
    return bool(diff)


def leak():
    count = 0
    for n in range(3, 9):
        for m in range(1, min(4, n)+1):
            slots = list(permutations(range(n), m))
            for d in range(m+1):
                designated = list(range(d))
                for support in combinations(range(n), d):
                    hits = sum(all(row[i] in support for i in designated) for row in slots)
                    assert hits*comb(n, d) == len(slots)
                    assert F(hits, len(slots)) <= F(m, n)**d
                    count += 1
    return count


def overlapping():
    # Reservation cylinders forget the other outsider locations.
    # Exact records include them, so only the latter partition mass.
    n = 6
    total = 0
    exact = 0
    for word in product((0, 1), repeat=n):
        for subset in product((0, 1), repeat=n):
            total += all(x <= y for x, y in zip(subset, word))
            exact += subset == word
    assert total == 3**n and exact == 2**n
    return total, exact


if __name__ == "__main__":
    print("determinant and nonzero residuals", lattice(), sum(score(i) for i in range(32)))
    print("designated charge cases", leak())
    print("overlap vs exact", overlapping())
