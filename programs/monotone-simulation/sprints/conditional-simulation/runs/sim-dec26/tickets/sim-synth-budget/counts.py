"""Finite bookkeeping only. All logarithm boundaries below use integers."""

from math import comb, isqrt


def ceil_log(x):
    assert x >= 1
    return (x - 1).bit_length()


def threshold(n):
    r = n.bit_length() - 1
    return r - (r.bit_length() - 1)


def check_count(p, c):
    d = 1 << c
    if p <= d:
        return
    count = (p + d - 1) // d
    q = ceil_log(p) - c
    assert ceil_log(count) == q
    assert (d << (q - 1)) < p <= d << q


def check_exclusion(n):
    # Try three illustrative offsets, not estimates of the theorem's constant.
    for offset in (0, 1, 5):
        ell = threshold(n) - offset - 1
        if ell < 0:
            continue
        k = 1 << ell
        assert ceil_log(k) == ell and ceil_log(k + 1) == ell + 1
        assert ceil_log(k) + offset < threshold(n) <= ceil_log(k + 1) + offset


def least_prime(x):
    while any(x % d == 0 for d in range(2, isqrt(x) + 1)):
        x += 1
    return x


def k3(t):
    # n = 2^(2^t) gives integral log n and log log n for prime selection.
    n = 1 << (1 << t)
    w = isqrt(n // 8)
    q = comb(w, 2)
    m = least_prime((1 << (2 * t)) * t**3)
    j = (q // m).bit_length() - 1
    assert j >= 1 and (m << j) <= q < (m << (j + 1))
    p = 2 * m * ((1 << j) - 1) + q
    assert p <= 3 * q and 16 * q <= n
    check_exclusion(q)
    for c in range(1, 7):
        check_count(p, c)
    print(f"t={t}, prime={m}, j={j}, h(Q)={threshold(q)}, U_1={ceil_log(p)-1}")


def main():
    for n in range(2, 4097):
        check_exclusion(n)
        assert ceil_log(n + 1) - ceil_log(n) == int(n & (n - 1) == 0)
        for c in range(1, 9):
            check_count(n, c)
    for v in range(4, 2049):
        n = comb(v, 2)
        a = comb((v + 1) // 2, 2)
        check_exclusion(n)
        for c in range(1, 9):
            check_count(n - a + 1, c)
    for t in range(5, 9):
        k3(t)


if __name__ == "__main__":
    main()
