"""Exact checks of the order identity and the paired-site control."""
from itertools import permutations, product
from math import comb, factorial


def gains(n):
    size = 1 << n
    all_ones = size-1
    fact = factorial(n)
    tables = exact = 0
    for dirty in range(size):
        m = dirty.bit_count()
        g = n-m
        # Scale both ways of counting by n!.
        via_orders = [0]*size
        steps = set()
        for order in permutations(range(n)):
            x = 0
            for i in order:
                y = x | (1 << i)
                if not dirty & (1 << i):
                    via_orders[x] -= 1
                    via_orders[y] += 1
                    steps.add((x, y))
                x = y
        by_level = [0]*size
        by_level[0] = -g*factorial(n-1)
        by_level[-1] = g*factorial(n-1)
        for x in range(1, all_ones):
            k = x.bit_count()
            j = (dirty & x).bit_count()
            by_level[x] = (m*k-n*j)*factorial(k-1)*factorial(n-k-1)
        assert via_orders == by_level
        for k in range(1, n):
            nums = [m*k-n*(x & dirty).bit_count() for x in range(size)
                    if x.bit_count() == k]
            assert sum(nums) == 0
            assert sum(v*v for v in nums)*(n-1) == len(nums)*m*g*k*(n-k)
        for rank in product(range(3), repeat=size):
            tables += 1
            if any(rank[x] > rank[y] for x, y in steps):
                continue
            exact += 1
            gain = sum(r*c for r, c in zip(rank, via_orders))
            assert gain >= 0
            excess = max(0, gain-2*fact)
            assert excess**2 <= (4*fact)**2*m
    return tables, exact


def control():
    # All possible activity counts. Sum exactly over binomial sample
    # outcomes, with replacement, grouping by the inactive count.
    cases = comparisons = 0
    for sites, budget in ((8, 8), (12, 8), (18, 16), (40, 32), (64, 32), (128, 64)):
        samples = (16*sites**2 + budget**2-1)//budget**2
        for t in range(sites+1):
            cases += 1
            mass = correct = 0
            for count in range(samples+1):
                comparisons += 1
                weight = comb(samples, count)*(sites-t)**count*t**(samples-count)
                mass += weight
                y = sites*count//samples
                score = t+y+budget//2-sites
                decoded = max(0, min(budget-1, score))
                enabled = [z for z in range(sites+1)
                           if t >= z and y+budget//2+z >= sites+decoded]
                if 0 <= score < budget:
                    assert enabled == [t]
                if any(z % 2 == 0 for z in enabled) == (t % 2 == 0):
                    correct += weight
            assert mass == sites**samples
            assert 4*correct >= 3*mass
    return cases, comparisons


if __name__ == "__main__":
    print("rank tables and clean-monotone cases", *map(sum, zip(*(gains(n) for n in (1, 2, 3)))))
    print("control counts and comparisons", *control())
