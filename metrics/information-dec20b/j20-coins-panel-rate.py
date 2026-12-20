"""Exact checks of the panel reduction with fixed rows and erased identities."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import comb, gcd, prod


def lift(row, t):
    # Store numerators with denominator sum(row)**t.
    hist = Counter()
    for word in product(range(4), repeat=t):
        hist[tuple(sorted(word))] += prod(row[i] for i in word)
    assert sum(hist.values()) == sum(row)**t
    return hist


def span(t, d):
    count = 0
    for row in ((0, 0, 2, 3), (0, 0, 1, 0), (1, 2, 3, 7)):
        den = sum(row)
        hist = lift(row, t)
        for degree in range(t*d+1):
            for monomial in combinations_with_replacement(range(4), degree):
                # Pad each packet to t positions, using the conditional
                # probability of the prefix given a uniformly ordered type.
                value = 1
                for start in range(0, degree, t):
                    prefix = monomial[start:start+t]
                    numerator = 0
                    for word in product(range(4), repeat=t):
                        if word[:len(prefix)] != prefix:
                            continue
                        key = tuple(sorted(word))
                        orbit = prod(comb(t-sum(key.count(k) for k in range(j)),
                                          key.count(j)) for j in range(4))
                        assert hist[key] % orbit == 0
                        numerator += hist[key] // orbit
                    assert numerator % den**(t-len(prefix)) == 0
                    value *= numerator // den**(t-len(prefix))
                assert value == prod(row[i] for i in monomial)
                count += 1
    return count


def matched(t, d):
    # Match through degree t*d, fail already at degree d+1 in tuple space.
    m = t*d+1
    signed = []
    for j in range(m+1):
        row = (17*m+j, 15*m-j, 16*m, 16*m)
        hist = lift(row, t)
        assert min(hist.values()) >= (14*m)**t
        signed.append(((-1)**j*comb(m, j), tuple(hist.values())))
    k = len(signed[0][1])
    count = 0
    for degree in range(d+1):
        for indices in combinations_with_replacement(range(k), degree):
            assert sum(w*prod(v[i] for i in indices) for w, v in signed) == 0
            count += 1
    assert sum(w*v[0]**(d+1) for w, v in signed) != 0
    return count


def rank(row, t):
    # Numerator of categorical covariance, exact fraction-free elimination.
    values = list(lift(row,t).values())
    den = sum(values)
    a = [[x*(den*(i == j)-y) for j, y in enumerate(values)]
         for i, x in enumerate(values)]
    assert all(sum(v) == 0 for v in a)
    r = 0
    for j in range(len(a)):
        if not a[j][j]:
            continue
        assert a[j][j] > 0
        for i in range(j+1, len(a)):
            a[i] = [a[j][j]*x-a[i][j]*y for x, y in zip(a[i], a[j])]
            scale = gcd(*a[i]) or 1
            a[i] = [x//scale for x in a[i]]
        r += 1
    return r


if __name__ == "__main__":
    cases = [(2,2), (2,3), (3,2), (3,3)]
    print("pullbacks", sum(span(*case) for case in cases))
    print("signed moment identities", sum(matched(*case) for case in cases))
    for depth in (2,3):
        ranks = [rank(tuple(int(i<s) for i in range(4)), depth) for s in range(1,5)]
        assert ranks == [comb(depth+s-1, depth)-1 for s in range(1,5)]
        print("depth", depth, "contrast ranks by support", ranks)
