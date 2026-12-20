"""Exact finite checks for i20-timing-design. Standard library only."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random


def subsets(mask):
    yield mask
    item = mask
    while item:
        item = (item - 1) & mask
        yield item


def upper_events(n):
    size = 2**n
    return [
        tuple(i for i in range(size) if event >> i & 1)
        for event in range(2**size)
        if all(not (event >> i & 1) or (event >> (i | (1 << j)) & 1)
               for i in range(size) for j in range(n))
    ]


def subspread(n, weights, q):
    return all(sum(weights[j] for j in range(2**n) if j & i == i)
               <= q**i.bit_count() for i in range(2**n))


def check_thinning():
    # Allocate random subprobabilities subject to every spread constraint.
    rng = Random(134)
    n = 4
    events = upper_events(n)
    assert len(events) == 168
    checked = 0
    for q in [Q(1, 4), Q(2, 5), Q(2, 3)]:
        for t in [Q(1, 5), Q(1, 2), Q(4, 5)]:
            p = t*q / (1-t+t*q)
            target = [p**j.bit_count() * (1-p)**(n-j.bit_count()) for j in range(2**n)]
            for _ in range(12):
                slots = [q**i.bit_count() for i in range(2**n)]
                order = list(range(1, 2**n))
                rng.shuffle(order)
                mass = [Q(0)] * 2**n
                thin = [Q(0)] * 2**n
                for j in order:
                    part = min(slots[i] for i in subsets(j)) * Q(rng.randint(0, 3), 3)
                    mass[j] = part
                    for i in subsets(j):
                        slots[i] -= part
                        thin[i] += part * t**i.bit_count() * (1-t)**(j^i).bit_count()
                assert subspread(n, mass, q)
                assert sum(mass) == sum(thin)
                for event in events:
                    assert sum(thin[i] for i in event) <= sum(target[i] for i in event)
                    checked += 1
    # Before thinning, even the uniform singleton fails on the nonempty event.
    singles = [Q(int(j.bit_count() == 1), n) for j in range(2**n)]
    assert subspread(n, singles, Q(1, n))
    assert sum(singles[1:]) > 1-(1-Q(1, n))**n
    return checked


def noisy_cube():
    # Exact one-half correlation on every pair of subsets of the 3-cube.
    d = 3
    n = 2**d
    groups = [tuple(i for i in range(n) if mask >> i & 1) for mask in range(2**n)]
    for a in groups:
        weights = [sum(3**(d-(i^j).bit_count()) for i in a) for j in range(n)]
        for b in groups:
            assert sum(weights[j] for j in b)*n**3 >= (len(a)*len(b))**2*4**d
    # A small exact noisy-column test with a genuine fractional sublaw.
    d = 8
    n = 2**d
    q = Q(1, 4)
    accepted = 0
    for x, y in combinations(range(n), 2):
        pat = [((x >> j) & 1) + 2*((y >> j) & 1) for j in range(d)]
        # Retain row j with the conditional probability of H_j=1.
        sub = [Q(0)]*4
        for v in pat:
            w = Q(3**v.bit_count(), 3**v.bit_count() + 3**(2-v.bit_count()))
            sub[3^v] += w/d
        if sum(sub) >= Q(1, 3) and subspread(2, sub, q):
            assert x.bit_count() > 0 and y.bit_count() > 0
            accepted += 1
    assert 0 < accepted < n*(n-1)//2
    return len(groups)**2, accepted


def fair_erasure():
    # Exact dilution and augmentation to one half for rational gaps.
    for j in range(2, 11):
        for k in range(1, j):
            density, q = Q(j, 10), Q(k, 10)
            t = (density-q)/4
            p = t*q/(1-t+t*q)
            assert p < t*density < Q(1, 2)
            r = (Q(1, 2)-p)/(1-p)
            assert r + (1-r)*p == Q(1, 2) < r + (1-r)*t*density


if __name__ == "__main__":
    fair_erasure()
    print("Upper-event inequalities:", check_thinning())
    print("Cube event pairs and accepted fractional row tests:", noisy_cube())
