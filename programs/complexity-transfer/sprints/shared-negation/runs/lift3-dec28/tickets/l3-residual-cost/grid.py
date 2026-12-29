"""Check the bounded-prefix obstruction and a raw port realization."""
from itertools import combinations
from replay import rounds, score


def code(n, p, r):
    out, lo = 0, 0
    for j, w, a, b in rounds(n):
        t = lo + w//2+1
        q = (p >> (n-a)) << (n-a)
        yes = score(q, n)+r >= t
        if yes:
            lo = t
        out = 2*out+yes
    assert lo == score(p, n)+r
    return out


def check(board, H):
    m = len(board)
    n = m.bit_length()-1
    assert m == 1 << n and H >= n
    for p, row in enumerate(board):
        assert len(row) == m and 0 <= row[0] < row[-1] < (1 << H)
        assert all(x < y for x, y in zip(row, row[1:]))
        assert p == 0 or all(u < v for u, v in zip(board[p-1], row))
    # Minimum p prefix for every code prefix.
    depths = []
    for j in range(1, H+1):
        changed = [p for p in range(1, m)
                   if any((board[p][r] ^ board[p-1][r]) >> (H-j) for r in range(m))]
        width = min([m] + [p & -p for p in changed])
        depths.append(n - (width.bit_length()-1))
    widths = [m >> a for a in depths]
    assert sorted(widths, reverse=True) == widths
    for row in board:
        total = 0
        for z, y in zip(row, row[1:]):
            t = H - (z ^ y).bit_length()  # zero-based first difference
            assert y-z >= widths[t]
            total += widths[t]
        assert total <= row[-1]-row[0]
    c = 1 << (H-n)
    assert sum((1 << j)*w for j, w in enumerate(widths, 1)) <= 2*c*(c+1)*m
    return depths


def ports():
    # Counts alone suffice. Free bits use nested initial segments.
    cases = 0
    for v, w in [(128, 2), (320, 3), (513, 8), (1000, 11)]:
        P = 16*v
        m = 1+P//w
        M = 1 << (m.bit_length()-3)
        for p in range(M):
            for r in range(M):
                R = 2*M+r
                filler = R*w-v-p
                assert 0 <= filler <= P-v-(M-1)
                assert (v+p+filler)//w == R
                if p+1 < M:
                    assert (v+p+1+filler)//w == R
                if r+1 < M:
                    assert (v+p+w+filler)//w == R+1
                cases += 1
    return cases


if __name__ == '__main__':
    total = 0
    for n in range(1, 9):
        m = 1 << n
        levels = check([[code(n, p, r) for r in range(m)] for p in range(m)], n+3)
        assert all(a <= min(n, j+n.bit_length()) for j, a in enumerate(levels))
        total += m*m
    # All strictly increasing 2 by 2 boards with 3-bit codes.
    pairs = list(combinations(range(8), 2))
    tiny = 0
    for a in pairs:
        for b in pairs:
            if all(x < y for x, y in zip(a, b)):
                check([a, b], 3)
                tiny += 1
    print("small boards", tiny, "interval cells", total, "port counts", ports())
