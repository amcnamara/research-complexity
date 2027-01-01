"""Exact two-round subset extraction in rounds.md. Run from the repository root."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random


def subsets(q):
    return [frozenset(i for i in range(q) if (z >> i) & 1) for z in range(1 << q)]


def g(j):
    return (j - 1) * (j - 2) // 2


def layer(q):
    pin = 4 * q
    tight = {frozenset([pin])}
    tight.update(frozenset([pin, i]) for i in range(pin))
    for i, a, b in product(range(q), (0, 1), (2, 3)):
        opposite = frozenset([4 * i + a, 4 * i + b])
        tight.update(opposite | {k} for k in range(pin + 1))

    def word(B):
        return frozenset([pin] + [4 * i + j + 2 * (i not in B)
                                  for i in range(q) for j in (0, 1)])

    return sorted(tight, key=lambda s: sorted(s)), word, lambda A: frozenset(4 * i for i in A)


def signed_test():
    # Test all balanced assignments on 12 labels up to block order and
    # simultaneous sign reversal of each block. Test proper and full support.
    def families(L):
        if not L:
            yield []
            return
        i = min(L)
        for j in L - {i}:
            for k, l in combinations(sorted(L - {i, j}), 2):
                for tail in families(L - {i, j, k, l}):
                    yield [(i, j, k, l)] + tail

    tests = [([1, 1, -1, -1] * t + [0] * (12 - 4 * t)) for t in (1, 2, 3)]
    counts = [0] * 3
    total = 0
    for blocks in families(set(range(12))):
        total += 1
        for t, row in enumerate(tests):
            counts[t] += all(row[i] == row[j] == -row[k] == -row[l]
                             for i, j, k, l in blocks)
    assert total == 12 * 11 * 10 * 9 * 8 * 7 * 6 * 5 * 4 * 3 * 2 // (8**3 * 6)
    assert all(27 * c <= total for c in counts) and all(c > 0 for c in counts)
    print("Balanced assignments and survivors", total, counts)


def check():
    first, word1, move1 = layer(13)
    second, word2, move2 = layer(3)
    atoms = set(first) | {move1(T) for T in second} | {move1(move2(A)) for A in subsets(3)}
    # A single linear reading on the actual r=53 slice. One coefficient for
    # each active pair, each active/filler star (one common filler), and a
    # filler pair. Multiply by r(r-1) so all entries are integral.
    r = 53
    den = r * (r - 1)
    rng = Random(917)

    def generate():
        edges = {(i, j): rng.randint(-40, 40) for i, j in combinations(range(r), 2)}
        star = [rng.randint(-40, 40) for _ in range(r)]
        last = rng.randint(-40, 40)
        def read(J):
            p = r - len(J)
            return (sum(edges[e] for e in combinations(sorted(J), 2)) * den
                    + sum(star[i] for i in J) * p * (r - 1) + last * p * (p - 1))
        return {J: read(J) for J in atoms}

    # Simultaneously preserve both sets of signs at the two-round endpoints.
    # Second-list forms are centered so that they vanish at the first base.
    # Their signs really depend on the second mixture.
    pairs = []
    for j in range(10):
        readings = generate()
        base = F(sum(readings[T] for T in first), len(first))
        if j >= 5:
            readings = {J: u - base for J, u in readings.items()}
            base = F(0)
        later = F(sum(readings[move1(T)] for T in second), len(second))
        target = base if j < 5 else later
        assert target != 0
        eps = F(1, 10**9)
        for A in subsets(3):
            final = readings[move1(move2(A))]
            u = (1 - eps) * base + eps * ((1 - eps) * later + eps * final)
            assert u * target > 0
        pairs.append(int(target > 0))
    for B in subsets(3):
        W = word1(word2(B))
        assert all(g(len(T & W)) == 0 for T in first)
        assert all(g(len(move1(T) & W)) == 0 for T in second)
        for A in subsets(3):
            assert g(len(move1(move2(A)) & W)) == g(len(A & B))
    # Counts for the filler moments by averaging over all completions of
    # the given size (binomial multiplicity instead of explicit masks).
    for p in range(r + 1):
        assert F(comb(r - 1, p - 1) if p else 0, comb(r, p)) == F(p, r)
        assert F(comb(r - 2, p - 2) if p >= 2 else 0, comb(r, p)) == F(p * (p - 1), den)
    print("Tight masks, sign profile, table entries", len(first), len(second), pairs, 8**2)


if __name__ == "__main__":
    signed_test()
    check()
