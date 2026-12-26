"""Integer checks for the size calculation. No circuit premise is tested."""

from math import comb, isqrt

from rounding import base, lg, witness


def cap(v):
    w = lg(v)
    return 1 << (w // (5 * (2 + (w - 1).bit_length())))


def check_cost(N, q, s):
    R = 1024 * (N + 1) * 2**q
    V = R * (s + 4 + q + 1) + 40 * (R + 1)**3 + 6
    assert V < 2**43 * N**6 * (s + 1)


def side(v, ell):
    k = (ell - 1).bit_length()
    S = (4 * k)**k
    assert ell < S and S**5 <= v and 7 * ell + 2 <= v // 2


def degree_cut(v, A, c):
    N = comb(v, 2)
    d = c * (A + 7)
    ell = d * (lg(N) + 1)
    if ell > cap(v):
        return False
    side(v, ell)
    last = lg(N // (13824 * ell))
    D = (13824 * d - 1).bit_length()
    assert base(N) - D - 1 <= last
    assert 13824 * ell * 2**last <= N < 13824 * ell * 2**(last + 1)
    assert ell // c == (A + 7) * (lg(N) + 1)
    return True


def main():
    prices = degrees = capped = uncapped = 0
    for k in range(44, 121):
        for N in [2**k, 2**k + 1, 2**(k + 1) - 1]:
            for q in [0, 1, k // 2, k - 1, k]:
                for s in (0, 1, N, N**7):
                    check_cost(N, q, s)
                    prices += 1

    # Native and root lengths. All c values are illustrative.
    for k in (256, 512, 1024, 2048, 4096, 8192, 16384, 32768, 65536):
        for v in (2**k - 1, 2**k, 2**k + 1):
            N = comb(v, 2)
            for A in (0, 1, 2, 10, 50, 1000):
                for c in (2, 5, 64, 513):
                    degrees += degree_cut(v, A, c)
            for n in (N, 8 * v**2, 8 * (v + 1)**2 - 1):
                assert n == N or isqrt(n // 8) == v
                assert N <= n <= 32 * N
                for q in (0, witness(n), base(n)):
                    quotient = N // (13824 * 2**q)
                    ell = min(cap(v), quotient)
                    assert 13824 * ell * 2**q <= N
                    assert ell == cap(v) or N < 13824 * (ell + 1) * 2**q
                    if ell >= 64:
                        side(v, ell)
                        capped += ell == cap(v)
                        uncapped += ell < cap(v)
    assert min(prices, degrees, capped, uncapped) > 0
    print("vote costs", prices, "degree cutoffs", degrees,
          "capped scales", capped, "uncapped scales", uncapped)


if __name__ == "__main__":
    main()
