"""Exact adverse examples on the published tagged hull. No LP software."""
from itertools import combinations, permutations
from fractions import Fraction as F
from math import factorial, isqrt


def features(n):
    primes = []
    i = 2
    while len(primes) < n * n + 1:
        if all(i % p for p in primes if p <= isqrt(i)):
            primes.append(i)
        i += 1
    start = n * (n + 1) // 2
    rows = []
    for x in range(2**n):
        bits = [(x >> j) & 1 for j in range(n)]
        pairs = [a * b for a, b in combinations(bits, 2)]
        tags = [b * (x % p == a) for p in primes for a in range(p)
                for b in [1, *bits]]
        rows.append(bits + pairs + tags)
    return start, rows


def masks(n):
    start, table = features(n)
    words = range(len(table))
    k = 1 << (n.bit_length() - 1)
    losses = {}
    for s in combinations(words, k):
        unused = [i for i in range(start, len(table[0])) if not any(table[x][i] for x in s)]
        loss = tuple(sum(row[i] for i in unused) for row in table)
        assert tuple(x for x in words if not loss[x]) == s
        losses[s] = loss
    return losses


def check(n):
    gaps = masks(n)
    k = len(next(iter(gaps)))
    count = old_zeros = off = 0
    # Q = 0, R = U. Ordinary padding Q' = mU, R' = (1+m)U.
    # Further padding by m times the image of the k-subset hypersimplex.
    # Its winning output is exactly the sum of the list. Check *all*
    # ordinary maximizing vertices, not just the best one for a cross.
    m = 10**30
    for s in gaps:
        for t, g in gaps.items():
            h = sum(g[x] for x in s)
            for y in s:
                for x in s:
                    old = m * g[y]
                    shift = old + m * h
                    pos = shift + g[x]
                    assert shift >= m * max(g[z] for z in s)
                    assert m * pos <= (m + 1) * shift
                    assert (shift == 0) == (s == t)
                    count += 1
                    if s != t:
                        old_zeros += (old + g[x] == 0)
                        off += 1
                        assert shift > 0
    # In the full sum, a translation *off* its source list is a different
    # test. A negative winner at t can have loss zero with a positive miss.
    t, g = next(iter(gaps.items()))
    x = next(z for z in range(2**n) if z not in t)
    assert g[x] >= 1 and sum(g[z] for z in t) == 0
    assert old_zeros > 0
    print(f"n={n} k={k} lists={len(gaps)} columns-times-rows={count} "
          f"off-list-visits={off} ordinary-off-list-zeros={old_zeros}")
    return gaps


def orders(gaps):
    # All flags on four words. A nonempty subset S is exposed as the
    # first tie by the score 0 on S and -1 elsewhere (simplex display).
    # Ordered flags give every possible auxiliary maximizing vertex.
    words = range(4)
    cnt = bad = 0
    for pi in permutations(words):
        for size in range(2, 5):
            s = set(pi[:size])
            # Mix the canonical rows and their larger-tie limits using
            # the entire ladder of subset indicators along each flag.
            for sigma in permutations(words):
                for top in range(2, 5):
                    t = set(sigma[:top])
                    for den in (1, 10**30):
                        g = [F(0)] * 4
                        for j in range(top, 4):
                            for i in sigma[j:]:
                                g[i] += F(1, den**(4-j))
                        assert set(x for x in words if g[x] == 0) == t
                        # Permutahedron weights 4,3,2,1. Its loss is
                        # attained order score minus this column score.
                        d = sum((4-i)*(g[pi[i]] - g[sigma[i]]) for i in words)
                        assert d >= 0
                        if not t < s:
                            assert d >= max(g[x] for x in s)
                        elif d == 0:
                            assert max(g[x] for x in s) > 0
                            bad += 1
                        cnt += 1
    assert cnt == factorial(4)**2 * 18 and bad > 0
    # A specified pair of overlapping canonical lists with one shared word.
    assert gaps[0, 1][0] == 0 and gaps[0, 1][2] > 0
    print(f"ordered-tests={cnt} reverse-strict-inclusions-with-zero-shift={bad}")


if __name__ == "__main__":
    orders(check(2))
    check(3)
    check(4)
