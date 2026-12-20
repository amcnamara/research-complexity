"""Check a missed edge with fully dependent posterior errors by orbit size."""
from fractions import Fraction as F
from math import comb


def adversary(q, n):
    # The code can select these two inputs by a stochastic acceptance rule.
    # Guess all zeros. Tune prior odds for a posterior tie exactly at n/32.
    m = n//32
    a, b = q.numerator, q.denominator
    z, o = a**(n-2*m), (b-a)**(n-2*m)
    total, witness, valid = 0, 0, []
    # common denominator for joint prior and noisy word
    denom = (z+o)*b**n
    for d in range(n+1):
        p0 = z*a**d*(b-a)**(n-d)
        p1 = o*a**(n-d)*(b-a)**d
        mult = comb(n, d)
        total += mult*(p0+p1)
        # R = n-d if X is all ones, 0 if X is all zeros.
        term = (p0+(p1 << (n-d)))*(b-2*a)**d*b**(n-d)
        witness += mult*term
        if d == m:
            assert p0 == p1
        if d <= m and 2*b*min(p0, p1) >= a*(p0+p1):
            valid.append(d)
            assert term > (p0+p1)*b**n
            assert 4*b*(n-d)*p1 >= a*(n+4*d*4)*(p0+p1)
    assert valid == [m]
    assert total == denom and witness <= denom*b**n
    # Independent calculation given X, then averaged over the two inputs.
    assert witness == z*(b*b-2*a*a)**n + o*(2*a*b+(b-a)*(b-2*a))**n


for q in [F(1, 8), F(1, 32), F(1, 2**2048)]:
    for n in [32, 64, 96]:
        adversary(q, n)
print("9 exact posterior ties with correlated errors, including the fixed crossover")
