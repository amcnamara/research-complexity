"""Finite checks for colours.md. Run with Python 3 without -O."""

from collections import Counter
from itertools import combinations, permutations, product


def avoid(q):
    words = set(permutations(tuple(range(q)) * 2))
    masks = [sum(1 << (q * i + a) for i, a in enumerate(w)) for w in words]
    full = (1 << (2 * q * q)) - 1
    tests = set(range(1 << (2 * q * q if q == 2 else 3 * q)))
    tests |= {full ^ x for x in tests}
    for f in tests:
        misses = sum(not (f & w) for w in masks)
        j = bin(f).count("1")
        assert misses * (4 * q) ** j <= len(words) * (4 * q - 1) ** j
    return len(tests)


def matches():
    words = list(set(permutations((0, 0, 1, 1))))
    rules = [tuple(zip(ij, ab)) for ij in combinations(range(4), 2)
             for ab in product(range(2), repeat=2)]
    tested = 0
    for offset in range(len(rules)):
        order = rules[offset:] + rules[:offset]
        def match(w, rule):
            return all(w[i] == b for i, b in rule)
        winners = [next(j for j, rule in enumerate(order) if match(w, rule))
                   for w in words]
        images = set()
        for p in product((-1, 0, 1), repeat=4):
            for j in {j for w, j in zip(words, winners)
                      if all(a == -1 or a == b for a, b in zip(p, w))}:
                image = list(p)
                new = []
                for i, b in order[j]:
                    if p[i] == -1:
                        image[i] = b
                        new.append(i)
                assert next(h for h, r in enumerate(order) if match(image, r)) == j
                key = tuple(image), tuple(new)
                assert key not in images
                images.add(key)
        tested += len(images)
    for mask in range(512):
        event = [(i, j) for i, j in product(range(3), repeat=2)
                 if mask >> (3 * i + j) & 1]
        rows, cols = (len({pair[i] for pair in event}) for i in (0, 1))
        # Reveal an independent half of the two uniform ternary blocks.
        mass36 = 9 * bool(event) + 3 * (rows + cols) + len(event)
        assert mass36 ** 2 >= 144 * len(event)
    return tested


def plant(q, h=4):
    size = 2 * q
    counts = Counter()
    for w in product(range(size), repeat=h):
        for b, a in product(range(h), range(size)):
            changed = w[:b] + (a,) + w[b + 1:]
            counts[changed, b, a] += 1
    assert len(counts) == size ** h * h
    assert all(a == w[b] and count == size for (w, b, a), count in counts.items())
    return len(counts)


def budget():
    count = 0
    for q, t, d, b in product(range(2, 20), range(1, 17), range(1, 17), range(9)):
        lam = (q - 1).bit_length()
        s = t * lam + d + b
        a = 2 * (d + b + 2 + (3 + 2 * lam) * t)
        k = a + d + 8
        assert a <= 12 * s and k <= 17 * s and a + 2 + k <= 30 * s
        assert (8 * q * q) ** t * 2 ** (d + b + 2) <= 2 ** (a // 2)
        assert 2 * t >= 2 and d + 4 - k <= -a - 2
        assert 128 * s >= 4 * (a + 2 + k)
        count += 1
    return count



def overlap():
    """Two independent even triples. A star hides one sign in one triple."""
    from fractions import Fraction
    from math import comb
    rows = [x for x in product((-1, 1), repeat=6) if
            x[0] * x[1] * x[2] == x[3] * x[4] * x[5] == 1]
    cols = [y for y in product((-1, 0, 1), repeat=6) if y.count(0) == 1]
    reject = [y for y in cols if min(y[0]*y[1]*y[2], y[3]*y[4]*y[5]) < 0]
    assert len(rows) == 16 and len(cols) == 192 and len(reject) == 96
    def rank(mat):
        basis = {}
        for row in mat:
            v = list(map(Fraction, row))
            for j, b in sorted(basis.items()):
                if v[j]:
                    v = [x - v[j] * y for x, y in zip(v, b)]
            if any(v):
                j = next(i for i, x in enumerate(v) if x)
                basis[j] = [x / v[j] for x in v]
        return len(basis)
    def answers(x, y):
        return [(i, x[i]) for i in range(6) if x[i] * y[i] == -1]
    def kernel(x, y):
        return 1 + sum(a*b for a, b in zip(x, y))
    assert all(sum(kernel(x, y) for x in rows) == len(rows) for y in cols)
    beta = Fraction(len(reject), len(cols))
    norm2 = Fraction(4, 6 * 2)
    p = max(len(answers(x, y)) for x in rows for y in reject)
    def assignment(a, label, split):
        assert a
        if split:
            return Fraction(int(label in a), len(a))
        return int(a[0] == label)
    costs = []
    for split in (False, True):
        total_rank = 0
        energy = Fraction(0)
        for label in product(range(6), (-1, 1)):
            z = [[assignment(answers(x, y), label, split) for y in reject] for x in rows]
            r = rank(z)
            total_rank += r
            den = len(rows) * len(cols)
            uj = Fraction(sum(v*v for row in z for v in row), den)
            energy += uj
            value = Fraction(sum(kernel(x, y)*v for x, row in zip(rows, z)
                                 for y, v in zip(reject, row)), den)
            assert value*value <= norm2 * r * uj
        assert energy <= beta and beta*beta <= norm2 * total_rank * energy
        if not split:
            assert total_rank <= sum(comb(12, i) for i in range(1, p + 1))
        costs.append((total_rank, energy))
    return p, costs


if __name__ == "__main__":
    assert __debug__
    print("avoidance", [avoid(q) for q in (2, 3)])
    print("recoverable images", matches(), "two-block events", 512)
    print("posterior entries", [plant(q) for q in (2, 3)])
    print("budget", budget())
    print("overlap", overlap())
