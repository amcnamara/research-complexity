"""Integer boundary and source/target length tests for the reported widths."""
from math import comb, isqrt


def ceildiv(a, b):
    return -(-a//b)


def two():
    cases = strict = 0
    for h in range(1, 301):
        for D in range(1, 161):
            w = ceildiv(h, D)//2
            assert (2*w-1)*D < h <= (2*(w+1)-1)*D
            if h == (2*(w+1)-1)*D:
                strict += 1
            cases += 1
    return cases, strict


def price():
    cases = 0
    for k in (1, 2, 3, 4, 9, 25, 50, 301):
        j = 4*k
        for b in (800, 2417, 10**5, 10**8, 10**12, 10**15):
            u = isqrt(b//8)
            N = comb(u, 2)
            L = isqrt(j-1)+1
            v = 80*L*u
            n = 8*v*v
            Q = comb(v, 2)
            assert v == isqrt(n//8) and j*N+j-1 <= Q
            for h in (n//1000, n//100, n//4):
                for M in (1, 2, h//500, h//13, h//2):
                    g = min(N+1, h//(2*M))
                    assert 1 <= g <= b//4
                    for R in (0, h*(k-1)//2, h*(k-1)):
                        delta = M-1
                        surplus = j*h-R-(j*g-1)*delta
                        assert 4*k*surplus >= j*(h+R) > 0
                        T = ceildiv(8*(N+1)*(j*(h+R))**2, surplus**2)
                        assert T <= 128*(N+1)*k*k
                        for size in (N, b):
                            K = ceildiv(size, g)
                            assert (K-1)*g < size <= K*g
                            assert 2**((K-1).bit_length()) >= K
                        cases += 1
    return cases


if __name__ == "__main__":
    print("two-copy widths, strict boundaries", two())
    print("dimension and price cases", price())
