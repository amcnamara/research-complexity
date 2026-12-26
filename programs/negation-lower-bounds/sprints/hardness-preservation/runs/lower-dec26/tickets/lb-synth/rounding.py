"""Check the integer comparisons only. Run with python3 -B rounding.py."""

from math import comb, isqrt


def lg(n):
    assert n > 0
    return n.bit_length() - 1


def base(n):
    return lg(n) - lg(lg(n))


def witness(n):
    return base(n) - 1 - lg(lg(lg(n)) + 1)


def root_bits(n):
    return comb(isqrt(n // 8), 2)


def prime_at_least(x):
    assert x > 2
    p = x | 1
    while any(p % d == 0 for d in range(3, isqrt(p) + 1, 2)):
        p += 2
    return p


def check_lengths():
    # On each interval Q is constant. Test both endpoints and intervening
    # changes of the floor log. The upper comparator also jumps after powers.
    tests = set()
    for w in range(5, 4097):
        start, stop = 8 * w**2, 8 * (w + 1)**2 - 1
        tests.update((start, stop))
        for k in range(lg(start), lg(stop) + 1):
            tests.update(x for x in (2**k, 2**k + 1) if start <= x <= stop)
    drops = {}
    for n in sorted(tests):
        N = root_bits(n)
        assert 16 * N < n <= 32 * N
        assert lg(n) - lg(N) in (4, 5)
        drops.setdefault(base(n) - base(N), (n, N))
        # The assumed upper bound is ceil(log n) - 1.
        assert (n - 1).bit_length() - 1 - witness(n) == (
            (n & (n - 1) != 0) + lg(lg(n)) + lg(lg(lg(n)) + 1)
        )
    assert set(drops) == {3, 4, 5}
    print("lengths", len(tests), "drops and first examples", drops)
    for i in range(3, 14):
        d = 3 * 2**i
        for n, delta in [(2**(2*d+3), 5), (3 << (2**i-1), 3), (3 << (d-1), 4)]:
            assert base(n) - base(root_bits(n)) == delta


def powers():
    # These lengths make the paper's real-valued prime threshold integral.
    print("log2(n), m, j, ambient witness, upper - witness")
    for t in range(5, 13):
        r = 2**t
        n = 2**r
        N = root_bits(n)
        m = prime_at_least(r**2 * t**3)
        j = lg(N // m)
        assert j >= 1 and m * 2**j <= N < m * 2**(j+1)
        assert 2 * m * (2**j - 1) + N <= 3 * N < n
        assert witness(n) > j
        # With epsilon fixed to one, j+1 does not reach this literal real threshold.
        assert 2**(j+1) * r**2 * t**3 < n
        print(r, m, j, witness(n), r - 1 - witness(n))


if __name__ == "__main__":
    check_lengths()
    powers()
