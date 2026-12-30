"""Exact small checks for rank.md and common.md."""

from itertools import product, combinations
from math import isqrt

from replay import basis


def unit(i, width=9):
    return tuple(int(j == i) for j in range(width))


def special():
    # Slot values. First column = active left literal, last = common slot.
    slots = [tuple([1] + [1+int(i == j) for j in range(8)]) for i in range(9)]
    assert len(basis(slots)) == 9
    normals = [unit(j+1, 10) for j in range(9)] + [(-1, 1)+(0,)*8]
    assert len(basis(normals)) == 10  # common vector forced to zero
    groups = []
    for j in range(10):
        fixed = j % 9
        origin = unit(-1 if j < 9 else 0)
        raw = [origin] + [tuple(a+b for a, b in zip(origin, unit(i)))
                          for i in range(9) if i != fixed]
        rows = [(1, *x) for x in raw]
        assert all(all(bit in (0, 1) for bit in row) for row in rows)
        assert all(sum(a*b for a, b in zip(row, normals[j])) == 0 for row in rows)
        assert len(basis(rows)) == 9
        # Label constant and the nine varying mixed coefficients.
        groups.append([unit(j, 10) + row[1:] for row in rows])
    # Each group's variation spans all nine directions except 'fixed'.
    # Once a list is touched all its nine slots occur. Check the full list
    # for each subset of labels using its independent difference directions.
    subsets = 0
    for k in range(1, 11):
        for labels in combinations(range(10), k):
            varied = {i for j in labels for i in range(9) if i != j % 9}
            rank = k + len(varied)
            assert rank <= 1+8*k
            if k <= 2 or k == 10:
                assert rank == len(basis(row for j in labels for row in groups[j]))
            subsets += 1
    return len(groups), subsets


def arithmetic():
    checked = 0
    for m in [*range(128, 301), 512, 1024, 4096]:
        g = isqrt(m)
        q = 32 * (isqrt(m-1)+1)
        assert 4*g*m >= 2*(g-1)*(m+1)
        assert 4*m*m >= m*m + g*(2*m+1)
        assert 2*m - 8*m*g < 0
        for length in range(g, m+1):
            assert 16*(g*q + length-1) < q*q
            assert (m+1)*g + (2*m+g.bit_length())*length <= 5*m*length
            assert 4*m*length >= 2*length*(m+1)
            checked += 1
    return checked


def table():
    # Small two-label table with one row and one column forbidden. A losing
    # matching of size two uses fresh symbols after the forbidden ones.
    q = 4
    sizes = [0, 0, 0]
    for row, col, x1, y1, x2, y2 in product(range(q), repeat=6):
        available = {(x, y) for x, y in [(x1, y1), (x2, y2)] if x != row and y != col}
        sizes[len(available)] += 1
    safe = (q-1)**2
    unsafe = q*q - safe
    assert sizes == [q*q*unsafe**2, q*q*safe*(2*unsafe+1), q*q*safe*(safe-1)]
    return sizes


if __name__ == "__main__":
    print("special bases and subsets:", special())
    print("dimension and union estimates:", arithmetic())
    print("table outcomes with 0, 1, 2 fresh cells:", table())
