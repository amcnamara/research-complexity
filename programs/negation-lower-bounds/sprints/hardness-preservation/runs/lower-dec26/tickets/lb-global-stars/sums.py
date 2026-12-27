"""Check virtual-slot corrections and six requested values. No circuit search."""

from collections import defaultdict
from itertools import combinations, permutations, product
from random import Random


def short_sums(values, size, modulus):
    parts = defaultdict(list)
    for subset in combinations(range(len(values)), size):
        parts[sum(values[i] for i in subset) % modulus].append(set(subset))
    return parts


def virtual_slots():
    cases = [0, 0]
    n = 6
    for values in product(range(3), repeat=n):
        for k in (1, 2, 3, 4):
            small = short_sums(values, k, 3)
            big = short_sums(values, k+1, 3)
            for i, x in enumerate(values):
                pool = values[:i] + values[i+1:]
                minus = short_sums(pool, k-1, 3)
                plus = short_sums(pool, k+1, 3)
                for total, choices in small.items():
                    if not any(i not in s for s in choices):
                        continue
                    assert ((total-x) % 3 in minus) == (i in set.union(*choices))
                    other = big[(total+x) % 3]
                    assert ((total+x) % 3 in plus) == (i not in set.intersection(*other))
                    cases[0] += 1
                    cases[1] += 1
    return cases


def resource_check():
    # This tests the identities and existence of the adjustments on local
    # blocks. The sizes here do not simulate the asymptotic probability bound.
    rng = Random(144)
    p = 11
    k = 3
    n = 13
    names = list(range(12+144*n*3))
    rng.shuffle(names)

    def singleton(a):
        return (a*a+a+1) % p

    def single(a, b):
        return (a*b+3*(a+b)) % p

    def path(u, c, a):
        return (u*a+c*(u+a)+c*c) % p

    def bridge(a, b):
        return (single(a, b)-singleton(a)-singleton(b)) % p

    def promote(u, c, a):
        return (path(u, c, a)-single(c, a)-singleton(u)) % p

    pools = []
    for _ in range(144):
        increments = [promote(names.pop(), names.pop(), names.pop()) for _ in range(n)]
        pools.append((sum(increments[:k]), short_sums(increments, k-1, p),
                      short_sums(increments, k+1, p)))
    x, y, left, right, outer1, outer2, a, e, *four = names
    signs = (1, -1, 1, -1, -1, -1)
    total = 0
    for order, (u, v, c, d) in enumerate(permutations(four)):
        requests = [promote(u, v, x), promote(x, v, u), promote(v, x, y),
                    promote(y, x, v), promote(u, c, a), promote(v, d, e)]
        change = bridge(u, v)-bridge(x, y)-promote(u, c, a)-promote(v, d, e)
        assert (sum(s*i for s, i in zip(signs, requests))-change) % p == 0
        used = 0
        for i, (s, r) in enumerate(zip(signs, requests)):
            original, smaller, larger = pools[6*order+i]
            target = (original+s*r) % p
            choices = (larger if s > 0 else smaller)[target]
            assert choices
            used += len(choices[0])
            change += original-target
            total += 1
        assert used == 6*k-2 and change % p == 0

    # Index the 24 orders independently of their physical occurrence.
    indexed = list(permutations(four))
    for initial in indexed:
        actuals = [tuple(initial[i] for i in seq) for seq in permutations(range(4))]
        assert sorted(actuals) == sorted(indexed)
    return total, len(indexed)**2


if __name__ == "__main__":
    print("minus and plus equivalences", virtual_slots())
    print("corrections and index/order pairs", resource_check())
