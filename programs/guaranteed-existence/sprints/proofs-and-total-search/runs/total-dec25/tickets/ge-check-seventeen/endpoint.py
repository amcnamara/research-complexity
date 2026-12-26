"""Cleared squared expectations from conditional endpoint counts, with no
polynomial fit to the individual wire functions. Test on eight wires.
"""

from fractions import Fraction as F
from functools import cache
from math import comb, factorial
from harmonic import words, numerator, den, fall

M, N, L = 8, 2, 2


def atoms(m, c):
    rows = []
    for k in range(m+1):
        v = F(fall(c, k)*fall(m-c, m-k), factorial(m))
        if v:
            rows.extend((x, v) for x in words(m, k))
    assert sum(w for _, w in rows) == 1
    return rows


def double(y):
    return sum(3 << (2*i) for i in range(4) if y >> i & 1)


@cache
def projected(x, y):
    # Fill final word v uniformly given x. The first incoming wire of
    # the last row carries output 0 if the label at output 2 is in the
    # first four inputs. Otherwise it carries output 1.
    w = x.bit_count()
    sums = [[F(0) for _ in range(L+1)] for _ in range(2)]
    for v in words(M, w):
        eligible = x if v & 4 else 255 ^ x
        chance = F((eligible & 15).bit_count(), eligible.bit_count())
        sign = 1-2*(chance*(v & 1)+(1-chance)*((v >> 1) & 1))
        # For the second observation also force final 0 to be one
        # and the corresponding target to be zero.
        for j in range(L+1):
            z = sign * numerator(M, v, y, j)
            sums[0][j] += z
            if v & 1 and not y & 1:
                sums[1][j] += z
    return [[a/comb(M, w) for a in row] for row in sums]


def clear(z, obs, divide=False):
    if divide:
        return sum(a/den(M, z, j) for j, a in enumerate(obs))*den(M, z, L)
    return sum(a*den(M-2*j, z-j, L-j) for j, a in enumerate(obs))


def norm2(z, left, divide=False):
    law = atoms(left, z-N)
    target = atoms(2*N, z/2)
    terms = [F(0), F(0)]
    for a, u in law:
        for b, v in target:
            x, y = (a << N) | 3, double(b)
            for j, row in enumerate(projected(x, y)):
                terms[j] += u*v*clear(z, row, divide)**2
    return terms


def differences(table):
    line = table.copy()
    initial = []
    while line:
        initial.append(line[0])
        line = [b-a for a, b in zip(line, line[1:])]
    while initial and not initial[-1]:
        initial.pop()
    return initial


def audit(left):
    # The two tiny layers have at most left+4 distinct names.
    bound = 4*L+left+4
    values = [norm2(F(i), left) for i in range(bound+3)]
    newton = [differences(list(seq)) for seq in zip(*values)]
    assert all(len(p) <= bound+1 for p in newton)
    for z in [F(5), F(9, 2), F(17, 4), F(33, 8), F(49, 16)]:
        via_formula = norm2(z, left, True)
        via_samples = [sum(v*fall(z, j)/factorial(j) for j, v in enumerate(p))
                       for p in newton]
        assert via_samples == via_formula
        if (left, z) in [(3, F(5)), (4, F(9, 2))]:
            print("left", left, "target", z, "degrees", [len(p)-1 for p in newton],
                  "squared", *(v/den(M, z, L)**2 for v in via_samples))


def leak():
    # A repeated activity in adjacent links. The first incoming pair
    # bearing activities in the next link can pass this bit by choosing
    # its cycle color. Each link without other tests averages to one.
    a = atoms(4, F(5, 2))
    sign = lambda x: 1-2*(x & 1)
    single = sum(sign(x)*w for x, w in a)
    shared = sum(sign(x)**2*w for x, w in a)
    assert (single**2, shared) == (F(1, 16), 1)
    print("separate product", single**2, "actual shared", shared)


if __name__ == "__main__":
    for layer in (3, 4):
        audit(layer)
    leak()
