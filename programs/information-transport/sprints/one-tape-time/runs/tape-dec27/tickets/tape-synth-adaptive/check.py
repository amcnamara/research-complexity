"""Structural tests for halves.md. No circuit minimization or membership tests."""

from itertools import product
from math import isqrt


def check_grid(m, rows, groups, bits):
    size = 1 << m
    half = size // 2
    high = size // rows
    assert high % 2 == 0 and bits % 2 == 0 and high >= groups * bits
    labels = [(high * j // bits + g) for g in range(groups) for j in range(bits)]
    assert len(set(labels)) == groups * bits
    assert min(labels) == 0 and max(labels) < high
    cells = set()
    linear = aligned = wide = 0
    for r, g in product(range(rows), range(groups)):
        block = [r + rows * labels[g * bits + j] for j in range(bits)]
        assert all(0 <= t < size and t % rows == r for t in block)
        assert all(block[i] + half == block[i + bits // 2] for i in range(bits // 2))
        assert cells.isdisjoint(block)
        cells.update(block)
        # Direct scan. The extremal prefix discrepancies also test every
        # difference of two prefix counts with one bound on their range.
        active = set(block)
        prefix = [0]
        for t in range(size):
            prefix.append(prefix[-1] + int(t in active))
        diffs = [size * count - bits * p for p, count in enumerate(prefix)]
        assert max(diffs) - min(diffs) < 2 * size
        wide += size * (size + 1) // 2
        for start in range(half + 1):
            assert prefix[start + half] - prefix[start] == bits // 2
            linear += 1
        # On short words exercise all selectors, without using the interval rule.
        if size <= 16:
            for mask in range(1 << half):
                chosen = {i if (mask >> i) & 1 else i + half for i in range(half)}
                assert len(active & chosen) == bits // 2
                aligned += 1
    assert len(cells) == rows * groups * bits
    return linear, aligned, wide


def placement():
    layouts = halves = selectors = intervals = 0
    for m in range(2, 9):
        for p in range(m):
            for b in range(2, min(16, 1 << (m-p)) + 1, 2):
                for g in range(1, min(3, (1 << (m-p)) // b) + 1):
                    small, align, wide = check_grid(m, 1 << p, g, b)
                    halves += small
                    selectors += align
                    intervals += wide
                    layouts += 1
    print("Grids", layouts, "half checks", halves, "transversal checks", selectors,
          "intervals bounded by prefix ranges", intervals)


def join(left, right, split):
    return tuple(a if j in split else b for j, (a, b) in enumerate(zip(left, right)))


def control():
    # A distinct union-of-equalities test. Each split separately needs
    # exponentially many safe products. Together two suffice.
    leading, central = {0, 1}, {1, 2}

    def good(w):
        return w[0] == w[1] or w[1] == w[2]

    pairs = 0
    for q in range(1, 8):
        n = 1 << q
        for i, j in product(range(n), repeat=2):
            a, b = i ^ (n-1), j ^ (n-1)
            assert good(join((a, i, i, 0), (b, j, j, 0), leading)) == (i == j)
            assert good(join((i, i, a, 0), (j, j, b, 0), central)) == (i == j)
            pairs += 2
    for split in (leading, central):
        u, v = (1, 0, 0, 0), (0, 0, 1, 0)
        assert good(u) and good(v)
        assert not good(join(u, v, split)) or not good(join(v, u, split))
    print("Ordered joins", pairs, "two incompatible words checked on both splits")


def parameters():
    # Exact arithmetic normalized by R. Take s=2^h, m=2^(h/2) without
    # constructing a table, a dictionary, the address width m or the number M.
    n = 0
    for h in (1 << j for j in (16, 18, 20, 25, 30, 40)):
        ell = h.bit_length()
        step = 6 * (isqrt(h*ell-1) + 1)
        bits = 2 * ((h+step+1)//2)
        d = h-30*ell
        ratio = 1 << (3*ell)  # s/R
        groups = (ratio*(h+ell)+bits-1)//bits
        cols = groups*bits
        # R >= 4*m*cols, so all physical column tests together fit in R.
        assert 0 < d < bits and (4*cols).bit_length() <= h//2-3*ell
        # R*cols < 2^(h*h) and m > h*h imply M > R*cols.
        assert h-3*ell+cols.bit_length() < h*h
        assert (h*h).bit_length() < h//2
        assert ratio*(h+ell) <= cols < ratio*(h+ell)+bits
        # Library, row, all-column and final OR overhead per row.
        overhead = 32*groups**2*bits**3 // (1 << (27*ell)) + 1 + 4*h + 6
        assert step*(cols + overhead*d) <= ratio*(d*step + 40*ell*(bits-d))
        # A conservative test for a positive exponent in (3) even with
        # a length between one and two thirds and a loss of two per block.
        assert h >= 6*ell  # R >= ratio
        t_scaled = (40*ratio**2*ell + step-1)//step + 1  # upper for ratio*T/R
        loss = groups * ratio * (bits-d + 5 + 2*bits.bit_length()) + t_scaled*bits
        assert cols*ratio > 3*loss
        n += 1
    print("Integer parameter checks", n)


if __name__ == "__main__":
    placement()
    control()
    parameters()
