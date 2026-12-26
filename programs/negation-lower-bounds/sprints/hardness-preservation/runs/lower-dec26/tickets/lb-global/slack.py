"""Integer tests of the one-bit transfer and the boundary of this band count."""
from math import comb, isqrt, log2


def span(m, t, spare):
    d = m // (spare // t + 1) + 1
    assert t * (m // d) <= spare
    assert d == 1 or t * (m // (d-1)) > spare
    return d


def first_prime(low):
    m = low | 1
    while any(m % i == 0 for i in range(3, isqrt(m)+1, 2)):
        m += 2
    return m


def check():
    trials = 0
    for m in range(1, 45):
        for t in range(1, 16):
            for spare in range(2*t*m+1):
                span(m, t, spare)
                trials += 1
            for d0 in range(1, m+2):
                assert t*(m//(d0+1)) < (t*m+d0-1)//d0
    print("width tests", trials)
    print("log n, q near sigma, d, d log(m)/log(n), d at n/log n")
    lengths = 0
    root_tests = 0
    for ell in range(5, 12):
        L = 2**ell
        n = 2**L
        m = first_prime(L**2 * ell**3)
        w = isqrt(n//8)
        Q = w*(w-1)//2
        j = (Q//m).bit_length()-1
        t = 2*(2**j - 1)
        assert j >= 1 and t*m + Q <= 3*Q <= 3*n//16
        sigma = n*ell//L
        near = (sigma-1).bit_length()
        d0 = int(L/log2(m))
        assert m**d0 <= n < m**(d0+1)
        bands = (t*m + d0 - 1)//d0
        local = t*(m//(d0+1))
        for p in (0, j, near-1, near, L):
            qroot = ((1 << p) + bands-2).bit_length()
            assert local + (1 << p) - 1 < (1 << qroot)
            root_tests += 1
        print("ROOT d0", d0, "log_n states",
              round(log2(sum(comb(m,k) for k in range(d0+2)))/L, 4))
        for q in {j, j+1, L-ell, near-1, near, near+1, L-1, L}:
            spare = 2**(q-1)
            d = span(m, t, spare)
            assert t*(m//d) + spare-1 < 2**q
            assert 8*(d-1)*spare <= n
            if q == j:
                assert d == m+1
            lengths += 1
        d = span(m, t, 2**(near-1))
        print(L, near, d, round(d*log2(m)/L, 4), span(m, t, 2**(L-ell-1)))
    print("K3 length/budget pairs", lengths, "ROOT matches", root_tests)


if __name__ == "__main__":
    check()
