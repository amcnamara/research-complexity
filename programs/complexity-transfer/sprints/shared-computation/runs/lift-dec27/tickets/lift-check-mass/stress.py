"""Check the forced-coordinate loss and a nonproduct two-bit contraction exactly."""
from fractions import Fraction as Q
from itertools import product


def check(m):
    k = m // 2
    tables = [b for b in product(range(2), repeat=m) if sum(b) == k]
    p = Q(k, m)
    scale2 = (m - 1) / (p * (1 - p))
    tight = []
    for bit in (0, 1):
        pairs = [(i, b) for i in range(m) for b in tables if b[i] == bit]
        for size in range(1, m + 1):
            # By permutation symmetry only the number of forced addresses matters.
            hits = sum(i < size and all(v == bit for v in b[:size]) for i, b in pairs)
            loss = Q(m * hits, len(pairs))
            assert loss <= 1
            if loss == 1:
                tight.append((bit, size))
    assert tight == [(0, 1)] + ([(0, 2)] if m % 2 else []) + [(1, 1)]
    if m % 2:
        # Independent table cells with the same marginal fail this test.
        assert 2 * (1 - p) > 1

    # Check both hypotheses on the one-block kernel in extendGram.
    for i in range(m):
        assert sum(b[i] - p for b in tables) == 0
        for j in range(m):
            gram = sum((b[i] - p) * (b[j] - p) for b in tables)
            assert scale2 * gram == len(tables) * (m * (i == j) - 1)

    # Neither sign factor separates across its two free coordinates.
    # Accumulate one value of the factor per decoded word, then divide by
    # that word's preimage size to obtain the conditional averages.
    sums = [0] * 4
    counts = [0] * 4
    for i, j in product(range(m), repeat=2):
        u = -1 if i == j == 0 else 1
        for b, c in product(tables, repeat=2):
            v = -1 if b[0] == c[0] == 1 else 1
            word = 2 * b[i] + c[j]
            sums[word] += u * v
            counts[word] += 1
    f = [Q(s, n) for s, n in zip(sums, counts)]
    # Interpolate f(x,y) = a + d(x-p) + e(y-p) + h(x-p)(y-p).
    h = f[3] - f[2] - f[1] + f[0]
    d, e = f[2] - f[0] + p * h, f[1] - f[0] + p * h
    a = f[0] + p * (d + e) - p * p * h
    assert all([a, d, e, h])
    for x, y in product(range(2), repeat=2):
        assert f[2*x+y] == a + d*(x-p) + e*(y-p) + h*(x-p)*(y-p)

    # Compare even + odd * rho <= 1 without floating point.
    rho2 = (m - 1) * p * (1 - p)
    even, odd = abs(a) + abs(h) * rho2, abs(d) + abs(e)
    assert even <= 1 and odd**2 * rho2 <= (1 - even)**2
    print(f"m={m}  tight (bit, size)={tight}  free cost={even} + {odd} * rho")


if __name__ == "__main__":
    for alphabet in (2, 3, 6, 7):
        check(alphabet)
