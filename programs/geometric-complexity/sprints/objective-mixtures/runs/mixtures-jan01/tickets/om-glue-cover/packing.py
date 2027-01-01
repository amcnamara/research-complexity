"""Exact checks on transversal blocks and the weighted tree ceiling."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial

def blocks():
    pairs_checked = 0
    for q in range(1, 13):
        slots = [x for x in product(range(q), repeat=3) if sum(x) == 3*(q-1)//2]
        assert len(slots) == (3*q*q+3)//4
        for u, v in permutations(slots, 2):
            signs = tuple((i > j)-(i < j) for i, j in zip(u, v))
            assert {-1, 1} <= set(signs)
            assert signs.count(0) <= 1
            pairs_checked += 1
    return pairs_checked


def points(n):
    # Independently permute ranks in each of three banks. Under any
    # word of disjoint successive choices, one next triple per point.
    ps = list(permutations(range(1, n+1)))
    active = [tuple(product(ps, repeat=3))]
    heads = 0
    for step in range(n):
        new = []
        for group in active:
            used = [{i for i, rank in enumerate(x) if rank > n-step} for x in group[0]]
            available = [set(range(n))-u for u in used]
            count = {z: 0 for z in group}
            for edge in product(*available):
                def score(z):
                    return sum(x[i] for x, i in zip(z, edge))
                best = max(map(score, group))
                child = tuple(z for z in group if score(z) == best)
                assert best == 3*(n-step) and len(child) == factorial(n-step-1)**3
                for z in child:
                    count[z] += 1
                new.append(child)
            assert all(x == 1 for x in count.values())
            heads += 1
        active = new
    assert len(active) == factorial(n)**3
    return heads


def bounds():
    cases = 0
    for m in range(1, 6):
        for h in range(1, m+1):
            factor = m-h+1
            for t in range(h+1):
                # Scores within each pattern are totals over all children.
                # The first t patterns have an unchanged choice. Increase
                # others by at least the rank factor. Use the parent scale.
                for weights in product(range(4), repeat=m):
                    if t == h and sum(weights[t:]):
                        continue
                    total = sum(weights)
                    if not total:
                        continue
                    s = [F(w if i < t else factor*w, total)
                         for i, w in enumerate(weights)]
                    assert max(sum(x) for x in combinations(s, h)) >= 1
                    cases += 1
    return cases


if __name__ == "__main__":
    print("ordered slot pairs", blocks())
    print("transversal histories", {n: points(n) for n in (2, 3, 4)})
    print("weighted steps", bounds())
