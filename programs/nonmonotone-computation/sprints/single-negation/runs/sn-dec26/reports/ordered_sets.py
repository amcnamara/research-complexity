"""Finite checks for ordered-sets.md. Run with Python 3, assertions enabled."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial
from random import Random


def events(order, n):
    """Yield exactly the nonempty present sets R of size < k served by the rule."""
    listed = sum(1 << i for i in order)
    prefix = 0
    for i in order:
        bit = 1 << i
        yield prefix | bit
        for j in range(n):
            if not (listed >> j) & 1:
                yield prefix | (1 << j)
        prefix |= bit


def counts(n, k, compressed=False):
    rng = Random(107)
    seen = Counter()
    for support in combinations(range(n), k - 1):
        orders = [rng.sample(support, k - 1)] if compressed else permutations(support)
        for order in orders:
            seen.update(events(order, n))
    assert len(seen) == sum(comb(n, r) for r in range(1, k))
    m = comb(n, k - 1)
    for word, hits in seen.items():
        if compressed:
            assert hits >= k
        else:
            assert hits * comb(n, word.bit_count()) == factorial(k - 1) * m * (n - k + 2)
            assert hits >= k * factorial(k - 1)
    return min(seen.values())


def threshold(n, k):
    """Actual simultaneous updates on x=E with A at k+1 and G=D at k-1."""
    tested = 0
    for e in combinations(range(n), k):
        x = set(e)
        good = 0
        for order in permutations(range(n), k - 1):
            listed = set(order)
            for reverse in (False, True):
                y = x.copy()
                for i in e:
                    if i in listed:
                        prefix = set(order[:order.index(i) + 1])
                        out = len(x - prefix) >= k - 1 if reverse else len(x | prefix) >= k + 1
                    else:
                        out = len(x | {i}) >= k + 1 if reverse else len(x - {i}) >= k - 1
                    if out:
                        y.remove(i)
                success = len(y) >= k - 1
                assert success == (reverse or listed <= x)
                good += int(success and not reverse)
                tested += 1
        assert good == k * factorial(k - 1)
    return tested


def squares(n, k):
    rng = Random(997 * n + k)
    weights = {frozenset(a): rng.randrange(-10, 11) for a in combinations(range(n), k - 1)}
    up, down = Counter(), Counter()
    for a, g in weights.items():
        for i in range(n):
            if i in a:
                down[a - {i}] += g
            else:
                up[a | {i}] += g
    norm = lambda values: sum(v * v for v in values.values())
    assert norm(up) == (n - 2*k + 2) * norm(weights) + norm(down)


if __name__ == "__main__":
    cases = updates = 0
    for n in range(2, 10):
        for k in range(2, (n + 2) // 2 + 1):
            counts(n, k)
            squares(n, k)
            updates += threshold(n, k)
            cases += 1
    print(cases, "parameter pairs,", updates, "simultaneous threshold updates")
    print("N=64, k=4, smallest count for 1 <= r < k:", counts(64, 4, True))
