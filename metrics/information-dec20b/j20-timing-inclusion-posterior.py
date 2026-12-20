"""Posterior charges at selective acceptance. Standard library, Python 3.13."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import fsum, log2, prod


def entropy(rows):
    assert sum(p for _, p in rows) == 1

    @lru_cache(None)
    def h(fields):
        table = defaultdict(Q)
        for row, p in rows:
            table[tuple(row[i] for i in fields)] += p
        return -fsum(p * log2(p) for p in table.values() if p)

    def conditional(x, y=()):
        return h(tuple(sorted(set(x+y))))-h(tuple(sorted(set(y))))

    return conditional


def membership(n):
    return [x for x in product(range(2), repeat=n) if sum(x) == n//2]


def charges(n, rows):
    h = entropy(rows)
    s, x, w = tuple(range(n)), tuple(range(n, 2*n)), (2*n,)
    base = fsum(h((i,), w) for i in s)
    tc = base-h(s, w)
    raw = base-fsum(h((i,), w+x[:i]+s[i+1:]) for i in s)
    paid = fsum(h((i,), w+(n+i,))-h((i,), w+x[:i+1]+s[i+1:]) for i in s)
    defect = fsum(h((n+i,), (i,)+w) for i in s)-h(x, s+w)
    assert min(tc, raw, paid, defect) > -1.e-10
    assert paid <= tc+defect+1.e-10
    return tc, raw, paid, defect


def tilt(n, refresh, mode):
    """X_i reveals S_i with probability 1-refresh, else gives a dummy."""
    states = membership(n)
    rows, groups = [], [[], []]
    for s, flags in product(states, product(range(2), repeat=n)):
        x = tuple(2 if e else t for e, t in zip(flags, s))
        q = prod(refresh if e else 1-refresh for e in flags)/len(states)
        # Biased parity record. Neither possible transcript vanishes.
        parity = sum(bit for i, bit in enumerate(s) if mode >> i & 1) % 2
        favored = (sum(x)+s[0]+mode) % 2
        for j in (0, 1):
            row = s+x+(j,)
            p = q*Q(3 if j == parity else 1, 4)
            rows.append((row, p))
            # Retain exactly 1/4 of each input pair, sometimes biasing J maximally.
            accepted = q*Q(j == favored, 4)
            for group, wt in zip(groups, (accepted, p-accepted)):
                if wt:
                    group.append((row, wt))
    tc, raw, paid, defect = charges(n, rows)
    assert abs(defect) < 1.e-10
    assert abs(refresh*raw-paid) < 1.e-10
    selected = []
    for group in groups:
        b = sum(p for row, p in group)
        vals = charges(n, [(row, p/b) for row, p in group])
        assert vals[-1] <= -log2(b)+1.e-10
        selected.append(float(b)*vals[0])
    assert sum(selected) <= tc+1+1.e-10
    return paid


def pin_test(n):
    # One global orientation bit can have full marginal effect on a
    # complement pair. Adding it removes an extensive posterior deficit.
    states = membership(n)
    rows = [(s+(min(s, tuple(1-v for v in s)), s[0]), Q(1, len(states))) for s in states]
    h = entropy(rows)
    for ctx, expected in (((n,), n-1), ((n, n+1), 0)):
        assert abs(fsum(h((i,), ctx) for i in range(n)) -
                   h(tuple(range(n)), ctx) - expected) < 1.e-10


def interpolation():
    count = 0
    for t, u, v, w in product(range(9), repeat=4):
        tau, rate, base, f = (Q(z, 8) for z in (t, u, v, w))
        if tau > rate or f < base:
            continue
        for step in range(1, 8):
            lam = Q(step, 8)
            bound = rate+(1/lam-1)*tau
            assert bound <= rate/lam
            assert (1-lam)*(f+lam*(f-base)/(1-lam))+lam*base == f
            assert (bound-rate+tau)*lam == tau
            count += 1
    print(count, "exact boundary budgets")


if __name__ == '__main__':
    interpolation()
    nchecks = 0
    for n in (2, 3, 4):
        for d in (Q(1, 8), Q(1, 2), Q(3, 4)):
            for mode in range(2**n):
                tilt(n, d, mode)
                nchecks += 1
    for n in range(2, 13, 2):
        pin_test(n)
    print(nchecks, "mixed chains with selected and discarded posterior charges")
    print("Complement pins through length 12 passed")
