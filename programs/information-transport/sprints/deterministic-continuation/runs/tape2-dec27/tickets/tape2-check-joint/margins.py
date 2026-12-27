"""Integer checks of the parameter margins in review.md, not a simulation."""
from math import isqrt


def ceiling_log(x):
    return (x - 1).bit_length()


def check(n, num, den, g):
    # Test integral exponents and one half-integral exponent.
    exponent, rest = divmod(n * num, den)
    assert rest == 0 or 2 * rest == den
    s = 1 << exponent if rest == 0 else isqrt(2 << (2*exponent))
    ell = ceiling_log(s)
    D = s * ell
    N = 1 << n
    # Bracket Z by integer bit lengths. No huge catalogue power needed.
    M = n + s + 2
    low = M.bit_length() - 1 + s * ((3*M*M).bit_length() - 1)
    high = ceiling_log(M) + s * ceiling_log(3*M*M)
    assert D <= low <= high <= 4*D
    assert ceiling_log(low) == ceiling_log(high)
    smallest = 1 << (14 + ceiling_log(high))
    assert 2**14 * high <= smallest <= N//2
    assert smallest//2 < 2**14 * low

    d = (4*den + num-1) // num
    t = (D.bit_length()-1)//2 - 8
    q = 1 << t
    k = q // (2*d)
    h = k*q//2
    w = h // (4096*g)
    assert D < (q*q << 18) and (q*q << 16) <= D
    assert (h * d << 21) >= D and w > 0
    assert k*q - d*k*(k-1)//2 >= h
    l = 1 << ((ell//2).bit_length() - 1)
    # Include indicator and field arithmetic, and slack for high-bit
    # selection, constant wires, negations and final output.
    cost = 4*q*q//l + 2*l + (1 << l) + 14*d*t*t + 16*n
    assert s//4 + cost <= s

    for B in (smallest, N//2):
        assert B % q == 0 and (B.bit_length()-1-t-1)//t <= d
        # c = 1/(2^40*g*d). Test the read threshold itself, not one less.
        cutoff = isqrt(B*B*D-1)//((1 << 40)*g*d) + 1
        crossings = 2*cutoff//w
        assert 16*q*crossings <= B
        intact = B//(2*q) - crossings
        groups = intact//(2*k) - 1
        assert 16*h*groups >= B
        pool = (3*groups+3)//4
        m = (8*high + h-1)//h
        assert m <= pool and B*m <= 192*low*pool
        assert 8*1152*high <= B
    return ell, ceiling_log(smallest), n-1


if __name__ == "__main__":
    for case in ((1009*256, 1, 1009), (257, 1, 2), (2048, 63, 64)):
        for width in (1, 7):
            print(case, width, check(*case, width))
