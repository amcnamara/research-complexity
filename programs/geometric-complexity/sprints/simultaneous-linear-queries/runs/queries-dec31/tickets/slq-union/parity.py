"""Exact tests for the real six-slot obstruction and parity-table decoder."""
from itertools import product, permutations

# Slots A,B,C',P,Q,R and their three output coordinates.
V = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1), (1, 0, 1))
# Triple (input position, output position, twice the coefficient array).
DEMAND = (
    (0, 0, (2, 0, 0, 0, 0, 0)),
    (1, 1, (0, 2, 0, 0, 0, 0)),
    (2, 2, (0, 0, 2, 0, 0, 0)),
    (3, 0, (0, -2, 0, 2, 0, 0)),
    (4, 1, (-2, 0, 0, 2, 0, 0)),
    (5, 1, (0, 0, -2, 0, 2, 0)),
    (6, 2, (0, -2, 0, 0, 2, 0)),
    (7, 2, (-2, 0, 0, 0, 0, 2)),
    (8, 0, (0, 0, -2, 0, 0, 2)),
    (9, 0, (0, 0, 0, 1, -1, 1)),
    (9, 1, (0, 0, 0, 1, 1, -1)),
    (9, 2, (0, 0, 0, -1, 1, 1)),
)


def span(vectors):
    space = {0}
    for v in vectors:
        space |= {x ^ v for x in space}
    return space


def binary_failure():
    # The first three singleton constraints force the first three vectors.
    candidates = []
    for tail in product(range(8), repeat=3):
        w = (1, 2, 4)+tail
        if all(1 << s in span(w[h] for h, c in enumerate(coef) if c)
               for i, s, coef in DEMAND[:9]):
            candidates.append(w)
    assert candidates == [(1, 2, 4, 3, 6, 5)]
    assert span(candidates[0][3:]) == {0, 3, 5, 6}
    print("512 possible tails, one survives nine rows, none survives row ten")


def char(word, x):
    return (-1)**((word & x).bit_count() % 2)


def table_test(tags):
    # Build the affine flat on the actual incident frequencies for each slot.
    # The base and basis can change with tags, never with the sign query.
    tables, bases, shifts = [], [], []
    for h in range(len(V)):
        requests = [(1 << i) ^ tags[s] for i, s, coef in DEMAND if coef[h]]
        base, basis = requests[0], []
        for t in requests:
            if t ^ base not in span(basis):
                basis.append(t ^ base)
        bases.append(basis)
        shifts.append(base)
        coordinates = {}
        for indices in range(1 << len(basis)):
            t = base
            for r, direction in enumerate(basis):
                if indices >> r & 1:
                    t ^= direction
            coordinates[t] = indices
        table = []
        for y in range(1 << len(basis)):
            table.append(tuple(coef[h]*char(coordinates[(1 << i) ^ tags[s]], y)
                               if coef[h] else 0 for i, s, coef in DEMAND))
        tables.append(table)
    for x in range(1024):
        # One choice per slot for every output and every data matrix unit.
        picked = [sum((char(t, x) < 0) << r for r, t in enumerate(basis))
                  for basis in bases]
        for p, (i, s, _) in enumerate(DEMAND):
            for j in range(3):
                got = sum(tables[h][y][p]*char(shifts[h], x)*V[h][j]
                          for h, y in enumerate(picked))
                got *= char(tags[j], x)
                assert got == 2*char(1 << i, x)*(s == j)
    print(tags, "1024 sign words, 12 matrix units, six probes,", sum(map(len, tables)),
          "labeled measurements")


def check_hash():
    # Six projective directions. For each genuine pair and all orders count
    # the fraction of maps of the only nonzero normalized value (one) to a bit.
    for _, s, coeff in DEMAND[3:9]:
        a, b = (V[h] for h, c in enumerate(coeff) if c)
        ok = 0
        for order, mask in product(permutations(range(3)), range(8)):
            first = next(i for i in order if a[i] or b[i])
            ok += first != s and (mask >> s & 1)
        assert ok == 12
    print("six pair tests, each retains 12 of 48 order and bit choices")


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    binary_failure()
    check_hash()
    table_test((0, 0, 0))
    table_test((5, 131, 26))
