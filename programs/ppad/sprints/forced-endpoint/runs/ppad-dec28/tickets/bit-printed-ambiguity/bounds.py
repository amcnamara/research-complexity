"""Integer arithmetic checks of the weighted estimate and the digit substitution."""
from itertools import product, combinations


def phi_power(k):
    # a*phi + b times phi equals (a+b)*phi + a.
    a, b = 0, 1
    for _ in range(k):
        a, b = a+b, a
    return a, b


def sign(k, numerator, denominator=1):
    # Sign of denominator*phi**k - numerator by an exact comparison with sqrt(5).
    a, b = phi_power(k)
    left = 2*numerator - (a+2*b)*denominator
    if left < 0:
        return 1
    d = 5*(a*denominator)**2 - left**2
    return (d > 0) - (d < 0)


def algebra():
    assert phi_power(16) == (987, 610) and sign(16, 2**11) > 0
    assert 3**5 < 2**8
    assert sign(2*7202, 1 << 10000) < 0 < sign(2*7203, 1 << 10000)
    print("Reciprocal weighted coefficient between 0.7202 and 0.7203")


def table(m=10, denom=6):
    # Each of the three pools has m words. Role weights are multiples of 1/denom.
    # Test all proportions, including unanimous bits, and all pair weights.
    pairs = list(combinations(range(3), 2))
    weights = [w for w in product(range(denom+1), repeat=3) if sum(w) == 2*denom]
    count = 0
    for a in product(range(m+1), repeat=3):
        choices = []
        for row in (a, tuple(m-x for x in a)):
            for i, j in pairs:
                u, v = row[i], row[j]
                # Sum of the two nonzero losses <= 1+3*log2(phi).
                if u*v and sign(3, m*m, 2*u*v) > 0:
                    choices.append((i, j, u, v))
        for w in weights:
            # Weighted total loss <= 2*log2(phi).
            assert any(sign(2*denom, m**(w[i]+w[j]), u**w[i]*v**w[j]) > 0
                       for i, j, u, v in choices)
            count += 1
    print("Weighted one-step cases", count)


def elementary():
    for n in range(5, 1001):
        L = n*n
        d = n-(L.bit_length()-1)
        assert L*(1 << (d-1)) < 1 << n <= L*(1 << d)
        assert d-((d-1)//2) == d//2+1
        assert 3*d-2-(d-1) == 2*d-1
        if n == 128:
            assert (4*d, 4*d-1, d//2+1, 2*d-1) == (456, 455, 58, 227)
    print("Integer substitutions through n=1000")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    algebra()
    table()
    elementary()
