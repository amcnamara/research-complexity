"""Integer double counts for the bounded row-incidence proof."""
from itertools import combinations
from math import comb, isqrt
from collections import Counter

bits = int.bit_count


def layer(n, r):
    return [sum(1 << i for i in F) for F in combinations(range(n), r)]


def local(n, r, families):
    # Inside vertices are 0,...,n-1. Extra edges with two outside vertices
    # check that neither density nor the forced rule needs a disjoint box.
    C = (1 << n)-1
    edges = layer(n, r)
    small = layer(n, 2*r-1)
    large = layer(n, 2*r)
    inside = {T: sum(1 << i for i, F in enumerate(edges) if not F & ~T)
              for T in small+large}
    containing = [sum(1 << j for j, F in enumerate(edges) if F & (1 << i))
                  for i in range(n)]
    outside = [((1 << n) | (1 << (n+1))) | E for E in layer(n, r-2)]
    assert all(bits(E & ~C) == 2 for E in outside)
    checked = Counter()
    for family in families:
        density_count = bits(family)
        b = 0
        while (density_count << b) < len(edges):
            b += 1
        top = misses = budget = low = gaps = 0
        for T in large:
            local_edges = family & inside[T]
            t = sum(1 for i in range(n) if T & (1 << i) and not containing[i] & local_edges)
            wt = bits(local_edges)
            assert wt << t <= comb(2*r, r)
            assert (t+1)*(1 << b) <= b*(1 << b) + (1 << t)
            top += wt
            misses += t*wt
            budget += wt << t
        assert top == density_count * comb(n-r, r)
        assert budget <= len(large)*comb(2*r, r) <= (top << b)
        assert misses <= b*top
        found = 0
        for S in small:
            unforced = sum(1 << i for i in range(n) if not S & (1 << i)
                           and not (family & containing[i] & inside[S | (1 << i)]))
            wt = bits(family & inside[S])
            low += wt
            gaps += wt * bits(unforced)
            if r*bits(unforced) <= (n-2*r+1)*b:
                found += wt
                R = S | unforced
                assert bits(R) <= 2*r-1+(n-2*r+1)*b//r
                if found == wt and wt:
                    closed = R
                    for j, F in enumerate(edges):
                        if family & (1 << j) and bits(F & ~R) <= 1:
                            closed |= F
                    for F in outside:
                        if bits(F & ~R) <= 1:
                            closed |= F
                    assert closed == C
        assert r*top == (n-2*r+1)*low and misses == gaps and found > 0
        checked[b] += 1
    print(n, r, "families per b", dict(sorted(checked.items())), "total", sum(checked.values()))


def large_bound(k):
    h, n = k**2, k//2
    b = (h-1).bit_length()
    r = isqrt(n*b//2)
    d = 2*r-1+b*(n-2*r+1)//r
    numerator = comb(k, n)
    term = denominator = 1
    for j in range(1, d+1):
        term = term*(k+1-j)//j
        denominator += term
    assert term == comb(k, d)
    ratio = (numerator + denominator-1)//denominator
    exponent = ratio.bit_length()-1
    assert (denominator << exponent) <= numerator
    assert (3**k) < (1 << (k+exponent))
    print("k,h,b,r,d,lower exponent for total", k, h, b, r, d, exponent)


if __name__ == "__main__":
    local(6, 2, range(1, 1 << comb(6, 2)))
    E = layer(10, 3)
    local(10, 3, [sum(1 << j for j, F in enumerate(E) if pred(F)) for pred in (
        lambda F: True,
        lambda F: F & 1,
        lambda F: F & 3 == 3,
        lambda F: bits(F & 31) in (0, 3),
        lambda F: F % 7 == 0,
        lambda F: F == 7,
    )])
    large_bound(65536)
