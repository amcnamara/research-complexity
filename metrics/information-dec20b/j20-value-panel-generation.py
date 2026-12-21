"""Adaptive mixed crossings, incompatible subsets and large-box exposure."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import prod, factorial
from functools import cache

edges = list(product(range(2), repeat=3))
sets = [()] + [(e,) for e in edges] + [
    (e, f) for e, f in combinations(edges, 2) if all(i != j for i, j in zip(e, f))
]
price = F(1, 3)


def part(weights):
    return sum(prod(price*weights[e] for e in subset)
               for subset in sets if all(e in weights for e in subset))


def panel(site_lists):
    sites = [(i, a) for i, group in enumerate(site_lists) for a in group]
    cells = list(product(*site_lists))
    for bits in product((-1, 1), repeat=len(sites)):
        x = dict(zip(sites, bits))
        yield {e: prod(x[i, a] for i, a in enumerate(e)) for e in cells}


def mixed():
    # Level one, first panel omits one site in part three.
    # Second panel depends on the first reply and adds new and old cells.
    paths = crossing = checks = 0
    for y in panel([(0, 1), (0, 1), (0,)]):
        old = dict.fromkeys(y, F(1))
        site = (1 + y[0, 0, 0])//2
        replies = list(panel([(site,), (0, 1), (0, 1)]))
        total = cost = 0
        for z in replies:
            new = z.keys() - y.keys()
            # Averaging the two sign likelihoods after one further inclusion.
            updated = {e: 1 + F(y[e]*z.get(e, 0), 4) for e in y}
            pre = part(updated)
            total += pre
            full = part(updated | dict.fromkeys(new, F(1)))
            assert full <= pre*(1+price)**len(new)
            cost += full/(1+price)**len(new)
            paths += 1
            crossing += len(new)
        assert total == len(replies)*part(old)
        assert cost <= total
        checks += 1
    return paths, crossing, checks


def hostile():
    # Four parity characters on a rectangle with one common endpoint.
    # First products all +1. Next fair products multiply to one.
    replies = list(panel([(0, 1), (0, 1), (0,)]))
    before = (1+price)**4
    after = sum(prod(1+price*(1+F(v, 4)) for v in z.values())
                for z in replies)/len(replies)
    assert after-before == (price/4)**4 > 0
    # Disjoint subset partition after a full previous panel, all signs +.
    full = list(panel([(0, 1)]*3))
    b = part(dict.fromkeys(edges, F(1)))
    assert sum(part({e: 1+F(v, 4) for e, v in z.items()})
               for z in full) == len(full)*b
    return after-before


def residual():
    # Compare uniform residual matching with deleting a random endpoint
    # from each part at each step. All entries are nonnegative.
    tests = 0
    for m in range(1, 5):
        for seed in range(8):
            def a(i, j, l):
                return (seed*(i+l+1) + i*j + 3*j*l + 1) % 7
            @cache
            def greedy(I, J, L):
                if not I:
                    return F(1)
                return sum(a(i, j, l)*greedy(I-{i}, J-{j}, L-{l})
                           for i, j, l in product(I, J, L))/len(I)**3
            I = frozenset(range(m))
            direct = F(sum(prod(a(i, p[i], s[i]) for i in I)
                           for p, s in product(permutations(range(m)), repeat=2)),
                       factorial(m)**2)
            assert direct == greedy(I, I, I)
            tests += 1
    return tests


if __name__ == "__main__":
    print("paths, new cells, conditional checks", mixed())
    print("all-subset excess", hostile())
    print("greedy comparisons", residual())
