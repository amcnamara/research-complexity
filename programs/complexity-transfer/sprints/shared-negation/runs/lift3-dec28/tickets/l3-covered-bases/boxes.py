"""Exact finite checks for (17)-(20). The boxes are sets of data tuples."""
from itertools import combinations, product


def steps(rows, n):
    # Rows are subsets of the n columns. The first duplication is
    # of the row coordinate, the second of the column coordinate.
    m = len(rows)
    count = sum(r.bit_count() for r in rows)
    pairs = [((a & b).bit_count()) for a, b in combinations(rows, 2)]
    once = 2 * sum(pairs)
    twice = 2 * sum(sz * (sz - 1) for sz in pairs)
    # p0 = count/(mn), p1 = once/(m^2 n), p2 = twice/(m^2 n^2)
    assert once*n >= count**2 - m*n**2
    assert twice*m**2 >= once**2 - m**4*n
    return count, once, twice


def colors():
    small = positive = 0
    for rows in product(range(16), repeat=4):
        _, _, c = steps(rows, 4)
        small += 1
        positive += c > 0
    print("small color classes, containing a box", small, positive)
    # H=1, d1=4, d2=8. Test some colorings prescribed independently
    # of any later choice of a pair of rows and a pair of columns.
    boards = 0
    m, n = 16, 256
    for k in range(32):
        rows = [sum((((i * (2*k + 1) + j*j + i*j + k) ^ (k*j + i*i + 4))
                      .bit_count() % 2) << j for j in range(n)) for i in range(m)]
        if 2 * sum(r.bit_count() for r in rows) < m*n:
            rows = [r ^ ((1 << n)-1) for r in rows]
        count, once, twice = steps(rows, n)
        assert count*2 >= m*n
        assert once * 4**2 >= 2*m**2*n
        assert twice * 4**4 >= 2*m**2*n**2
        assert twice > 0
        boards += 1
    print("unequal boards at the recurrence threshold", boards)


def isolation():
    # r=3, g=2, H=1, 8 strings each of length 2. Group the same
    # assignment of 16 bits into rows of two free evaluations.
    checked = 0
    for labels in product(range(4), repeat=8):
        i, j = next((i, j) for i, j in combinations(range(8), 2)
                    if labels[i] == labels[j])
        fiber = [labels[k] >> u & 1 for k in (i, j) for u in (0, 1)]
        assert fiber[:2] == fiber[2:] and sum(fiber) % 2 == 0
        checked += 1
    print("all joint bit assignments on paired data with one free bit", checked)


def dimensions():
    cases = bands = zeros = 0
    for exponent in range(16, 65):
        P = 1 << exponent
        M = 16 * P
        for g in range(16, exponent+1):
            r, d = P // 256, P // (256*g)
            A = r // (2 << g)
            zeros += A == 0
            dims = [d + A * (1 << i) for i in range(1, g+1)]
            W = sum(dims)
            assert g*d <= W <= g*d+r <= 2*r
            K = M-15*W-g*d-r-2*g+1
            F = M-W-18*g*d-15*r+g
            assert min(K, F) >= M-P
            assert K + 16*W + 16*r + 19*g*d + g-1 + F == 2*M
            assert 15*W + g*d + r + 3*g-1 <= M+2*g-K <= P+3*g
            if A > 0:
                H = A - 1
                for i, di in enumerate(dims, 1):
                    assert di >= (H+1) * (1 << i)
            for delta in range(g):
                size = K+sum(15*x+1 for x in dims)+r-1+g*(d-1)+2*g+delta
                rank = K+15*W+r-1+g*(d-1)+2*g+delta
                assert (size, rank) == (M+delta, M+delta-g)
                bands += 1
            cases += 1
    print("layouts, layers, layouts with zero A", cases, bands, zeros)


if __name__ == "__main__":
    colors()
    isolation()
    dimensions()
