"""Exact controls on shell counts, lifted overlap, and partial binomial slices."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random


def masks_and_tables(n, labels, rng):
    """Three nonuniformly selected menus with input-dependent probabilities."""
    alphabet = list(product(range(4), repeat=n))
    tables = []
    for _ in range(3):
        pairs = list(product(alphabet, range(labels)))
        rng.shuffle(pairs)
        tables.append(pairs)

    def valid(x, u):
        return all(a != b for a, b in zip(x, u))

    mass = [F(0)] * (n+1)
    wrong = 0
    for x in alphabet:
        weights = [rng.randrange(5) for _ in tables]
        weights[0] += 1
        actual = defaultdict(lambda: [F(0)] * (n+1))
        for table, weight in zip(tables, weights):
            u, j = next((y, l) for y, l in table if valid(x, y))
            for mask in product(range(2), repeat=n):
                k = mask.count(0)
                v = next(y for y, l in table if l == j and all(
                    not a or b != c for a, b, c in zip(mask, x, y)))
                if v != u:
                    assert any(not a and b == c for a, b, c in zip(mask, x, v))
                    wrong += 1
                    continue
                options = [(c,) if not a else tuple(t for t in range(4)
                           if t != b and t != c) for a, b, c in zip(mask, x, v)]
                prob = F(weight * 2**k, sum(weights) * 3**n * 2**(n-k))
                for z in product(*options):
                    assert valid(x, z) and sum(b == c for b, c in zip(u, z)) == k
                    actual[z][k] += prob
        for vector in actual.values():
            total = sum(vector)
            if total:
                scale = min(1, 1/(total * 3**n))
                for k, prob in enumerate(vector):
                    mass[k] += prob * scale / len(alphabet)
    for k, h in enumerate(mass):
        pk = F(comb(n, k) * 2**k, 3**n)
        assert h <= pk
        assert h**2 <= pk**2 * len(tables) * labels * F(3, 4)**k * F(2)**(n-2*k)
    return wrong, len(mass)


def count_checks(n):
    weights = [comb(n, k) * 2**k for k in range(n+1)]
    shells = [comb(n, k) * 2**(n-k) for k in range(n+1)]
    assert sum(weights) == sum(shells) == 3**n
    for k in range(n+1):
        assert shells[k] == weights[k] * F(2)**(n-2*k)
        if 2*k >= n:
            assert sum(shells[k:]) <= 2*shells[k]
    # Maximize the conditional blank count by filling atoms from the top.
    # Keep every whole atom above k and a fractional atom at k.
    top = (2*n+1)//3
    total = distance = cases = 0
    for k in range(top, -1, -1):
        for numerator in (1, 2, 3):
            beta = 3*total + numerator*weights[k]
            cost = 3*distance + numerator*weights[k]*(top-k)
            # E(distance) >= beta/(2 max_atom) - 1/2.
            assert (2*cost+beta)*3*max(weights) >= beta**2
            cases += 1
        total += weights[k]
        distance += weights[k]*(top-k)
    return cases


if __name__ == "__main__":
    rng = Random(20261220)
    results = [masks_and_tables(n, labels, rng) for n in range(1, 5)
               for labels in (1, 2, 4)]
    print("Wrong candidates rejected:", sum(w for w, _ in results))
    print("Lifted count inequalities:", sum(c for _, c in results))
    print("Partial-atom checks:", sum(count_checks(n) for n in range(1, 161)))
