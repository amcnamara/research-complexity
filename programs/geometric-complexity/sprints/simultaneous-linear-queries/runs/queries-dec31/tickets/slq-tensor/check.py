"""Exact finite checks for the high-rank perturbation, using only the standard library."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import prod

I = range(3)
pairs = list(combinations(I, 2))
monomials = list(combinations_with_replacement(I, 2))


def mat(entry):
    return tuple(tuple(entry(i, j) for j in I) for i in I)


def mul(a, b):
    return mat(lambda i, j: sum(a[i][k] * b[k][j] for k in I))


def linear(coeff, matrices):
    terms = tuple(zip(coeff, matrices, strict=True))
    return mat(lambda i, j: sum(c * a[i][j] for c, a in terms))


def det(a):
    return sum(a[0][j] * (a[1][(j+1) % 3] * a[2][(j+2) % 3]
                         - a[2][(j+1) % 3] * a[1][(j+2) % 3]) for j in I)


def rank(rows):
    pivots = {}
    for row in rows:
        row = list(map(Fraction, row))
        for j, value in enumerate(row):
            if not value:
                continue
            if j not in pivots:
                pivots[j] = [x / value for x in row]
                break
            row[:] = [x - value * y for x, y in zip(row, pivots[j], strict=True)]
    return len(pivots)


def check_triple(triple):
    # Coefficients of the nine 2-by-2 minors as quadratics in three real scalars.
    def term(p, q, i, j, k, l):
        a, b = triple[p], triple[q]
        return a[i][k] * b[j][l] - a[i][l] * b[j][k]

    rows = []
    for (i, j), (k, l) in product(pairs, repeat=2):
        rows.append([term(p, q, i, j, k, l)
                     + (0 if p == q else term(q, p, i, j, k, l))
                     for p, q in monomials])
    # All minors zero forces all six monomials zero, including the three squares.
    assert rank(rows) == len(monomials)


def main():
    target = (1, 40, 80)
    raw = [mat(lambda i, j: int(i == p and j == q)) for p, q in product(I, repeat=2)]
    raw += [mat(lambda i, j: target[i] * (j == q)) for q in I]
    aux = range(len(raw) + 1, len(raw) + 4)
    base = dict(enumerate(raw + [mat(lambda i, j: 0)] * 3, start=1))
    assert len(base) <= 3**3
    left = mat(lambda i, j: 1 + (i == j))

    def mask(x):
        return mul(left, mat(lambda i, j: (i == j) + x * (j == i+1) + x*x * (i == j+1)))

    readings = {x: linear([1009, 1], [mask(x), a]) for x, a in base.items()}
    assert all(det(a) and all(y for row in a for y in row) for a in readings.values())
    checks = 0
    for triple in combinations(readings.values(), 3):
        check_triple(triple)
        checks += 1

    def lagrange(x, t):
        return prod(Fraction(x - j, t - j) for j in aux if j != t)

    def restore(table, x):
        return linear([1] + [-lagrange(x, t) for t in aux],
                      [table[x]] + [table[t] for t in aux])

    for x in range(1, len(raw) + 1):
        assert restore(readings, x) == base[x]
    eps = Fraction(1, 10**40)
    mix = mat(lambda i, j: 1 + eps * (i == j))
    inv = mat(lambda i, j: (int(i == j) - 1 / (3 + eps)) / eps)
    assert mul(mix, inv) == mat(lambda i, j: int(i == j))
    mixed = {x: mul(a, mix) for x, a in readings.items()}
    assert all(det(a) and all(y for row in a for y in row) for a in mixed.values())
    # The same six labels serve every output of target, after mixing.
    outputs = [restore(mixed, x) for x in (10, 11, 12)]
    for j in I:
        result = linear(inv[j], outputs)
        assert result == mat(lambda p, q: target[p] * (j == q))
    print(f"{checks} triple certificates, {len(raw)} exact reconstructions,"
          " 3 mixed output identities on 6 common labels")


if __name__ == "__main__":
    main()
