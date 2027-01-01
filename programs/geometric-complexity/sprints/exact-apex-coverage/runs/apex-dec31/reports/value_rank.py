"""Finite checks for common value records. All slopes and gaps are integral."""
from itertools import permutations, product, combinations
from math import gcd


def ray(a, b):
    assert a >= 0 and b >= 0 and a + b > 0
    d = gcd(a, b)
    return a // d, b // d


def score(order, prefix, u):
    return 2*u*len(prefix) - u*u - sum(2*order[h]-1 for h in prefix)


def gaps(r, s, t):
    positions = sorted(range(len(r)), key=r.__getitem__)
    for i in range(1, len(r)):
        p = positions[:i]
        assert score(r, p, i) == 0
        yield -score(s, p, i), -score(t, p, i)


def options(triple):
    for left, right in combinations(gaps(*triple), 2):
        if left[0]*right[1] != left[1]*right[0]:
            return left, right
    raise AssertionError(triple)


def test():
    triples = blocks = terminals = 0
    for n in (3, 4):
        ranks = list(permutations(range(1, n+1)))
        for triple in permutations(ranks, 3):
            a, b = options(triple)
            assert ray(*a) != ray(*b)
            triples += 1
        if n != 3:
            continue
        # All three centers have the same empty basis record for the graph
        # with one max(height, score) per word. Its base-slot slack is the gap.
        pairs = set()
        for triple in permutations(ranks, 3):
            pairs.add(options(triple))
            for mask in range(1 << n):
                w = [j for j in range(n) if mask >> j & 1]
                for u in range(n+1):
                    values = [score(r, w, u) for r in triple]
                    assert all(max(0, v) == 0 for v in values)
                    if values[0] == 0 and any(values):
                        assert ray(-values[1], -values[2]) in {
                            ray(x, y) for x, y in gaps(*triple) if x or y}
                        terminals += 1
        weights = [4096**(1 << j) for j in range(3)]
        for row in product(pairs, repeat=3):
            seen = set()
            for choice in product(*row):
                totals = [sum(w * p[d] for w, p in zip(weights, choice)) for d in (0, 1)]
                seen.add(ray(*totals))
            assert len(seen) == 8
            blocks += 1
    print("permutation triples", triples, "slot checks", terminals, "three-block rows", blocks)


if __name__ == "__main__":
    test()
