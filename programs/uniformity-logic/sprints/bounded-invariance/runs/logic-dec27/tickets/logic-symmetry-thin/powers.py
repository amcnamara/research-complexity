"""Integer thresholds. Tests here use populations, not graphs."""
from math import comb, isqrt


def passes(n, b, a, d):
    assert 0 <= b <= n and 0 < a < d
    return min(b, n-b)**d >= n**a


def small_and_square():
    count = 0
    feasible = []
    for n in range(1, 1001):
        k = 1+isqrt(n-1)
        for b in range(n+1):
            assert passes(n, b, 1, 2) == (k <= b <= n-k)
            assert passes(n, b, 1, 2) == passes(n, n-b, 1, 2)
            count += 1
        if n < 12 and 2*k <= n:
            feasible.append(n)
    assert feasible == [4, 6, 7, 8, 9, 10, 11]
    # All excess sizes strictly below the next possible square.
    gaps = 0
    for r in range(2, 201):
        for n in range(r*r, (r+1)**2):
            for b in (0, r-1, r):
                assert passes(n, b, 1, 2) == (n == r*r and b == r)
                gaps += 1
    print("small comparisons", count, "square gap comparisons", gaps)


def profiles():
    checks = adverse = 0
    for d in range(2, 14):
        for a in range(1, d):
            for m in range(2, 10):
                for x in range(10):
                    size = sum(comb(d, k)*m**(d-k)*x**k for k in range(d+1))
                    votes = sum(comb(a, k)*m**(a-k)*x**k for k in range(a+1))
                    assert size == (m+x)**d and votes == (m+x)**a
                    caps = range(votes+1) if votes <= 32 else (0, 1, votes//2, votes-1, votes)
                    for e in (0, 1, 2, size, (m+x+1)**d-size):
                        for b in caps:
                            assert passes(size+e, b, a, d) == (e == 0 and b == votes)
                            checks += 1
            # Weaker test with only one faulty group, and stronger test
            # even when every group passes.
            for r in (2*d, 2*d+1, 1000):
                n = (r+1)**d
                assert not passes(n, r**a, a, d)
                assert passes(n, r**a, a, d+1)
                assert not passes(n, (r+1)**a, a+1, d+1)
                adverse += 1
    print("power comparisons", checks, "exponent perturbations", adverse)


if __name__ == "__main__":
    small_and_square()
    profiles()
