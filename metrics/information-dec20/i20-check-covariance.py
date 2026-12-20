"""Small exact tests of count smoothing and simultaneous likelihood charges."""
from fractions import Fraction as F
from math import comb, factorial, prod


def counts(n):
    for a in range(n+1):
        for b in range(n+1-a):
            yield a, b, n-a-b


def weight(x, p):
    if min(x) < 0:
        return 0
    a, b, c = x
    return comb(a+b+c, a)*comb(b+c, b)*prod(w**k for k, w in zip(x, p))


def shift(p, n, i, j):
    l1 = var = F(0)
    for x in counts(n+1):
        a, b = (weight(tuple(t-int(k == u) for k, t in enumerate(x)), p)
                for u in (i, j))
        q = weight(x, p)
        f = (x[i]/p[i]-x[j]/p[j])/(n+1)
        assert a-b == q*f
        l1 += abs(a-b)
        var += q*f*f
    assert l1*l1 <= var == (1/p[i]+1/p[j])/(n+1)
    return l1/2


def rare_type(k):
    # All four core (input,report) prototypes have multiplicity m/4.
    # Two equiprobable report letters per active row. One outside symbol
    # never occurs in the prior and has a deterministic report.
    m, r = k**4, k**3
    l = m//2+r
    n = 2*l+1
    types = comb(n+2, 2)
    words = n*comb(2*l, l)
    lists = factorial(m)//factorial(m//4)**4
    assert lists*factorial(n) == lists*factorial(l)**2*words
    # The reserve draws total successes from the target count law conditioned
    # to the interval it can realize. Use a fixed order within each row.
    masses = [comb(l, m//4+j) for j in range(r+1)]
    normal = sum(masses)
    good = F(normal, 2**l)**2
    assert good > 0
    # Conditional on the permutation the second ratio is greatest at the modes.
    d2 = 2*l
    max_ratio = F(max(masses), normal)**2 * 2**(2*l)
    assert max_ratio <= 2**d2
    # Y erases each input independently with probability 1/8.
    # Posterior prototype probability 1/2 on a reveal and 1/4 on erasure.
    cutoff = m//8+r
    a1 = F(types*words*2**(m+cutoff), lists)
    d1 = max(0, ((a1.numerator-1)//a1.denominator).bit_length())
    seed = m//2
    supplement = max(0, d2-seed)
    bits = d1+supplement
    assert max_ratio <= 2**(seed+supplement)
    passed = 0
    for e in range(m+1):
        ratio = F(types*words*2**(m+e), lists)
        if ratio <= 2**(bits-supplement):
            passed += comb(m, e)*7**(m-e)
        else:
            assert e > cutoff
    # Simultaneous overlap is at least the smaller of target count mass
    # and retained mass. Here erasures are independent of all reports.
    retained = F(passed, 8**m)
    assert 0 < retained <= 1
    return n, float(1-good), float(1-retained), bits


if __name__ == "__main__":
    for p in ((F(1, 3),)*3, (F(1, 2**18), F(1, 2), F(1, 2)-F(1, 2**18))):
        print("adjacent TV", [float(shift(p, n, 0, 2)) for n in (1, 7, 19, 43)])
    for k in (2, 4, 6):
        print("length, count TV, erasure rejection, bits", rare_type(k))
