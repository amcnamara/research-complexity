"""Exact checks for adaptive marginal sampling. Run with python3.13 -B."""
from fractions import Fraction as F
from itertools import product
from math import prod


def fixed(n, m, t):
    # Privacy one, m variable pairs plus a fixed spare.
    k = 2*m+1
    kappa = t/m
    u = (1-kappa**2)**n
    weights = {-1: F(1, 4), 0: F(1, 2), 1: F(1, 4)}
    law = {}
    groups = [0]*3
    target = [0]*3
    max_tv = 0
    for signs in product(weights, repeat=m):
        paired = [t*(1+s*side)/(2*m) for s in signs for side in (1, -1)]
        p = paired+[1-t]
        assert sum(p) == 1
        out = [0]*k
        branches = {1: F(1)}
        for _ in range(n):
            fresh = {}
            for h, mass in branches.items():
                # A binary reply selected by the complete earlier path.
                rows = [F(3+((i+h)*(2*h+1) % 5), 10) for i in range(k)]
                for probs in (rows, [1-x for x in rows]):
                    assert max(probs) <= F(5, 2)*min(probs)
                prob = sum(a*b for a, b in zip(rows, p))
                fresh[2*h] = mass*(1-prob)
                fresh[2*h+1] = mass*prob
            branches = fresh
        for h, mass in branches.items():
            out[(h*h+h+1) % k] += mass*F(2, 3)
            out[h % k] += mass*F(1, 3)
        assert sum(out) == 1
        law[signs] = out
        max_tv = max(max_tv, sum(abs(x-y) for x, y in zip(p, out))/2)
        prior = prod(weights[s] for s in signs)
        for i, prob in enumerate(paired):
            j = int(2*m*prob/t)
            groups[j] += prior*out[i]
            target[j] += prior*prob
    assert target == [0, t/2, t/2]
    assert all(abs(x-y) <= max_tv for x, y in zip(target, groups))
    a, b, c = groups
    assert u*b*b <= 4*a*c
    events = 0
    for j in range(m):
        for s, out in law.items():
            if s[j]:
                continue
            left = law[s[:j]+(-1,)+s[j+1:]]
            right = law[s[:j]+(1,)+s[j+1:]]
            for x, y, z in zip(left, out, right):
                assert u*y*y <= x*z
                events += 1
    return len(law), events


if __name__ == "__main__":
    results = [fixed(n, m, t) for n in (2, 4, 5) for m in (2, 3, 4)
               for t in (F(1), F(1, 2), F(1, 16))]
    print("laws and events", sum(x for x, _ in results), sum(y for _, y in results))
    assert 4*F(6, 100)*F(56, 100)/F(44, 100)**2 == F(84, 121)
    assert F(44, 81) == 4*F(1, 20)*F(11, 20)/F(9, 20)**2
    # A sampler seeing a raw observation can output that letter. Its
    # zero endpoint and positive midpoint violate (2) at any finite n.
    print("truncation and fixed-cap ratios verified")
