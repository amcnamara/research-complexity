"""Check the signed Newton extension on and off the interval."""
from math import comb
from rectangle import binary_degree, mobius


def choose(z, i):
    return comb(z, i) if z >= 0 else (-1)**i * comb(i-z-1, i)


def check_cube(n, negative, c):
    # The first 'negative' slots count negatively. Vary the signed
    # indicators independently, even when they violate a face promise.
    weights = [(v >> negative).bit_count() - (v % (1 << negative)).bit_count()
               for v in range(1 << n)]
    z = [c+value for value in weights]
    tables = [[choose(t, i) for t in z] for i in range(10)]
    for i, row in enumerate(tables):
        assert all(v.bit_count() <= i or a == 0
                   for v, a in enumerate(mobius(n, row)))
    counts = [0, 0]
    for m in range(1, 10):
        for X in range(m):
            j = binary_degree(X, m-1-X)
            coefficients = [0] + [(-1)**(i-X-1)*comb(i-1, X) if i > X else 0
                                   for i in range(1, m+1)]
            assert all(a % 2 == 0 for a in coefficients[j+1:])
            for v, t in enumerate(z):
                val = sum(a*tables[i][v] for i, a in enumerate(coefficients))
                binary = sum((coefficients[i] % 2)*(tables[i][v] % 2)
                             for i in range(j+1)) % 2
                assert val % 2 == binary
                inside = 0 <= t <= m
                counts[inside] += 1
                if inside:
                    assert val == binary == int(t > X)
    return counts


def profile_test(limit):
    # Include unused signs: k positives can be strictly below cap n.
    tested = 0
    for n in range(1, limit+1):
        for k in range(1, n+1):
            for rp in range(k+1):
                for rn in range(k):
                    D = rp-rn
                    lp, ln = k-rp, k-1-rn
                    for a in range(rp+1):
                        for b in range(rn+1):
                            for e in range(lp+1):
                                for f in range(ln+1):
                                    X, Y = n-1-a-f, n-1-b-e
                                    assert -X <= D <= Y+1
                                    if X < 0 or Y < 0:
                                        assert (D > 0) == (X < 0)
                                    tested += 1
    return tested


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    outside = inside = 0
    for n in range(8):
        for negatives in range(n+1):
            for shift in (-3, 0, 1, 4, 8, 11):
                a, b = check_cube(n, negatives, shift)
                outside += a
                inside += b
    print(inside, "on-interval values,", outside, "outside comparisons")
    print(profile_test(12), "count and witness profiles")
