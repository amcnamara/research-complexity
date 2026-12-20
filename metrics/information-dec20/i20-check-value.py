"""Independent complete-list control. Exact integer units for list answers.
The small table has a separate schedule and reveal mass, as stated in the note.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm


def endpoints():
    checks = 0
    for n in (*range(16, 66), 128, 512):
        r = 1 << n
        k = r*r
        floor = 1024*n*r
        assert floor <= k//4
        for t in (1, floor-1, floor, floor+1, 2*floor-1, 2*floor, k//2):
            active = 2*max(t, floor)
            assert 0 < active <= k
            decoys = active//(4*floor)
            if decoys:
                assert t >= 2*floor
                mu = F(decoys*t, r)
                test = F(512*n*r, t)
                assert 0 < test <= 1
                assert test * F(t, 2*r) - mu*test**2 >= 128*n
            assert F(max(t, floor), 32*r) - F(t, 64*r) >= 16*n
            error = F(2*r, 2**(16*n)) + F(2*k, 2**(128*n))
            assert (r-1)*error < F(1, k)
            checks += 1
    print("tail endpoints", checks)


def lists():
    k = 5
    letters = range(k)
    words = tuple(product(letters, repeat=2))
    # List sizes 1,1,1,2,3. The reveal tag has mass 1/2.
    schedule = (1, 1, 1, 2, 3)
    all_lists = []
    repeated = 0
    for z, m in enumerate(schedule, start=1):
        denominator = m * len(words)**(m-1)
        likelihood = Counter()
        for x in words:
            for noise in product(words, repeat=m-1):
                for i in range(m):
                    obs = noise[:i] + (x,) + noise[i:]
                    likelihood[obs, x] += 1
        for obs in product(words, repeat=m):
            weights = {x: likelihood[obs, x] for x in set(obs)}
            assert weights == Counter(obs) and sum(weights.values()) == m
            if len(set(weights.values())) > 1:
                repeated += 1
            for j in letters:
                good = sum(w for x, w in weights.items() if j in x)
                assert good <= sum(x.count(j) for x in obs)
            all_lists.append((z, obs, denominator))
        # Every generated (observation, state) had a state in the list.
        assert sum(likelihood.values()) == m * len(words)**m
    assert repeated == 1800
    # For t=1 and 2, the active counts are 3 and 4. All b denominators
    # divide 2, and the active uncensored probabilities have units 1/24.
    scale = lcm(*(den for _, _, den in all_lists)) * 24 * k
    by_set = {}
    for mask in range(1, 1 << k):
        t = mask.bit_count()
        if t > 2:
            continue
        hits = {x: sum((mask >> j) & 1 for j in x) for x in words}
        active = max(2*t, 3)
        exceptional = {x for x, h in hits.items() if 4*abs(5*h-2*t) > active}
        totals = Counter()
        for z, obs, den in all_lists:
            first = next((x for x in obs if x in exceptional), None)
            if first is not None:
                answer = 12 * hits[first]
            elif z > active:
                answer = 0
            else:
                num = 5 * sum(hits[x] for x in obs) - 2*t*(len(obs)-1)
                assert (12*num) % active == 0
                answer = min(24, max(0, 12*num//active))
            assert 0 <= answer <= 24
            mass = scale // (k*den*24)
            for x in obs:  # Repeated positions contribute separately.
                totals[x] += mass*answer
        for x in words:
            g = F(totals[x], scale)
            b = F(hits[x], 2)
            tag = F(t, k) + b - g
            assert 0 <= tag <= 1
            assert (tag + g)/2 == (b + F(t, k))/2
            by_set[mask, x] = (tag + g)/2
    # Pad by two dummy letters, including events containing both.
    for mask in range(1 << (k+2)):
        small = mask % (1 << k)
        complement = small.bit_count() > 2
        test = small ^ ((1 << k)-1) if complement else small
        for x in words:
            mean = by_set.get((test, x), 0)
            if complement:
                mean = 1 - mean
            expected = F(small.bit_count(), 2*k) + F(sum((small>>j)&1 for j in x), 4)
            assert mean == expected
    # All padded output rows with denominator 4, concentrated or mixed.
    row_count = 0
    for draws in product(range(k+2), repeat=4):
        if tuple(sorted(draws)) != draws:
            continue
        row_count += 1
        q = [5*draws.count(i) for i in range(k+2)]
        merged = [q[0]+sum(q[k:])] + q[1:k]
        for x in words:
            b = [2+5*x.count(i) for i in letters]
            assert sum(b) == sum(q) == sum(merged) == 20
            assert sum(map(min, merged, b)) >= sum(map(min, q, b+[0, 0]))
    print("ordered lists", len(all_lists), "unequal multiplicities", repeated,
          "padded event-state tests", 128*len(words), "decoder rows", row_count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions on")
    endpoints()
    lists()
