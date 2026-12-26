"""Exhaust finite pool, reveal and data-price comparisons on labelled sets."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def hit_count(n, k, b):
    # Choose i double hits, k-i single hits and the remaining isolated points.
    return sum(comb(k, i) * 2**(k-i) * comb(n-2*k, b-k-i)
               for i in range(k+1) if 0 <= b-k-i <= n-2*k)


def pools():
    tested = different = 0
    for n in range(2, 14):
        for k in range(1, n//2+1):
            for b in range(k, n+1):
                exact = hit_count(n, k, b)
                matches = sum(all(i in S or i+1 in S for i in range(0, 2*k, 2))
                              for S in combinations(range(n), b))
                assert exact == matches
                loose = min(comb(n, b), 2**k * comb(n-k, b-k))
                assert 0 < exact <= loose
                different += exact < loose
                tested += 1
    return tested, different


def survivors():
    tests = tight = 0
    for g in range(1, 6):
        for h in range(g):
            k = g-h
            # One designated mark per original omission. Try every price profile.
            for d in (2, 3, 4):
                for z in product(range(d+1), repeat=g):
                    total = sum(prod(d-z[i] for i in I)
                                for I in combinations(range(g), k))
                    assert total >= d**(k-1)*((h+1)*d-sum(z))
                    tight += total == d**(k-1)*((h+1)*d-sum(z))
                    tests += 1
            for clear in range(g+1):
                for loss in range(h+1):
                    live = comb(clear, k) if not loss else 0
                    assert live+g-clear+(h+1)*loss >= h+1
    return tests, tight


def choices():
    # Two hidden pairs and one exposed pair. A pool always includes one
    # endpoint of the exposed pair. Exhaust all independent choices of the rest.
    n, g, h = 7, 3, 1
    hidden = g-h
    m = n-2*h
    a = comb(g, h)
    checks = 0
    for size in range(hidden, m+1):
        options = list(combinations(range(m), size))
        hit = [all(i in S or i+1 in S for i in range(0, 2*hidden, 2))
               for S in options]
        outcomes = list(product(hit, repeat=a))
        p = Fraction(hit_count(m, hidden, size), comb(m, size))
        assert Fraction(sum(any(v) for v in outcomes), len(outcomes)) == 1-(1-p)**a
        checks += len(outcomes)
    return checks


if __name__ == "__main__":
    print("pool sizes and strict improvements", pools())
    print("price profiles and equalities", survivors())
    print("independent list choices", choices())
