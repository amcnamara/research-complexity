"""Audit free coordinates and gate accounting for one-based locality-two prints."""
from itertools import product


def sorted_names(j):
    # Each digit is fixed zero, fixed one, or a free pin.  Record both extrema.
    m = (1 << j) + 1
    width = m.bit_length()
    left = [-1] * (m + 1)
    right = [-1] * (m + 1)
    for digits in product((0, 1, 2), repeat=width):
        low = sum(1 << i for i, digit in enumerate(digits) if digit == 1)
        high = sum(1 << i for i, digit in enumerate(digits) if digit)
        if low and high <= m:
            k = digits.count(2)
            left[high] = max(left[high], k)
            right[low] = max(right[low], k)
    # Independent offsets give a legal pair iff max(first) < min(second).
    kmax = -1
    best = -1
    for a, b in zip(left, right):
        if kmax >= 0 and b >= 0:
            best = max(best, kmax + b)
        kmax = max(kmax, a)
    assert best == 2*j - 3
    return best


def audit(m, r, fixed, blocks, *, original=False):
    ell = m.bit_length()
    D = 1 << r
    B = ((fixed + D)//D)*D
    if original:
        assert B == D
    assert r >= 1 and B > fixed and B + blocks*D - 1 <= m
    assert B + D - 1 < B + (blocks-1)*D
    N = 2*m*(6 + 2*ell)
    rows = m - fixed - blocks*D
    assert rows >= 3
    per_side = n = 2*r*rows
    one_field = 2*r*rows  # both maps
    q = N - 2*n
    assert per_side == one_field and q == 4*(m*(ell-r+3) + r*(fixed+blocks*D))
    assert q == 2*(rows*(6+2*(ell-r)) + (m-rows)*(6+2*ell))
    if blocks == 11:
        projection = 4*n - 2
        pair = 9*n//2 - 2
        parent = 5*n - 4*r - 2
        last = 5*n - 2*r - 2
        assert projection < pair <= parent < last
        assert 5*N - 2*last == 5*q + 4*r + 4
        assert (11*n//2 - 4*r - 2) - parent == n//2
    return (m, ell, r, n, N, q)


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    print("maximum free pair bits at power plus one", [sorted_names(j) for j in range(3, 12)])
    count = original = 0
    for j in range(6, 257):
        for m in ((1 << j) - 1, 1 << j, (1 << j) + 1):
            if m < 64:
                continue
            ell = m.bit_length()
            log = (ell - 1).bit_length()
            r = max(1, ell-log-4)
            for fixed, blocks in ((30, 11), (24, 8)):
                audit(m, r, fixed, blocks)
            count += 1
            if ell >= 13:
                record = audit(m, ell-2*log, 30, 11, original=True)
                original += 1
                if j == 16:
                    print("m, ell, r, n, N, q", record)
    print("widths with two layouts", count, "original asymptotic choice", original)
