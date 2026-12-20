"""Exact small controls for the two domination prices. No dependencies."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod

alphabet = range(3)
half = F(1, 2)
a = F(2, 3)
counts = Counter()


def tags(x, p):
    # 0..2 reveal, 3..5 tagged other, 6 blank
    return [(x, half), (6, p)] + [(3 + w, (half - p) / 2)
                                  for w in alphabet if w != x]


def reference(y, z):
    if y == 6:
        return F(1, 3)
    if y < 3:
        return F(y != z, 2)
    return F(y == 3 + z)


def masses(x, p, words):
    for pattern in product(*(tags(i, p) for i in x)):
        y, weights = zip(*pattern)
        mass = prod(weights)
        if mass:
            row = [prod(reference(i, j) for i, j in zip(y, z)) for z in words]
            assert sum(row) == 1
            yield y, mass, row


def profile(n, p, L):
    return sum(comb(n, k) * p**k * (1-p)**(n-k) * min(1, L*a**k)
               for k in range(n+1))


def subsets(values):
    sums = [F(0)]
    for value in values:
        sums += [s + value for s in sums]
    return sums


def events(target, rows, L):
    demand = subsets(target)
    capacity = [F(0)] * len(demand)
    for _, mass, row in rows:
        for j, probability in enumerate(subsets(row)):
            capacity[j] += mass * min(1, L * probability)
    counts["conditional event tests"] += len(demand)
    return max(b - r for b, r in zip(demand, capacity))


def no_match(x, z):
    return all(i != j for i, j in zip(x, z))


def replay(n, p, L, noisy):
    words = list(product(alphabet, repeat=n))
    valid_mass = F(1) - (F(1, 12) if noisy else 0)
    for x in words:
        target = [prod((1-valid_mass if i == j else valid_mass/2)
                       for i, j in zip(x, z)) for z in words]
        rows = list(masses(x, p, words))
        assert sum(w for _, w, _ in rows) == 1
        actual = [F(0)] * len(words)
        proposal = [F(0)] * len(words)
        for y, mass, row in rows:
            k = y.count(6)
            b = a**k
            allowed = min(1, L*b)
            if noisy and k == 2:
                patterns = [F(i, 288) for i in (170, 55, 8)]
            else:
                # Includes the noisy one-blank entry at either length.
                patterns = None
            total = F(0)
            for j, (z, r) in enumerate(zip(words, row)):
                if patterns:
                    matches = sum(i == v for i, v in zip(x, z))
                    c = patterns[matches] / 2**(2-matches)
                elif no_match(x, z):
                    c = r * allowed / b
                else:
                    c = r * (1-allowed) / (1-b) if k else F(0)
                assert 0 <= c <= L*r
                total += c
                actual[j] += mass*c
                proposal[j] += mass*r
                counts["conditional cells"] += 1
            assert total == 1
        overlap = sum(map(min, actual, target))
        assert overlap == 1 - events(target, rows, L)
        latent = sum(min(b, L*r) for b, r in zip(target, proposal))
        if noisy:
            assert target == actual
            assert profile(n, p, L) == valid_mass**n
            assert profile(n, p, L-F(1, 1000)) < valid_mass**n
            assert max(b/r for b, r in zip(target, proposal)) == F(11, 10)**n
        else:
            assert overlap == profile(n, p, L)
            assert latent == min(1, L*(1-p/3)**n)
        counts["state rows"] += 1


def verify_dual(n, p):
    words = list(product(alphabet, repeat=n))
    table = {}
    for x in words:
        for y, mass, _ in masses(x, p, words):
            table.setdefault(y, {})[x] = mass / len(words)
    avg = F(0)
    flag = F(0)
    for y, weights in table.items():
        mass = sum(weights.values())
        best = max(sum(w for x, w in weights.items() if no_match(x, z))
                   for z in words)
        assert best == mass * a**y.count(6)
        avg += best
        flag += mass * (best == mass)
        counts["posterior maxima"] += 1
    assert avg == (1-p/3)**n
    assert flag == (1-p)**n


if __name__ == "__main__":
    assert F(85, 64) < F(5, 4)**2
    for length in (1, 2):
        for probability in (F(0), F(1, 4), half):
            verify_dual(length, probability)
            for factor in (1, F(5, 4), F(3, 2), F(9, 4)):
                replay(length, probability, factor, False)
        replay(length, half, F(5, 4) if length == 1 else F(85, 64), True)
    print(dict(counts))
