"""Finite residual laws, one shared multiset, and strict prefix comparisons."""
from fractions import Fraction as F
from itertools import combinations, product


def cases():
    checked = joint = 0
    target = F(2, 3)
    cost = (1, 5, 73, 137)
    for k in range(2, 5):
        for masses in combinations(range(1, 8), k-1):
            p = tuple(F(b-a, 8) for a, b in zip((0,)+masses, masses+(8,)))
            u = sum(w*c for w, c in zip(p, cost))
            masks = [tuple(i for i in range(k) if mask >> i & 1) for mask in range(1 << k)]
            rates = {m:sum((p[i] for i in m), F(0)) for m in masks}
            for j in range(1, 13):
                fixed = [int(j*w) for w in p]
                left = [j*w-t for w, t in zip(p, fixed)]
                r = j-sum(fixed)
                assert r == sum(left)
                var = sum(x*(1-x) for x in left)
                nearest = [a+int(x > F(1,2)) for a, x in zip(fixed, left)]
                assert sum(nearest) <= 2*j
                assert sum(c*n for c,n in zip(cost, nearest)) <= 2*j*u
                for m in masks:
                    gap = 3*sum(nearest[i] for i in m) - 2*sum(nearest)
                    assert abs(gap - j*(3*rates[m]-2)) <= 4*var
                    if j*(3*rates[m]-2) > 4*var:
                        assert gap > 0
                for m in masks:
                    assert r <= len(m) + j*(1-rates[m])
                # Use the same rounded multiplicities for all correctness masks.
                mean_cost = F(0)
                mean_count = dict.fromkeys(masks, F(0))
                chance = F(0)
                for fresh in product(range(k), repeat=r):
                    mass = F(1)
                    counts = fixed.copy()
                    for a in fresh:
                        mass *= left[a]/r
                        counts[a] += 1
                    assert sum(counts) == j
                    price = sum(c*n for c, n in zip(cost, counts))
                    mean_cost += mass*price
                    ok = price <= 4*j*u
                    for m in masks:
                        cnt = sum(counts[i] for i in m)
                        mean_count[m] += mass*cnt
                        if rates[m] > target and cnt <= j*target:
                            ok = False
                    if ok:
                        chance += mass
                    checked += 1
                assert mean_cost == j*u
                assert all(mean_count[m] == j*rates[m] for m in masks)
                if not r:
                    assert chance == 1
                # A finite exact existence check in a subset of the cases.
                if chance:
                    joint += 1
    return checked, joint


def comparisons():
    tested = 0
    for j in range(1, 25):
        for base in range(j+1):
            for g in range(base, j+1):
                for output in range(j+1):
                    decision = 3*(g+output) > 3*base + 2*j
                    if 3*output > 2*j:
                        assert decision
                        tested += 1
                    elif 3*output < j and 3*(g-base) <= j:
                        assert not decision
                        tested += 1
    return tested


def scales():
    # 2(d+1)R <= (J*eps)^2 suffices. Check powers without floating point.
    checked = 0
    for e, t, m, r in product(range(1, 14), range(0, 9, 2), range(1, 8), range(1, 7)):
        eta, slack = F(1, 2**r), F(1, 2**e)
        head, n = 2**t, 4**m
        j = 2**(m + 1 + t//2 + e) + 4*n*eta/slack**2
        j = -(-j//1)
        assert (j*slack)**2 >= 2*n*(head + eta*j)
        checked += 1
    return checked


if __name__ == "__main__":
    print("Outcomes and families with one successful list", *cases())
    print("Restricted integer comparisons", comparisons())
    print("Tail inequalities", scales())
