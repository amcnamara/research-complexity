"""Grid, quantile and antichain controls for the two transfer arguments."""

from fractions import Fraction as Q
from itertools import product, combinations
from random import Random

from crossing import prob

rng = Random(304)


def distance(x, y):
    return max(abs(a-b) for a, b in zip(x, y))


def grids():
    checked = charged = holes = 0
    for cap in [(9, 10), (6, 7, 8), (5, 5, 5, 5)]:
        lattice = [p for p in product(*(range(a+1) for a in cap))
                   if sum(p) == sum(cap)//2]
        delta = [[distance(x, y) for y in lattice] for x in lattice]
        s = set(range(len(lattice)))
        # Use even radii since the proof reserves the half-radius shell.
        for radius in (2, 4):
            for trial in range(250):
                count = 1 if trial < 50 else rng.randint(1, len(lattice)-1)
                B = set(rng.sample(sorted(s), count))
                F = {x for x in s if min(delta[x][y] for y in B) > 2*radius}
                if not F:
                    continue
                to_far = [min(delta[x][y] for y in F) for x in s]
                C = {x for x in s if to_far[x] > radius}
                W = {x for x in s if to_far[x] == radius//2}
                assert B <= C and W <= (s - F - C) and W
                for x in B | F:
                    step = to_far[x] if x in B else min(delta[x][y] for y in C)
                    assert step > radius
                    assert any(delta[x][y] <= step for y in W)
                    if x in B:
                        assert min(delta[x][y] for y in s-C)*2 >= step
                    charged += 1
                for x in W:
                    assert min(delta[x][y] for y in C)*2 >= radius
                holes += len(s - F - W - B)
                checked += 1
    return checked, charged, holes


def quantiles():
    tests = failures = 0
    for n in (16, 24, 32, 48):
        for k in range(2*n//5, 3*n//5+1):
            for d in range(1, min(6, n-k)+1):
                for r in range(1, n):
                    lo = d*r//n-1
                    hi = -(-d*r//n)+1
                    a, b = [Q(0)], [Q(0)]
                    for j in range(r+1):
                        a.append(a[-1]+prob(n, r, k, j))
                        b.append(b[-1]+prob(n, r, k+d, j))
                    assert a[-1] == b[-1] == 1
                    i = j = 0
                    lost = Q(0)
                    while i <= r and j <= r:
                        length = min(a[i+1], b[j+1])-max(a[i], b[j])
                        if length > 0:
                            assert i <= j
                            if not lo <= j-i <= hi:
                                lost += length
                        x, y = a[i+1], b[j+1]
                        i += int(x <= y)
                        j += int(y <= x)
                    def cdf(c, z):
                        return c[max(0, min(z, len(c)-1))]
                    # Union over count cuts. Keep tail costs when ratios fail.
                    charge = sum(max(Q(0), cdf(b, x+lo)-cdf(a, x))
                                 + max(Q(0), cdf(a, x)-cdf(b, x+hi))
                                 for x in range(-r-1, 2*r+3))
                    assert lost <= charge
                    failures += int(lost > 0)
                    tests += 1
    return tests, failures


def antichains():
    checks = 0
    for r in range(1, 5):
        sets = list(range(1 << r))
        probabilities = [prob(17, r, 8, j) for j in range(r+1)]
        sizes = [sum(u.bit_count() == j for u in sets) for j in range(r+1)]
        for size in range(max(sizes)+1):
            for A in combinations(sets, size):
                if any((a & b) in (a, b) for a, b in combinations(A, 2)):
                    continue
                assert sum(probabilities[x.bit_count()]/sizes[x.bit_count()]
                           for x in A) <= max(probabilities)
                checks += 1
    return checks


if __name__ == "__main__":
    print("nonvacuous grids, charged starts, remaining sites", grids())
    print("quantile checks, positive exceptions", quantiles())
    print("antichains", antichains())
