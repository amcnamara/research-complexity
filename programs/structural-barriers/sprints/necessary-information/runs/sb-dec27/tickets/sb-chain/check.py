"""Exact replay of the cyclic protocol and its input symmetry. No dependencies."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product


def costs(h, b, p):
    t = b * h
    m = (t + 2) // 3
    k, stop = 1, h + 1
    while stop > k + 1:
        trial = (stop + k) // 2
        if trial**m <= 1 << p:
            k = trial
        else:
            stop = trial
    assert k**m <= 1 << p and (k == h or (k + 1)**m > 1 << p)
    width = (h + k - 1) // k
    return m, k, b * width


def exercise(h, b):
    """Use zero-based positions. The decoder receives only its own inputs and report."""
    t = b * h
    m = (t + 2) // 3
    last = (h**m - 1).bit_length()
    counts = []
    legal = 0
    for p in range(last + 1):
        _, k, q = costs(h, b, p)
        # Block r consists of r*h//k through (r+1)*h//k - 1.
        owner = [(k * (i + 1) - 1) // h for i in range(h)]

        def encode(x, shift):
            a = 0
            for d in range(m):
                a = k * a + owner[x[(shift + d) % t]]
            assert 0 <= a < 1 << p
            return a

        def report(a, u, table, shift):
            d = (u - shift) % t
            if d >= m:
                return 0
            r = (a // k ** (m - 1 - d)) % k
            lo, hi = r * h // k, (r + 1) * h // k
            ans = (table >> (b * lo)) & ((1 << (b * (hi - lo))) - 1)
            assert 0 <= ans < 1 << q
            return ans

        def read(w, u, i, j, shift, guess):
            if (u - shift) % t >= m:
                return guess
            offset = i - owner[i] * h // k
            assert 0 <= b * offset + j < q
            return (w >> (b * offset + j)) & 1

        for x in product(range(h), repeat=t):
            headers = [encode(x, s) for s in range(t)]
            for u, i in enumerate(x):
                for table in range(1 << t):
                    reports = [report(a, u, table, s) for s, a in enumerate(headers)]
                    for j in range(b):
                        truth = (table >> (b * i + j)) & 1
                        correct = sum(read(w, u, i, j, s, g) == truth
                                      for s, w in enumerate(reports) for g in range(2))
                        assert correct == t + m and 3 * correct >= 4 * t
                        legal += 1
        counts.append(q)
    print(f"h={h} b={b} p=0..{last} q={counts} success={Fraction(t+m,2*t)} cases={legal}")
    return counts


def symmetry(x, u, table, j, h, b):
    """Enumerate all public relabelings, testing the exact induced joint law."""
    t = len(x)
    hist = Counter()
    i = x[u]
    bit = (table >> (b * i + j)) & 1
    for perm in permutations(range(t)):
        for symbols in product(tuple(permutations(range(h))), repeat=t):
            word = [None] * t
            for v in range(t):
                word[perm[v]] = symbols[v][x[v]]
            i2 = symbols[u][i]
            assert word[perm[u]] == i2
            for bits in permutations(range(b)):
                moved = sum(((table >> (b * a + l)) & 1) << (b * symbols[u][a] + bits[l])
                            for a in range(h) for l in range(b))
                pos = b * i2 + bits[j]
                for mask in range(1 << t):
                    v2 = moved ^ mask
                    assert ((v2 >> pos) & 1) ^ ((mask >> pos) & 1) == bit
                    hist[tuple(word), perm[u], v2, bits[j]] += 1
    assert len(hist) == h**t * t * (1 << t) * b
    assert len(set(hist.values())) == 1
    print(f"uniform support={len(hist)} multiplicity={min(hist.values())}")


if __name__ == "__main__":
    exercise(2, 1)
    assert exercise(3, 1) == [3, 2, 1]
    exercise(4, 1)
    exercise(2, 2)
    symmetry((0, 0, 0, 0), 3, 0, 0, 2, 2)
    symmetry((1, 0, 0, 1), 0, 0b1010, 1, 2, 2)
    # Divisible family before saturation and at it. These checks are arithmetic only.
    for a in range(1, 13):
        h, b = 2**a, 3
        for k in range(a + 1):
            assert costs(h, b, k * h)[2] == b * 2 ** (a - k)
    print("90 aligned budgets passed")
