"""Exact certificates for i20-timing-universal. No numerical logarithms."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import product


def entropy_compare(i, threshold, smaller):
    # 2000(E(i/1000)-1) = log2(num/den).
    num = i**i * 1000**1000
    den = (1000+i)**(1000+i)
    exp = 2000*(threshold-1)
    floor = exp.numerator // exp.denominator
    power = floor if smaller else -((-exp.numerator)//exp.denominator)
    den <<= max(0, power)
    num <<= max(0, -power)
    assert num < den if smaller else num > den


def gain(x):
    gap = F(3, 50)/x if x <= F(1, 5) else 5*(F(13, 50)-x)
    return F(5, 7)*(1-x)/(1+x)*gap**2


def price():
    assert sum(F(7, 10)**k/factorial(k) for k in range(5)) > 2
    for i in range(60, 260):
        entropy_compare(i, F(597, 1000)+gain(F(i+1, 1000)), True)
    entropy_compare(260, F(597, 1000), True)
    entropy_compare(130, F(709, 1000), False)
    entropy_compare(265, F(531, 1000), False)
    assert F(12, 1024) < F(12, 1000)
    eps = F(1, 10**8)
    assert eps < F(1, 2**26) and F(28, 2**26) < F(1, 10000)
    assert F(597, 1000) + F(12, 1000) < F(61, 100)
    assert 2*632/ F(1000) - 1 + eps < F(265, 1000)
    a = F(1, 1000)
    d = 2*(2*632 - a*1000*(1-eps) - (1-a)*1200*(1-1024*eps))/1000
    assert d < F(13, 100)
    assert F(501, 1000)*F(7089, 10000)+F(499, 1000)*F(5309, 10000) > F(619, 1000)
    return d


def crossing():
    checks = 0
    for p in [F(501, 1000), F(1, 4), F(1, 2), F(9, 10), F(1)]:
        for n in range(1, 21):
            for k in range(n):
                total = sum(comb(m, k)*p**k*(1-p)**(m-k) for m in range(k, n))
                crossed = sum(comb(n, j)*p**j*(1-p)**(n-j) for j in range(k+1, n+1))
                assert p * total == crossed <= 1
                checks += 1
    return checks


def leakage():
    # Verify exact erasure domination of type observation on all
    # words up to length five, including conditional independence.
    a, g = F(1, 1000), F(1, 2)
    p = 1-g+a
    count = 0
    for n in range(1, 6):
        for s in product(range(2), repeat=n):
            for typ in product(range(2), repeat=n):
                direct = F(1)
                coupled = F(1)
                for bit, short in zip(s, typ):
                    theta = a if bit else g
                    direct *= theta if short else 1-theta
                    short_mass = p*(a/p)+(1-p)*(1-bit)
                    coupled *= short_mass if short else 1-short_mass
                assert direct == coupled
                count += 1
    return count


if __name__ == "__main__":
    print("200 grid cells and three endpoint checks. Correlated false rate at most", price())
    print("Crossing identities:", crossing())
    print("Coupled type probabilities:", leakage())
