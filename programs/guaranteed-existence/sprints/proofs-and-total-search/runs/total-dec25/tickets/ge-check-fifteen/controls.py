"""Cheap OR partitions and the transpose-complement map for small squares.
All labelled masks, without using matching or the cone calculation.
"""

from itertools import combinations, product


def run(n):
    parts = range(n)
    size = 1 << (n*n)
    full = size - 1
    cell = {(i, j): 1 << (n*i + j) for i in parts for j in parts}
    rows = [sum(cell[i, j] for j in parts) for i in parts]
    cols = [sum(cell[i, j] for i in parts) for j in parts]
    pairs = list(combinations(parts, 2))
    diags = [(cell[i, x] | cell[k, y], cell[i, y] | cell[k, x])
             for (i, k), (x, y) in product(pairs, repeat=2)]

    def flags(p, z):
        row = any(r & p == r for r in rows)
        col = any(c & z == c for c in cols)
        alt = any((a & p == a and b & z == b) or (b & p == b and a & z == a)
                  for a, b in diags)
        return row, col, alt

    transpose = [sum(cell[j, i] for (i, j), b in cell.items() if b & p)
                 for p in range(size)]
    tables = 0
    overlap = 0
    for pattern in product((0, 1, 2), repeat=n*n):
        p = sum(1 << i for i, s in enumerate(pattern) if s == 1)
        z = sum(1 << i for i, s in enumerate(pattern) if s == 2)
        pp, zz = transpose[z], transpose[p]
        assert transpose[zz] == p and transpose[pp] == z
        assert (p | z).bit_count() == (pp | zz).bit_count()
        row, col, alt = flags(p, z)
        assert not (row and col)
        assert flags(pp, zz) == (col, row, alt)
        overlap += int(row and alt)
        tables += 1

    constants = [sum(r for r, t in zip(rows, bits) if t)
                 for bits in product((0, 1), repeat=n)]
    nested = [a for a in range(size) if flags(a, full ^ a) == (True, False, False)]
    assert all(any(flags(a, full ^ a)) for a in range(size))
    count = failures = 0
    # For each winning row i require one chosen zero in each earlier row.
    for picks in product(parts, repeat=len(pairs)):
        neg = [0]*n
        for (j, i), k in zip(pairs, picks):
            neg[i] |= cell[j, k]

        def score(a):
            return sum(a & r == r and not a & z for r, z in zip(rows, neg))

        assert all(score(a) == int(a != 0) for a in constants)
        assert (sum((-1)**(a.bit_count()//n) * score(a) for a in constants) == -1)
        assert (rows[-1] | neg[-1]).bit_count() == 2*n-1
        if n >= 2:
            b = neg[-1] & rows[0]
            witness = b | rows[-1]
            assert witness in nested and score(witness) == 0
        bad = sum(score(a) != 1 for a in nested)
        assert (bad > 0) == (n >= 2)
        count += 1
        failures += bad
    print("n", n, "masks", tables, "row plus rectangle", overlap,
          "lists", count, "ordered winners", len(nested), "missed list-input pairs", failures)


if __name__ == "__main__":
    for side in (1, 2, 3):
        run(side)
