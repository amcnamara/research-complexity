"""Finite checks of two-gate slab examples. Run in this directory or by path."""

from coverage import audit, outer


def geometry(k, b, s):
    unit = s or 72
    K = 1 << k
    w = (K//unit+b)*unit
    assert K % unit and 0 < abs(K-w) < unit
    s = s or w//2
    return w, s, w//s


def slab(k, b, x, y):
    # Gate 2 incorporates comparison of one x bit to b in its table.
    xk = (x >> k) % 2
    y0, y1 = y % 2, (y//2) % 2
    row = 1-y0 if b else y0 ^ y1
    high = not (xk == b and (y1 if b else row))
    return 2 if high else (row if b else y1)


def census(k, b, side):
    w, s, t = geometry(k, b, side)
    K = 1 << k
    a, z = (K, 2*K) if b else (1, K)
    labels = outer(w)
    for x in range(1, 2*w):
        for y in range(1, w):
            value = slab(k, b, x, y)
            if a <= x < z and y % 4 in (1+b, 2+b):
                assert value == (b ^ (y % 4 == 2+b))
                labels[x, y] = value
            else:
                assert value == 2
    hit, counts, positives, _ = audit(s, t, 0, b, labels)
    assert hit[b] == w//2 and hit[1-b] == 1
    left, right = (a-1)//s, (z-1)//s
    assert left < t <= right
    wrong = (t-b, 0)
    assert wrong[0] == (left if b else right)
    assert len(counts) == 2*t and len(positives) == t
    for x in (left, right):
        for j in range(t):
            assert counts[x, j] == s//4+((x, j) == wrong)
            positive = (x >= t) == b
            assert positives[x, j] == (s//4 if positive else 0)
    # The exterior mistake is a single positive face in the opposite half.
    assert labels.get((w, 1), 2) == (2 if b else 0)
    assert labels.get((w+1, 1), 2) == (2 if b else 0)
    return hit.total()


def lengths(k, b, side):
    w, s, t = geometry(k, b, side)
    size = int.bit_length
    i = size(2*w)+size(w)
    index = size(i+3)
    for radius in (0, t-1):
        header = 2*(size(s)+size(t)+max(1, size(radius)))+3
        for u in (0, 1):
            N = header+i+12+6*index+u*(i+1)
            K = 4+2*u+2*int(bool(radius and side))
            assert N >= K*size(w)
            # Exact comparison of 2/T with 2^(-N/K) and a nearby slower rate.
            T = w//2+1
            assert (1 << (N+K)) > T**K
            if k >= 4096:
                assert (1 << (N+K+1)) <= T**(K+1)


if __name__ == "__main__":
    boards = full = 0
    for b in (0, 1):
        for side in (0, 36):
            for k in (8, 9):
                full += census(k, b, side)
                boards += 1
            for k in (*range(8, 80), 4096, 8192):
                lengths(k, b, side)
    print(boards, "two-gate boards,", full, "full faces, and 1184 length checks")
