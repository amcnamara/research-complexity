"""Exact finite checks of the five meridian orders in the staffing note."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import lcm


Q = 30
Y = (1, 0, 2, 4, 3)
Z = (4, 3, 2, 1, 0)
SHEETS = range(5)


def ratio(a, b):
    return tuple(a[b.index(i)] for i in SHEETS)


def relations(contacts):
    # Each oriented step contributes the outer product of its incidence vector.
    rows = [[int(i == j) for j in SHEETS] for i in SHEETS]
    for weight, permutation in contacts:
        for i, j in enumerate(permutation):
            rows[i][i] += Q * weight
            rows[j][j] += Q * weight
            rows[i][j] -= Q * weight
            rows[j][i] -= Q * weight
    return rows


def orders(matrix):
    # The order of column generator j is the least d with d B^{-1} e_j integral.
    rows = [[Fraction(v) for v in row] + [Fraction(i == j) for j in SHEETS]
            for i, row in enumerate(matrix)]
    det = 1
    for i in SHEETS:
        r = next(k for k in range(i, 5) if rows[k][i])
        if r != i:
            rows[i], rows[r] = rows[r], rows[i]
            det *= -1
        pivot = rows[i][i]
        det *= pivot
        rows[i] = [v / pivot for v in rows[i]]
        for k in SHEETS:
            if k != i:
                rows[k] = [a - rows[k][i] * b for a, b in zip(rows[k], rows[i])]
    return abs(det), sorted(lcm(*(row[5+j].denominator for row in rows)) for j in SHEETS)


def test_all():
    vertices = range(3)
    edges = list(combinations(vertices, 2))
    count = 0
    seen = set()
    for coeff in product((-1, 0, 1), repeat=6):
        u = coeff[:3]
        v = dict(zip(edges, coeff[3:]))
        w = [2*u[i] + sum(c for e, c in v.items() if i in e) for i in vertices]
        for bits in product((0, 1), repeat=3):
            value = sum(a*b for a, b in zip(u, bits))
            value += sum(c*bits[i]*bits[j] for (i, j), c in v.items())
            z = [Z if x else Y for x in bits]
            contacts = [(w[i], ratio(z[i], Y)) for i in vertices]
            contacts += [(-v[i, j], ratio(z[i], z[j])) for i, j in edges]
            determinant, data = orders(relations(contacts))
            d = data[-1]
            assert data == [1, d, d, d, d] and determinant == d*d
            signed = d if d % (8*Q) == 1 else -d
            assert signed == 1 + 8*Q*value
            seen.add(value)
            count += 1
    print("triangle cases, min and max score", count, min(seen), max(seen))

    h = ratio(Z, Y)
    assert h == (3, 4, 2, 0, 1)
    common = [(2, h), (-2, h)]
    assert orders(relations(common)) == (1, [1]*5)
    # A separate rebase preserves the two readings and spoils cancellation.
    bad = [(2, h), (-2, (4, 3, 2, 1, 0))]
    det, data = orders(relations(bad))
    assert det > 1 and data[-1] > 1
    print("separate conjugation at score zero", int(det), data)
    for g in permutations(SHEETS):
        conjugate = tuple(g[h[g.index(i)]] for i in SHEETS)
        assert orders(relations([(-2, conjugate)])) == (239**2, [1] + [239]*4)
    print("common relabelings", 120)


if __name__ == "__main__":
    test_all()
