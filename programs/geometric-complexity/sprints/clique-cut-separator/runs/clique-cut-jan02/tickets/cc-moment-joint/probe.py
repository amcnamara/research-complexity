"""Finite controls for probe.md. No search over input layouts is needed."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def draws(bit):
    for a in range(8):
        for b in range(8):
            if (a ^ b).bit_count() % 2 == bit:
                yield a, b


def law(x, y):
    rows = []
    for (a, b), (c, d) in product(draws(x), draws(y)):
        z = [a, b, c, d]
        for i, j in product(range(3), repeat=2):
            z.append(sum(((v >> t) & 1) << k
                         for k, (v, t) in enumerate(((a, i), (b, i), (c, j), (d, j)))))
        rows.append(tuple(z))
    return rows


def predict(row):
    return sum(((v ^ (v >> 1)) & 1) * (((v >> 2) ^ (v >> 3)) & 1)
               for v in row[4:]) % 2


def edge():
    sizes = [8]*4 + [16]*9
    labels = [(u, v) for u, size in enumerate(sizes) for v in range(size)]
    columns = {p: law(*p) for p in product(range(2), repeat=2)}
    pairs = {}
    for bits, rows in columns.items():
        freq = Counter(tuple(t) for row in rows for t in combinations(enumerate(row), 2))
        pairs[bits] = freq
        x, y = bits
        for row in rows:
            assert predict(row) == x*y
            # The four vector choices force every extra coordinate uniquely.
            for g in range(4, 13):
                allowed = [v for v in range(16)
                           if all(freq[(u, row[u]), (g, v)] for u in range(4))]
                assert allowed == [row[g]]
        local_tests = 13 + comb(13, 2) + len(labels)*12
        for (i, a), (j, b) in combinations(labels, 2):
            if freq[(i, a), (j, b)] == 0:
                local_tests += 13-len({i, j})
        assert local_tests < 2**20
    changes = Counter()
    for p in combinations(labels, 2):
        a, b, c, d = [pairs[t][p] for t in product(range(2), repeat=2)]
        if a == b == c == d:
            changes["constant"] += 1
        elif a == b and c == d:
            assert (p[0][0], p[1][0]) == (0, 1)
            changes["first"] += 1
        else:
            assert a == c and b == d and (p[0][0], p[1][0]) == (2, 3)
            changes["second"] += 1
    return changes, sum(map(len, columns.values()))


def charge():
    def g(a):
        return (a-1)*(a-2)//2
    trials = 0
    for p, q, r in product(range(-20, 21), repeat=3):
        a = p+q-r
        t = g(p)+g(q)+g(r)
        if t:
            assert g(a) <= 4*t
        elif g(a):
            assert (a, p, q, r) in [(0, 1, 1, 2), (3, 2, 2, 1)]
        trials += 1
    return trials


def layers():
    for t in range(1, 31):
        levels = [1, 2]+[2048*j*j for j in range(1, t+1)]
        total = Q()
        for j in levels:
            a = Q(1)
            for i in levels:
                if i != j:
                    a *= Q(i, i-j)
            if j <= 2:
                assert abs(a) <= 4
                total += abs(a)/2**20
            else:
                assert abs(a) <= Q(16, j*j)
                total += abs(a)*j
        assert total < Q(1, 8)
    assert 4*2**20 * (Q(1, 2**46) + Q(32**2, 2**60)) < Q(1, 131072)
    assert Q(384, 65536) < Q(1, 128)
    assert 129**128 < 128**128 * 4
    assert Q(7, 8)**6 < Q(1, 2)
    assert 3**4 * Q(3, 4)**32 < 1
    return len(levels)-2


def parity():
    # All two-coordinate strategies whose guessed vectors are shares.
    best = 0
    for first in product(range(4), repeat=4):
        for second in product(range(4), repeat=4):
            wins = sum((i & j) == (first[i] ^ second[j])
                       for i, j in product(range(4), repeat=2))
            best = max(best, wins)
    assert best == 10
    return best


if __name__ == "__main__":
    print("Pair dependence and clean masks", edge())
    print("Three-probe charge checks", charge())
    print("Interpolation sizes", layers())
    print("Best two-coordinate score out of sixteen", parity())
