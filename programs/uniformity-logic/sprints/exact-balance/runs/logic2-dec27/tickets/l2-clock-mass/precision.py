"""Exact integer checks for the graph denominator and the additive precision threshold."""

from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb, factorial, isqrt, prod


def pairings(m):
    assert m >= 0 and m % 2 == 0
    return prod(range(1, m, 2))


def bounds(n):
    """Rational bounds on the whole population. No history or digit counts."""
    assert n >= 2 and n % 2 == 0
    main = Fraction(pairings(3*n), 6**n)
    x = Fraction(2, isqrt(n))
    return main / (2*pairings(12)), main*(1 + 3*x + 6*x**2 + 6*x**3)**n


def budget(c, w):
    """Least b with 2^b n! L_w > 2 U_n for the stated elementary bounds."""
    n = 2*c*w*w
    u = bounds(n)[1]
    bits = 2*w + 3 + (w+1)*((w+1)//5)
    minimum = factorial(n) << bits
    b = (2*u.numerator // (u.denominator*minimum)).bit_length()
    assert minimum << b > 2*u
    assert b == 0 or minimum << (b-1) <= 2*u
    return b


@cache
def graphs(a, b, c):
    """Exact count with a,b,c labelled vertices of residual capacities 1,2,3."""
    if a+b+c == 0:
        return 1
    caps = [a, b, c]
    cap = 3 if c else 2 if b else 1
    caps[cap-1] -= 1
    total = 0
    for x, y, z in product(*(range(min(q, cap)+1) for q in caps)):
        if x+y+z <= cap:
            ways = prod(comb(q, take) for q, take in zip(caps, (x, y, z)))
            total += ways*graphs(caps[0]-x+y, caps[1]-y+z, caps[2]-z)
    return total


def exhaustive(n):
    edges = tuple(combinations(range(n), 2))
    count = 0
    for flags in product((0, 1), repeat=len(edges)):
        degree = [0]*n
        for (i, j), present in zip(edges, flags):
            degree[i] += present
            degree[j] += present
        count += max(degree, default=0) <= 3
    return count


def graph_checks():
    for n in range(7):
        assert graphs(0, 0, n) == exhaustive(n)
    for n in range(2, 61, 2):
        g = graphs(0, 0, n)
        lo, hi = bounds(n)
        assert lo <= g <= hi
        # Independently sum the unrestricted stub bounds over degree multiplicities.
        total = 0
        for a in range(n+1):
            for b in range(n-a+1):
                for c in range(n-a-b+1):
                    s = a+2*b+3*c
                    if s % 2 == 0:
                        mult = comb(n, a)*comb(n-a, b)*comb(n-a-b, c)
                        total += mult * pairings(s) * 6**(n-b-c) * 3**b
        assert g <= Fraction(total, 6**n) <= hi
    print("graphs at n=0..6", [graphs(0, 0, i) for i in range(7)])
    print("bounds through n=60 even verified")


def scalar_checks():
    checks = 0
    for g in range(1, 65):
        for m in range(1, g+1):
            b = (2*g//m).bit_length()
            for bits in (b-1, b, b+1):
                k = 1 << bits
                allowed = {a for a in range(k+1) if abs(a*g - k*m) <= g}
                assert allowed
                # For mass zero the allowed numerators are exactly zero and one.
                assert (1 in allowed) == (bits < b)
                assert (min(allowed) >= 2) == (bits >= b)
                checks += 1
    print("dyadic intervals checked", checks)


if __name__ == "__main__":
    graph_checks()
    scalar_checks()
    # Small illustrative scales only. No full product alphabet is materialized.
    for c in (99, 187):
        print("scale", c, "bits at w=1..4", [budget(c, w) for w in range(1, 5)])
