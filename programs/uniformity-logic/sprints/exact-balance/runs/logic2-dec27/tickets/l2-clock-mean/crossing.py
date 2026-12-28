"""Small finite-population checks. Rows are supplied answers on toy populations."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb
from random import Random


def increasing(k):
    for middle in product((0, 1), repeat=(1 << k)-2):
        f = (0, *middle, 1)
        if all(f[i] <= f[i | (1 << j)] for i in range(1 << k) for j in range(k)):
            yield f


def response(f, x):
    k = len(f).bit_length()-1
    return sum(x**i.bit_count()*(1-x)**(k-i.bit_count())
               for i, ok in enumerate(f) if ok)


def distinct(f, hits, K):
    k = len(f).bit_length()-1
    return sum(F(comb(hits, i.bit_count()) * comb(K-hits, k-i.bit_count()),
                 comb(K, k) * comb(k, i.bit_count()))
               for i, ok in enumerate(f) if ok)


def groups():
    checked = 0
    for k in (1, 2, 3):
        for f in increasing(k):
            possible = 0
            for flags in range(1 << k):
                # On either of the two groups, all compatible masks appear
                # with unbounded multiplicity in the limit.
                possible += bool(f[flags] or f[((1 << k)-1) ^ flags])
            ov = F(possible, 1 << k)
            g = response(f, F(2, 3))
            if k < 3:
                assert ov >= g
            if k == 3 and sum(f) == 1:
                assert ov == F(1, 4) and g - ov == F(5, 108)
            # A repeated background event rounded down to a dyadic.
            for n in (4, 8, 32, 64):
                p = F((2 << n)//3, 1 << n)
                assert abs(response(f, p) - g) <= F(k, 1 << n)
            checked += 1
    return checked


def empirical():
    rng = Random(4763)
    cases = near = retained = 0
    for k in (1, 2, 3):
        for f in increasing(k):
            for K in (k, k+1, 7, 23, 101, 257):
                for n in range(K+1):
                    repl = response(f, F(n, K))
                    no_repl = distinct(f, n, K)
                    assert abs(repl-no_repl) <= F(k*(k-1), 2*K)
                    cases += 1
            K = 16
            for _ in range(2):
                data = [rng.randrange(256) for _ in range(K)]
                counts = [sum((x >> i) & 1 for x in data) for i in range(8)]
                lists = []
                for words in permutations(data, k):
                    lists.append([i for i in range(8) if
                                  f[sum(((x >> i) & 1) << j for j, x in enumerate(words))]])
                L = len(lists)
                for b in (0, 1, 2, 4, 7):
                    U = F(sum(len(s) > b for s in lists), L)
                    mass = [F(sum(i in s and len(s) <= b for s in lists), L)
                            for i in range(8)]
                    assert sum(mass) <= b
                    for i in range(8):
                        y = F(sum(i in s for s in lists), L)
                        assert y == distinct(f, counts[i], K)
                        assert y <= U+mass[i]
                    # Deterministic part of the argument on this empirical sample.
                    for t in (F(1, 2), F(2, 3), F(3, 4), F(1)):
                        gap = response(f, t) - U - F(k*(k-1), 2*K)
                        if gap > 0:
                            chosen = [i for i in range(8) if counts[i] >= K*t]
                            assert all(mass[i] >= gap for i in chosen)
                            assert len(chosen)*gap <= b
                            near += 1
                            retained += len(chosen)
    return cases, near, retained


def sign(r, i):
    return (-1)**((r & i).bit_count())


def signed():
    checks = 0
    N = 4
    for bits, data, b in product(range(1 << N), range(1 << N), range(N+1)):
        selected = [i for i in range(N) if (bits >> i) & 1]
        rows = []
        for s in range(N):
            score = 0
            for size in range(1, b+1):
                for rank, polarity in product(range(size), (-1, 1)):
                    qualified = [q for q in combinations(selected, size)
                                 if sign(s, q[rank]) == polarity
                                 and (data >> q[rank]) & 1]
                    positive = bool(qualified)
                    extension = any(i not in q for q in qualified for i in selected)
                    score += polarity*(positive-extension)
            rows.append(score)
        for i in range(N):
            got = sum(sign(s, i)*r for s, r in enumerate(rows))
            assert got == N*int(len(selected) <= b and i in selected and (data >> i) & 1)
            checks += 1
    return checks


def scores():
    # Inputs scaled by a common denominator. Perturb reports in both directions.
    checks = 0
    for g in range(1, 19):
        for T in range(g):
            s = g-T
            for W in range(19-T):
                for third in (1, 2):
                    if third == 2 and W+T < g:
                        continue
                    for a, b, c in product((-1, 0, 1), repeat=3):
                        e = F(1, 100)
                        w, d, t = W+a*e, F(third*W, 3)+b*e, T+c*e
                        Y, Z = max(0, d-w/2), max(0, w/2-d, g-w-t)
                        if third == 2:
                            assert Y >= F(s, 6)-2*e and Z <= 2*e
                        else:
                            assert Z >= F(s, 12)-2*e and Y <= 2*e
                        checks += 1
    return checks


def root_adjustment():
    cases = 0
    for n in range(1, 7):
        for truth, estimate, a in product(range(1 << n), range(1 << n), range(n+1)):
            bits = [(estimate >> i) & 1 for i in range(n)]
            old = bits[:]
            for i in range(n):
                if sum(bits) != a:
                    bits[i] = int(sum(bits) < a)
            assert sum(bits) == a
            def worst(v):
                return max(abs(sum(v[:j])-(truth % (1 << j)).bit_count())
                           for j in range(n+1))
            assert worst(bits) <= 2*worst(old)+abs(truth.bit_count()-a)
            cases += 1
    return cases


if __name__ == "__main__":
    print("monotone predicates", groups())
    print("sampling, positive gaps, covered columns", *empirical())
    print("signed positions", signed())
    print("noisy score margins", scores())
    print("root changes", root_adjustment())
