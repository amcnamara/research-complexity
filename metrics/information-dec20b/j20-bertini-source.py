"""Exact checks for a stationary source. Python 3, standard library."""
from fractions import Fraction as F
from itertools import product

PARAMS = (F(1, 2), F(1, 3), F(1, 5))
STATES = list(product(PARAMS, range(3)))
N = len(STATES)


def advance(row, bit=None):
    result = [F(0)]*N
    for mass, (p, j) in zip(row, STATES):
        one = p if j else F(1, 2)
        if bit != 1:
            result[STATES.index((p, 0))] += mass*(1-one)
        if bit != 0:
            choices = PARAMS if j == 2 else (p,)
            for q in choices:
                result[STATES.index((q, min(j+1, 2)))] += mass*one/len(choices)
    return result


def stationary():
    basis = [[F(i == j) for i in range(N)] for j in range(N)]
    kernel = [advance(v) for v in basis]
    for row in kernel:
        assert sum(row) == 1
        for _ in range(5):
            row = advance(row)
        assert min(row) > 0
    a = [[kernel[j][i]-basis[j][i] for j in range(N)] + [F(0)] for i in range(N-1)]
    a.append([F(1)]*(N+1))
    for i in range(N):
        h = next(h for h in range(i, N) if a[h][i])
        a[i], a[h] = a[h], a[i]
        a[i] = [x/a[i][i] for x in a[i]]
        for j in range(N):
            if i != j:
                a[j] = [x-a[j][i]*y for x, y in zip(a[j], a[i])]
    pi = [row[-1] for row in a]
    assert advance(pi) == pi and sum(pi) == 1 and min(pi) > 0
    return pi


if __name__ == "__main__":
    start = advance(stationary(), 0)
    c = [start[STATES.index((p, 0))] for p in PARAMS]
    assert min(c) > 0
    checks = 0
    for m in range(1, 5):
        for w in product((0, 1), repeat=2*m):
            row = start
            for choice in w:
                for bit in (choice, choice, 0):
                    row = advance(row, bit)
            expected = (c[0]+c[1]*F(8, 9)**sum(w)+c[2]*F(16, 25)**sum(w))/8**(2*m)
            for extra in range(6):
                assert sum(row) == expected/2**extra
                checks += 1
                row = advance(row, 0)
    print("stationary coefficients", c, "word checks", checks)
