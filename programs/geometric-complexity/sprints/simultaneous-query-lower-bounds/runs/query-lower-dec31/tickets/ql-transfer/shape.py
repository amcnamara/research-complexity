"""Exact controls for a two-stage coordinate restriction."""
from itertools import combinations, product

from controls import rank


def skew():
    # Upper entries (1,2), (1,3), (2,3) vary independently.
    generators = [
        [[0, a, b], [-a, 0, c], [-b, -c, 0]]
        for a, b, c in ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    ]

    def take(rows, cols):
        return rank([[g[i][j] for i in rows for j in cols] for g in generators])

    assert take(range(3), [2]) == take([2], range(3)) == 2
    assert take([0, 1], [0, 1]) == 1
    assert take([0, 1], [1, 2]) == 3
    # The projected pencil evaluated on row zero is onto the last two entries.
    assert take([0], [1, 2]) == 2
    return 1, 3


def pencils():
    # All tuples of two or three distinct nonzero binary 2-by-2 matrices.
    matrices = list(product((0, 1), repeat=4))[1:]
    parameters = list(product((0, 1, 2), repeat=2))
    # Degree <= 2 minors attain their maximum nonvanishing size on this grid.
    count = checks = 0
    for size in (2, 3):
        for space in combinations(matrices, size):
            d = rank(space)

            def columns(rows, z):
                return [[sum(W[2*i+j]*z[j] for j in range(2)) for i in rows]
                        for W in space]

            def outputs(rows, x):
                return [[sum(W[2*i+j]*x[i] for i in rows) for j in range(2)]
                        for W in space]

            all_rows = range(2)
            rho = max(rank(columns(all_rows, z)) for z in parameters)
            eta = max(rank(outputs(all_rows, x)) for x in parameters)
            assert d <= rho*eta
            signs = list(product((-1, 1), repeat=2))
            assert sum(rank(outputs(all_rows, x)) for x in signs) >= eta*2
            for I in combinations(all_rows, rho):
                if max(rank(columns(I, z)) for z in parameters) < rho:
                    continue
                eta_I = max(rank(outputs(I, x)) for x in parameters)
                assert eta_I <= eta
                for J in combinations(range(2), eta_I):
                    if max(rank([[v[j] for j in J] for v in outputs(I, x)])
                           for x in parameters) < eta_I:
                        continue
                    assert rank([[W[2*i+j] for i in I for j in J] for W in space]) == d
                    checks += 1
            count += 1
    return count, checks


if __name__ == "__main__":
    print("skew ranks, independent and successive", skew())
    print("spaces in generator presentation, successive pivot checks", pencils())
