"""Integer guards and small interval controls. No circuit search."""
from itertools import product
from math import isqrt


def check_window(n, S):
    N = 1 << n
    r = S // (64 * n*n)
    f, g = S.bit_length() - 1, r.bit_length() - 1
    K = g * r
    R = 1 << (K-1).bit_length()
    B = N // (n * R)
    H = (2*f+6) * S + f + 2
    h = R // 2
    assert K <= R < 2*K and R*B*n == N and B >= 2048*n
    assert 4*(K-4*(K//16)-2)*B*n >= N and 64*H <= 3*N
    assert (B-1)*n*(h*N+h*(h-1)) < N*N
    s = H // (n*(K-2)) + 1
    assert 1 <= s < B and H+1 <= s*n*(K-2)
    m = g//2
    assert m*(1 << m) <= r and 6*r*m >= R and f <= 4*g


def positions():
    # On the scaled grid the identity donor is evaluated at the changed address.
    for R in (2, 4, 8):
        changed = [i ^ (i//R & 1) for i in range(16)]
        assert sorted(changed) == list(range(16))
        shifts = [{changed[i] ^ i for i in range(j, j+R)} for j in range(0, 16, R)]
        assert all(len(offsets) == 1 for offsets in shifts)
        assert all(left != right for left, right in zip(shifts, shifts[1:]))
    print("3 invertible row shears, different translations on every neighboring pair")

    # A switch indicator toggles a label. The labels specify only the cut set.
    # An edge can be affected only if some cut occurs within its two blocks.
    tests = 0
    for width in (1, 2, 4):
        for labels in product((0, 1), repeat=16):
            changes = sum(a != b for a, b in zip(labels, labels[1:]))
            blocks = [labels[i:i+width] for i in range(0, 16, width)]
            possible = sum(len(set(x+y)) > 1 for x, y in zip(blocks, blocks[1:]))
            assert possible <= 2*changes
            tests += 1
    print(tests, "interval patterns with at most two affected edges per change")


if __name__ == "__main__":
    for n in (64, 128, 256, 512, 1024, 2048, 4096):
        bottom = (1 << 21) * n**3
        top = (1 << n) // (64*n)
        for S in (bottom, isqrt(bottom*top), top):
            check_window(n, S)
    print("21 parameter checks including both threshold endpoints")
    positions()
