"""Exact checks of the row-cover threshold. Uses no optimization package."""
from collections import defaultdict
from functools import cache
from itertools import combinations, product
from math import comb, prod


@cache
def cardinal(lo, hi, node, x):
    """Consecutive interpolation nodes from lo (inclusive) to hi (exclusive)."""
    others = [z for z in range(lo, hi) if z != node]
    num = prod(x-z for z in others)
    den = prod(node-z for z in others)
    assert num % den == 0
    return num // den


def layer(prev, m, t, d):
    # Adapt the terminal interpolation of ge-order-growth/ranks.py.
    # Here the first permitted rank is d, and there are d+1 nodes when possible.
    out = defaultdict(int)

    def visit(k, suffix):
        end = suffix[0] if suffix else m
        if end-d < k:
            return
        if k > 1:
            for y in range(d+k-1, end):
                visit(k-1, (y,) + suffix)
        first = max(d, end-d-1)
        for lead in combinations(range(d, end), k-1):
            target = prev.get(lead+suffix, 0)
            start = lead[-1]+1 if lead else 0
            errors = [(x, target - out.get(lead+(x,)+suffix, 0))
                      for x in range(start, end)]
            for y in range(first, end):
                delta = sum(v*cardinal(first, end, y, x) for x, v in errors if v)
                if delta:
                    assert y >= start
                    out[lead+(y,)+suffix] += delta

    visit(t, ())
    return {k: v for k, v in out.items() if v}


def check_gaps(prev, cur, m, t, d):
    tested = 0
    assert all(xs[0] >= d and tuple(sorted(set(xs))) == xs for xs in cur)
    for row in combinations(range(m), t-1):
        outer = (-1,)+row+(m,)
        for j in range(t):
            gap = range(outer[j]+1, outer[j+1])
            for e in range(d+1):
                diff = sum(x**e * (cur.get(row[:j]+(x,)+row[j:], 0)
                                    - prev.get(row, 0)) for x in gap)
                assert diff == 0
                tested += 1
    return tested


def check_deletions(laws, m, r):
    # Test the simultaneous moment consequence directly on sorted rank tuples.
    count = 0
    for t in range(1, r+1):
        for u in range(1, t+1):
            c = t-u
            max_deg = 2*(r-c)-u
            powers = [p for p in product(range(max_deg+1), repeat=u)
                      if sum(p) <= max_deg]
            for live in combinations(range(t), u):
                residual = defaultdict(int)
                for xs in combinations(range(m), t):
                    fixed = tuple(xs[i] for i in range(t) if i not in live)
                    delta = laws[t].get(xs, 0) - laws[c].get(fixed, 0)
                    if delta:
                        for p in powers:
                            residual[fixed, p] += delta * prod(
                                xs[i]**e for i, e in zip(live, p))
                assert not any(residual.values())
                count += len(powers)
    return count


def check_crossing(laws, m):
    # A BB AA BB A has no exclusive A with fewer than two adjacent B labels.
    mass = sum(v*comb(b-a-1, 2)*comb(d-c-1, 2)
               for (a, b, c, d), v in laws[4].items())
    assert mass == comb(m, 8)
    return mass


def check_pair_step():
    # The alternating count for two marked positions has the required degree.
    for a, b in product(range(8), repeat=2):
        k = a+b+1
        for g in range(k+1, 25):
            values = [comb(x, a+1)*comb(g-1-x, b) -
                      comb(x, a)*comb(g-1-x, b+1) for x in range(g)]
            assert sum(values) == 0
            for _ in range(k):
                values = [v-u for u, v in zip(values, values[1:])]
            assert set(values) == {(-1)**b*comb(k+1, a+1)}


def replay(r):
    m = 2**(r+1)-1
    laws = [{(): 1}]
    count = 0
    for t in range(1, r+1):
        d = 2**(r-t+1)-1
        cur = layer(laws[-1], m, t, d)
        count += check_gaps(laws[-1], cur, m, t, d)
        laws.append(cur)
    first = tuple(laws[1].get((i,), 0) for i in range(m))
    b = 2**r-1
    assert first[-1] == 1-comb(2*b, b+1)
    if r == 2:
        assert first == (0, 0, 0, 35, -70, 56, -14)
    if r <= 3:
        print(r, m, count, "gap tests, monomial tests", check_deletions(laws, m, r))
    else:
        print(r, m, count, "gap tests, crossing mass", check_crossing(laws, m))


if __name__ == '__main__':
    check_pair_step()
    for rows in range(1, 5):
        replay(rows)
