"""Finite counts on supplied sets and arithmetic prices. No machine search."""
from collections import Counter
from itertools import combinations, product
from math import isqrt


def populations(r):
    # L has extra unused bits. Work with the quotient losing a constant factor.
    R, U, q = r + 1, 1 << r, 2
    L, M = 4 * R, 2 * q * q
    used = 2 * r + M - 1
    assert used <= L
    N = 1 << used
    words = [tuple(x ^ ((y >> j) & (U - 1)) for j in range(M))
             for y in range(1 << (r + M - 1)) for x in range(U)]
    assert len(words) == N and words[0] == (0,) * M
    for i, j in combinations(range(M), 2):
        counts = Counter((w[i], w[j]) for w in words)
        assert len(counts) == U * U and set(counts.values()) == {N // (U * U)}
    # All possible predicates on this small word population.
    # Repeated words in a sample retain all their index multiplicities.
    hist = Counter(tuple(sorted(w)) for w in words)
    for subset in range(1 << U):
        A = subset.bit_count()
        variance = far = success = 0
        for w, mult in hist.items():
            hits = sum((subset >> v) & 1 for v in w)
            D = hits * U - A * M
            variance += mult * D * D
            far += mult * (q * abs(D) >= M * U)
            success += mult * (hits >= M // q)
        assert variance == N * M * A * (U - A)
        assert 8 * far <= N
        if A == 0:
            assert 8 * success <= N
        if A == U:
            assert 8 * success >= 7 * N
    print("r", r, "effective seeds", N, "unused bits", L - used,
          "pairs", M * (M - 1) // 2, "predicates", 1 << U)


def larger_population():
    # Every predicate on the first two letters of a 16-letter word.
    # Count all prefixes of y by the previous letter and the cumulative hits.
    r, q = 16, 4
    M = 2 * q**2
    L = 4 * (r + 1)
    assert 2 * r + M - 1 <= L
    N = 1 << L
    for subset in range(16):
        A = subset.bit_count()  # fraction A/4
        hist = Counter()
        for mask in range(4):
            counts = Counter({(0, 0): 1, (1, 0): 1})
            for _ in range(M):
                updated = Counter()
                for (previous, hits), mult in counts.items():
                    for bit in (0, 1):
                        pair = mask ^ (previous + 2 * bit)
                        updated[bit, hits + ((subset >> pair) & 1)] += mult
                counts = updated
            for (_, hits), mult in counts.items():
                hist[hits] += mult << (L - 2 - (M + 1))
        assert sum(hist.values()) == N
        assert sum(n * (4 * z - M * A)**2 for z, n in hist.items()) == N * M * A * (4 - A)
        for i in range(1, q):
            passed = sum(n for z, n in hist.items() if q * z >= M * i)
            if A <= i - 1:
                assert 8 * passed <= N
            if A >= i + 1:
                assert 8 * passed >= 7 * N
    print("r", r, "seed bits", L, "thresholds", q - 1, "two-letter predicates", 16)


def grid():
    trials = inversions = 0
    for power in range(1, 8):
        q = 1 << power
        for r in range(9):
            U = 1 << r
            for A in range(U + 1):
                yes = {i for i in range(1, q) if q * A >= (i + 1) * U}
                free = [i for i in range(1, q) if abs(q * A - i * U) < U]
                assert len(free) <= 2
                for replies in product((0, 1), repeat=len(free)):
                    active = yes | {i for i, b in zip(free, replies) if b}
                    d = max(active, default=0)
                    inversions += len(active) < d
                    trials += 1
                    assert -U <= q * A - d * U <= 2 * U
    assert inversions > 0
    print("readouts", trials, "nonmonotone", inversions)


def ceiling(R, u, v):
    # Smallest integer j with 2^(v*j) >= R^u.
    j = ((R ** u - 1).bit_length() + v - 1) // v
    assert (1 << (v * j)) >= R ** u
    assert j == 0 or (1 << (v * (j - 1))) < R ** u
    return j


def deadline(R, u, v):
    a = ((R ** (u + v)).bit_length() - 1) // v
    assert (1 << (v * a)) <= R ** (u + v) < (1 << (v * (a + 1)))
    return a, 1 << a


def prices():
    # Illustrative exponents only. No assertion on finite compiler constants.
    for n in range(1, 65):
        for delta in (-1, 0, 1):
            R = (1 << (16 * n)) + delta
            L = 4 * R
            q = 4 << ceiling(R, 1, 16)
            assert 4 ** 16 * R <= q ** 16 < 8 ** 16 * R
            M = 2 * q * q
            assert 2 * (R - 1) + M - 1 <= L
            a, H = deadline(R, 1, 16)
            _, T = deadline(L + 1, 1, 4)
            assert M * (R + H) < T or n <= 6
            if delta == 0:
                assert q == 4 << n and a == 17 * n
            # Supplied first event times only. Equality must pass both clocks.
            for limit in (1, H, T):
                assert [t <= limit for t in (0, limit, limit + 1)] == [True, True, False]
    # One row, two states, many tapes, every triple (blank,blank,stay).
    # Unary state fields 0,1. Header has counts 2,tapes,3,1.
    for tapes in (1, 2, 63, 2048, 1 << 18):
        k = (tapes + 10) + 3 + 4 * tapes
        assert k == 5 * tapes + 13
        for n in (1, 6, 128):
            q = 4 << n
            a = 17 * n
            i = q - 1
            m = sum(2 * length + 1 for length in
                    (k, a.bit_length(), q.bit_length(), i.bit_length()))
            b = 1
            while b * (1 << b) < 2 * m + 1:
                b += 1
            assert 2 * m + 1 <= b * (1 << b) <= 4 * (2 * m + 1)
            assert b * b <= b * (1 << b)
    print("192 power boundaries, 15 payloads, maximum source tapes", tapes)


def squares():
    for c in (1, 7, 23):
        marks = {2 * c * j * j for j in range(1, 257)}
        for n in range(65537):
            a, rem = divmod(n, 2 * c)
            assert (n in marks) == (not rem and a > 0 and isqrt(a) ** 2 == a)
    print("three easy square scales through 65536")


if __name__ == "__main__":
    for r in (2, 3):
        populations(r)
    larger_population()
    grid()
    prices()
    squares()
