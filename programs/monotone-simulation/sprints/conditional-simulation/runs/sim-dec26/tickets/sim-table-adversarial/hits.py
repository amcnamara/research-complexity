"""Small exact incidences, hidden marks and lists. No graph search."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb

checks = Counter()


@cache
def matchings(n, h):
    return tuple(edges for edges in combinations(combinations(range(n), 2), h)
                 if len(set().union(*edges)) == 2*h)


def hit(pool, matching):
    return all(pool.intersection(e) for e in matching)


for n in range(4, 11):
    for h in range(1, min(4, n//2)+1):
        hidden = matchings(n, h)
        for size in range(h, n+1):
            W = set(range(size))
            p = Fraction(sum(hit(W, e) for e in hidden), len(hidden))
            bound = Fraction(2**h*comb(size, h), comb(n, h))
            assert p <= bound
            checks["matching_fibers"] += len(hidden)
            if size == h:
                assert p == bound
                checks["exact"] += 1
            assert p >= Fraction(comb(size, h), comb(n, h))

# Sample all positions potentially hit by one negative request. Only the
# count of surviving marks matters. Test the exact finite Markov inequality.
for d in range(1, 7):
    for g in range(1, 6):
        for blocked in combinations(range(d+g), g):
            costs = [p-i for i, p in enumerate(blocked)]
            hist = Counter({0: 1})
            for t in costs:
                nxt = Counter()
                for val, freq in hist.items():
                    nxt[val+1] += freq*(d-t)
                    nxt[val] += freq*t
                hist = nxt
            assert sum(hist.values()) == d**g
            assert sum(k*v for k, v in hist.items()) == (d*g-sum(costs))*d**(g-1)
            for h in range(1, g+1):
                c = g-h+1
                fail = sum(freq for k, freq in hist.items() if k < h)
                assert fail*c*d <= sum(costs)*d**g
                checks["marks"] += 1

# Joint law of a low group followed by its extra position.
for d in range(1, 7):
    final = Counter()
    for a in combinations(range(2*d), d):
        for i in set(range(2*d))-set(a):
            final[frozenset(a) | {i}] += 1
    assert len(final) == comb(2*d, d+1)
    assert set(final.values()) == {d+1}
    checks["group_histories"] += sum(final.values())

# For a selected prefix of u absences, check the stable omission list
# against every restoration and each candidate set of h extra omissions.
for n in range(4, 10):
    for g in range(1, min(3, n//2)+1):
        for L in matchings(n, g):
            for h in range(g+1):
                u = g-h
                prefix = L[:u]
                omit = {e[0] for e in prefix}
                rest = {e[0] for e in L[u:]}
                assert len(omit | rest) == g and hit(omit | rest, L)
                for z in product((0, 1), repeat=g):
                    kept = tuple(e for e, b in zip(L, z) if b)
                    if not set(prefix) <= set(kept):
                        continue
                    assert kept[:u] == prefix
                    assert len(rest) == h
                    checks["prefix"] += 1

# With g absent edges and t requests, the factor for raising all g
# can vanish at t=d, even though a partial restoration might still work.
for d in range(1, 8):
    for g in range(2, 9):
        costs = [d] + [0]*(g-1)
        assert sum(t < d for t in costs) == g-1
        checks["partial_only"] += 1
print(dict(checks))
