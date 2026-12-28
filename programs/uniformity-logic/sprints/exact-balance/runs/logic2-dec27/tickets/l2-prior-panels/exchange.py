"""Finite controls for exposure.md. Fractions and integer counts only."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb


def masks(n, k):
    for s in combinations(range(n), k):
        yield sum(1 << j for j in s)


def monotone(t):
    for val in product((0, 1), repeat=1 << t):
        if all(val[s] <= val[s | 1 << i] for s in range(1 << t) for i in range(t)):
            yield val


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def check_slices():
    checks = 0
    for t in range(1, 5):
        funcs = list(monotone(t))
        for n in (8, 12, 16, 32):
            for w in range(n // 4, 3 * n // 4):
                p = F(w + 1, n + 1)
                a = n + 1 - t
                # Mix uniformly over size-(w+1) subsets on n+1 names.
                def summands(size, weight):
                    return [F(choose(size - t, weight - h.bit_count()),
                              comb(size, weight)) for h in range(1 << t)]
                law = summands(n + 1, w + 1)
                lo, hi = summands(n, w), summands(n, w + 1)
                assert sum(law) == sum(lo) == sum(hi) == 1
                assert sum((s.bit_count() - t*p)**2 * m for s, m in enumerate(law)
                           ) == t*p*(1-p)*a/n
                for f in funcs:
                    d = sum((v - u)*bit for u, v, bit in zip(lo, hi, f))
                    cov = sum((s.bit_count() - t*p) * m * f[s]
                              for s, m in enumerate(law))
                    assert cov == a*p*(1-p)*d
                    assert d >= 0 and n*n*d*d <= 4*t
                    checks += 1
    print("slice checks", checks)


def check_permutations():
    n, q = 8, 4
    a = n // (2*q)
    # A fixed monotone panel with repeated use of each name.
    def panel(x):
        return sum(1 << i for i in range(n)
                   if sum((x >> ((i+j) % n)) & 1 for j in (0, 1, 3)) >= 2)
    values = [panel(x) for x in range(1 << n)]
    def mu(k):
        return F(sum(values[x].bit_count() for x in masks(n, k)), n * comb(n, k))
    cases = jumps = 0
    for w in (3, 4, 5):
        total = count = 0
        for order in permutations(range(n)):
            common = sum(1 << i for i in order[:w-a])
            x = common | (1 << order[w-a])
            y = common | (1 << order[w])
            assert (x ^ y).bit_count() == 2*a
            d = (values[x] ^ values[y]).bit_count()
            assert d <= values[x | y].bit_count() - values[x & y].bit_count()
            total += d
            count += 1
        jump = mu(w+a) - mu(w-a)
        assert F(total, count*n) <= jump
        if w != 4:
            jumps += jump
        cases += count
    assert jumps == mu(6) - mu(2) <= 1
    print("exchange permutations", cases, "two jumps", jumps)


def check_aggregation():
    # The chain argument also applies to uneven and zero panel weights.
    n, q = 16, 8
    chain = [(1 << (n*i//q)) - 1 for i in range(q+1)]
    weights = (0, 1, 2, 3, 7)
    means = []
    for gate in range(1, 6):
        density = [F(sum(sum((x >> ((i+j) % n)) & 1 for j in range(5)) >= gate
                         for i in range(n)), n) for x in chain]
        diff = [v-u for u, v in zip(density, density[1:])]
        assert min(diff) >= 0 and sum(diff) == 1
        means.append(diff)
    mixed = [F(sum(v*x for v, x in zip(weights, ds)), sum(weights))
             for ds in zip(*means)]
    assert min(mixed) <= 1 / F(q)
    assert min(sum(mixed[i:i+2]) for i in range(0, q, 2)) <= 2 / F(q)
    print("chain", q, "weighted jumps", sum(mixed))


if __name__ == "__main__":
    check_slices()
    check_permutations()
    check_aggregation()
