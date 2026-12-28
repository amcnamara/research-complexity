"""Exact controls for the simultaneous restriction in irregular.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random


def minority(m):
    return F(sum(comb(m, j)*min(j, m-j) for j in range(m+1)), m << m)


def prices(family, n, r, monotone):
    costs = []
    sizes = []
    for rows in family:
        counts = Counter(x for row in rows for x in row)
        d = [max(1, len(row)) for row in rows]
        a = F(sum(d), n)
        h = n/sum(F(1, k) for k in d) if monotone else F(1)
        assert 1 <= h <= a and sum(counts.values()) <= n*a
        costs.append(a*h*h)
        sizes.append((counts, h))
    t = sum(costs)
    heavy = set()
    for (counts, h), cost in zip(sizes, costs):
        k = int(2*t/(r*h*h))
        marked = {x for x in counts if counts[x] > k}
        assert 2*t*len(marked) <= r*n*cost
        assert 1 <= k and k*h*h*r <= 2*t
        heavy.update(marked)
    assert 2*len(heavy) <= r*n
    return heavy


def population(n, m, r):
    # Place the heavy positions first. Fill any unused frozen slots too.
    each = (1-r)*n/(1 << m)
    frozen = r*n/4
    assert each.denominator == frozen.denominator == 1
    one = (1 << m)-1
    fixed = [0, one]*int(frozen)
    free = list(range(one+1))*int(each) + fixed
    assert len(fixed)+len(free) == n
    u = r/(2-r)
    assert F(len(fixed), len(free)) == u
    hist = Counter(free)
    for x in range(1 << m):
        assert F(hist[x], len(free)) == (1-u)/(1 << m)+u*int(x in (0, one))/2
    for i, j in combinations(range(m), 2):
        assert sum(((x >> i) ^ (x >> j)) & 1 for x in fixed+free) == (1-r)*n/2
        assert sum((x >> i) & 1 for x in fixed+free) == n//2
    return fixed, free


def irregular():
    rng = Random(6721)
    cases = hits = samples = maps = 0
    for b, m, z in product(range(8, 14), (3, 5, 7), (2, 3, 4)):
        n, r = 1 << b, F(1, 1 << z)
        if b < z+m:
            continue
        fixed, free = population(n, m, r)
        family = [
            [(0,)]*n,
            [(1, i) if i != 1 else (1,) for i in range(n)],
            [tuple(range(n))]+[(i,) for i in range(1, n)],
            [tuple(range(i % 5)) if i % 8 else () for i in range(n)]]
        for mono in (True, False):
            heavy = prices(family, n, r, mono)
            cases += 1
            if 0 in heavy:
                hits += 1
        # Use the actual monotone restriction. The first two inputs agree
        # across the population even if the price cap did not force them.
        heavy = prices(family, n, r, True)
        front = heavy | {0, 1}
        assert len(front) <= len(fixed)
        order = sorted(front)+sorted(set(range(n))-front)
        rng.shuffle(free)
        assignment = dict(zip(order, fixed+free))
        assert assignment[0] == 0 and assignment[1] == (1 << m)-1
        for rows in family:
            # OR, except use AND for the full row. Empty OR is false.
            edits = [0]*m
            for row in rows:
                answer = 0
                if len(row) == n:
                    answer = (1 << m)-1
                    for x in row:
                        answer &= assignment[x]
                else:
                    for x in row:
                        answer |= assignment[x]
                chosen = int(answer.bit_count() > m//2)
                for i in range(m):
                    edits[i] += chosen ^ ((answer >> i) & 1)
            # Independent of the row, a constant answer agrees with its majority.
            assert max(edits) <= n*minority(m)
            samples += m*n
            maps += 1
    assert hits > 0
    print("prices, forced first positions, actual maps, majority comparisons",
          cases, hits, maps, samples)


def restriction():
    # All count patterns of small and large rows across two maps.
    tested = 0
    for n in (128, 256, 512, 1024):
        options = (0, 1, 2, 4, 8, n)
        for a, b in product(options, repeat=2):
            first, second = tuple(range(a)), tuple(range(b))
            maps = [[first]*(n//4)+[(0,)]*(3*n//4),
                    [second]+[(i,) for i in range(1, n)]]
            for z in (2, 3, 4):
                prices(maps, n, F(1, 1 << z), True)
                tested += 1
    print("unequal row budgets", tested)


if __name__ == "__main__":
    irregular()
    restriction()
