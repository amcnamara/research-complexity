"""Finite checks of the two-donor count and address wiring in the alignment note."""
from collections import Counter
from itertools import permutations
from math import isqrt


def route(m, i, sign):
    k = isqrt(m // 5)
    if i >= 5 * k * k:
        return i
    pos, j = divmod(i, 5)
    a, z = divmod(pos, k)
    if j in (1, 2):
        a = (a + sign * (2 * z + j - 1)) % k
    if j in (3, 4):
        z = (z + sign * (2 * a + j - 3)) % k
    return 5 * (a * k + z) + j


def permute(m, u, perm):
    return sum(((u >> i) & 1) << perm[i] for i in range(m))


def mixtures():
    cases = classes = 0
    for m in range(1, 5):
        seeds = range(1 << m)
        for perm in permutations(range(m)):
            words = [x | (permute(m, x, perm) << m) for x in seeds]
            for mask in range(1 << (2 * m)):
                t = sum(((mask >> i) ^ (mask >> (m + perm[i]))) & 1
                        for i in range(m))
                mixed = {(a, b): (words[a] & mask) | (words[b] & ~mask)
                         for a in seeds for b in seeds}
                counts = Counter(mixed.values())
                assert set(counts.values()) == {1 << (m - t)}
                assert len(counts) == 1 << (m + t)
                cases += 1
                # A fibre may have correlated bits. Allow every honest word
                # and all mixtures, even if some mixtures break equality.
                if m <= 3:
                    for subset in range(1, 1 << len(seeds)):
                        allowed = [a for a in seeds if subset >> a & 1]
                        catalogue = set(words)
                        catalogue.update(mixed[a, b] for a in allowed for b in allowed)
                        assert len(allowed)**2 <= len(catalogue) << (m - t)
                        classes += 1
    return cases, classes


def packing():
    for e in (128, 256, 512, 1024, 2048):
        for S in (1 << e, (1 << (e + 1)) - 1):
            L = S.bit_length() - 1
            H = (L - 1).bit_length()
            u, w = L - 6 * H, 1 << (3 * H)
            D = (S * (L - 10 * H) // w) * w
            m = 1 << (D.bit_length() - 1)
            b = D - m
            assert 0 <= b < m and m % w == b % w == 0
            assert b + 2 * m <= 2 * S * L
            assert S * u - D >= 4 * S * H
            assert S * (L + 1) - D <= 12 * S * H


if __name__ == "__main__":
    for m in range(1, 513):
        assert all(route(m, route(m, i, 1), -1) == i for i in range(m))
    packing()
    checks, fibres = mixtures()
    print(f"512 lengths, 10 packing cases, {checks} cuts, {fibres} nonempty classes")
