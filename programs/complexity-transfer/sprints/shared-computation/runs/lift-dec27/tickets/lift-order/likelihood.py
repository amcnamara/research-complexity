"""Rational tests for the stopped likelihood and overlap bounds in range.md."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def trial(n, sets, delta, p, limit, j):
    family = list(map(frozenset, sets))
    t = max(map(len, family))
    assert 0 < delta < p < F(1, 2) and 2 <= j <= t
    # Give nonuniform weights satisfying the truncated upper bounds with C = 1.
    m = 3
    raw = {s: F(i + 1, m**min(j, len(s))) for i, s in enumerate(family)}
    total = sum(range(1, len(family)+1))
    mass = {s: x/total for s, x in raw.items()}
    for k in range(1, j+1):
        for subset in combinations(range(n), k):
            assert sum(mass[s] for s in family if s.issuperset(subset)) <= F(1, m**k)
    rows = [y for y in product(range(2), repeat=n)
            if not any(all(y[i] for i in s) for s in family)]
    prefix = {}
    for y in rows:
        for i in range(n+1):
            prefix[y[:i]] = prefix.get(y[:i], 0) + 1

    first = {s: [F(0)]*(n+1) for s in family}
    sums = [F(0)]*n
    second = [F(0)]*n
    joint = {}
    budget, final_budget = F(0), F(0)
    early = [0, 0]
    for y in rows:
        stopped = set()
        w, slow = {s: F(1) for s in family}, dict.fromkeys(family, 0)
        charges = dict.fromkeys(family, F(0))
        for i in range(n+1):
            for s in family:
                first[s][i] += w[s]
                assert w[s] <= p**(-t)*delta**(-limit)
            if i == n:
                break
            q = F(prefix.get(y[:i]+(1,), 0), prefix[y[:i]])
            hits = [s for s in family if i in s]
            value = sum(mass[s]*w[s] for s in hits)
            sums[i] += value
            second[i] += value**2
            charge = int(q < delta) + F(int(q < p), limit)
            budget += charge*value
            for s, u in combinations(hits, 2):
                key = i, s, u
                joint[key] = joint.get(key, F(0)) + w[s]*w[u]
            for s in hits:
                charges[s] += charge
                if s in stopped:
                    continue
                slow[s] += int(q < p)
                if q < delta or slow[s] == limit:
                    early[int(q >= delta)] += int(w[s] > 0)
                    stopped.add(s)
                else:
                    w[s] *= y[i]/q
        for s in family:
            assert w[s] == 0 or (s in stopped and charges[s] >= 1)
            final_budget += mass[s]*charges[s]*w[s]

    count = len(rows)
    assert budget == final_budget and budget >= count*sum(mass.values())
    assert all(row == [count]*(n+1) for row in first.values())
    for (i, s, u), value in joint.items():
        overlap = len(s & u & set(range(i)))
        assert value/count <= min(delta**(-overlap), p**(-t)*delta**(-limit))
    rhs = ((1 + 1/(delta*m))**t-1)/m + F(comb(t, j-1), m**j)*p**(-t)*delta**(-limit)
    for i in range(n):
        a = sum(mass[s] for s in family if i in s)
        assert sums[i] == count*a
        assert second[i]/count - a*a <= a*rhs
    return count*len(family)*(n+1), len(joint), *early


def factorials():
    tests = 0
    for m, h, count in [(2, 2, 5), (3, 2, 4), (2, 3, 4)]:
        totals = [0]*count
        for w in product(range(m), repeat=h*count):
            x = sum(not any(w[i:i+h]) for i in range(0, len(w), h))
            for r in range(1, count+1):
                falling = prod(x-i for i in range(r))
                assert max(0, x-r)**r <= falling
                totals[r-1] += falling
                tests += 1
        for r, value in enumerate(totals, 1):
            assert value == prod(count-i for i in range(r))*m**(h*(count-r))
    return tests


def obstruction():
    """Check the half-success cost for every deletion in three tiny blocks."""
    n, r, t = 9, 3, 2
    blocks = [set(range(i, i+r)) for i in range(0, n, r)]
    zero_blocks = [tuple(i for i, b in enumerate(blocks) if all(x[z] == 0 for z in b))
                   for x in product(range(2), repeat=n)]
    rows = [choices for choices in zero_blocks if choices]
    for k in range(n+1):
        for removed in combinations(range(n), k):
            failed = {i for i, b in enumerate(blocks) if len(b.difference(removed)) >= t}
            good = sum(failed.isdisjoint(choices) for choices in rows)
            assert good*len(blocks) <= len(rows)*(len(blocks)-len(failed))
            assert 2*good < len(rows) or 2*k >= len(blocks)*(r-t+1)
    return 2**n


if __name__ == "__main__":
    print("factorial moment terms, deletion sets", factorials(), obstruction())
    tests = [(6, [(0, 3, 4), (0, 1, 3), (1, 2), (2, 5), (3, 5)]),
             (7, [(0, 1, 3, 6), (0, 1, 3, 5), (1, 2, 6), (2, 4), (3, 4)]),
             (8, [(i, i+1) for i in range(7)] + [(0, 3, 5), (2, 4, 6)])]
    results = [trial(n, sets, F(1, 5), F(9, 20), budget, j)
               for n, sets in tests for budget in [1, 2, 3] for j in [2, 3]]
    totals = tuple(map(sum, zip(*results)))
    assert all(totals)
    print("prefix weights, pair bounds, severe stops, budget stops", *totals)
