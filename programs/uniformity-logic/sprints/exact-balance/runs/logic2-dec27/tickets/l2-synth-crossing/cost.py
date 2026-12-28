"""Exact arithmetic for the weighted Chebyshev comparison."""
from fractions import Fraction as Q


def T(t, degree):
    x, y = 1, t
    for _ in range(degree):
        x, y = y, 2*t*y-x
    return x


def product_price(size, d):
    # sum of |coefficients| with the j-th coefficient charged 2^j.
    c = Q(size+1, size)
    prev, now = [Q(1)], [c, -2]
    for j in range(1, d+1):
        assert sum(abs(x)*2**i for i, x in enumerate(now)) <= 13**j
        assert now[0] == T(c, j) >= 1+Q(j*j, size)
        assert all(((-1)**i)*x >= 0 for i, x in enumerate(now))
        out = [Q(0)]*(len(now)+1)
        for i, x in enumerate(now):
            out[i] += 2*c*x
            out[i+1] -= 4*x
        for i, x in enumerate(prev):
            out[i] -= x
        prev, now = now, out


def scan():
    tests = 0
    for size in range(1, 33):
        q = Q(1, size)
        product_price(size, 24)
        for j in range(1, 13):
            peak = T(1+q, j)
            for i in range(2*size+1):
                x = Q(i, 2*size)
                value = peak-T(1+q-2*x, j)
                assert 0 <= value <= peak+1
                if i == 0:
                    assert value == 0
                if x >= q:
                    assert value >= peak-1
                tests += 1
    return tests


def budget():
    cases = 0
    for a in (1, 2, 3, 10):
        power = 4*a+1
        for k in (2, 9, 576, 10000):
            B = 1 << (4*(1+(k-1)*power)-1).bit_length()
            for j in (128, 256, 512, 1024, 2048, 4096):
                n = 1 << j
                M = 2*n//B
                H = M//B
                assert 2*n+(k-1)*power*(2*M+H.bit_length()-1) <= 4*n
                # Do not silently assume this bound small on every block.
                # Check the asymptotic rate after factoring out all constants.
                assert 13**(a*j)*n <= n**power
                for c in (1, 2, 33):
                    assert Q((a*j)**2, c*j*j) == Q(a*a, c)
                    cases += 1
    return cases


if __name__ == "__main__":
    print("weighted wave points and budgets", scan(), budget())
