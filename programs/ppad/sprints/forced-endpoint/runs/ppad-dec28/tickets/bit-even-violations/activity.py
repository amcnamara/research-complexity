"""Exact transition-band and window-scale checks. Run with python3 -B."""
from fractions import Fraction as F
from math import comb


def moments(n, delta):
    # Direct signed moment expansion of a product of j one-bit signs.
    monomial = [F(1)]
    for j in range(2*n):
        monomial.append(monomial[-1]*(n+delta-j)/(2*n-j))
    values = [sum(comb(j, k)*(-2)**k*monomial[k] for k in range(j+1))
              for j in range(2*n+1)]
    assert values[:2] == [1, -delta/n]
    for j in range(1, 2*n):
        assert (2*n-j)*values[j+1] == -2*delta*values[j]-j*values[j-1]
    return values


def layer(n, delta, degree):
    l = n//2
    assert l-2*degree >= 2*n//5
    raw = moments(n, delta)
    assert all(abs(v)*(1 << (j//2)) <= 1 for j, v in enumerate(raw[:l+1]))
    mod = [v if j <= l else 0 for j, v in enumerate(raw)]
    count = [0, 0, 0]
    # All possible support intersections of an arbitrary sign and a Walsh
    # term from the incident factors, including exact boundary cancellation.
    for a in range(2*n+1):
        for j in range(degree+1):
            for both in range(max(0, a+j-2*n), min(a, j)+1):
                size = a+j-2*both
                if a <= l-degree:
                    assert mod[size] == raw[size]
                    count[0] += 1
                elif a > l+degree:
                    assert not mod[size]
                    count[2] += 1
                else:
                    assert abs(mod[size])*(1 << ((l-2*degree)//2)) <= 1
                    count[1] += 1
    return count


def scales(t, shift):
    N = 1 << (24 + (t-1).bit_length())
    n = 4096*N << shift
    h = N.bit_length()-1 + 14
    m = (8*n-1).bit_length()
    width = 1 << h
    assert width == 2048*8*N
    windows = m//h * (1 << (m-h))
    D = N//(64*4097)
    q = D//8
    g = 2*(D+q)
    assert q-t >= N//(1 << 22)
    assert (N//2-2*g)//2 >= (N+4)//5
    assert 160*D + 90*D < N//5
    assert 2*h*windows*width >= m*(1 << m)
    assert 512*8*N <= 2*(n-N) <= (1 << m)-width
    return windows


if __name__ == "__main__":
    counts = [0, 0, 0]
    for n, degree in ((40, 1), (64, 3), (128, 6)):
        for i in (1, 2, 7):
            counts = [a+b for a, b in zip(counts, layer(n, F(1, 1 << i), degree))]
    print("low, transition, high support triples", *counts)
    windows = [scales(t, shift) for t in range(1, 1025) for shift in (0, 1, 37, 100)]
    print("scale checks, minimum window count", len(windows), min(windows))
