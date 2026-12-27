"""Compare the pinned test with a permanently rejected label and a probe control."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import factorial, prod


def laws(weights, required, keep):
    # Enumerate the 330 unordered histograms of the four extensions.
    # Exchangeability gives the law for any prescribed member location.
    scale = sum(weights)
    p = [Q(a, scale) for a in weights]
    total = member = outside = Q()
    for hits in combinations_with_replacement(range(8), 4):
        count = Counter(hits)
        multiplicity = factorial(4) // prod(factorial(v) for v in count.values())
        mass = multiplicity * prod(p[i] for i in hits)
        total += mass
        for i, copies in count.items():
            if copies >= required[i]:
                member += mass * Q(copies, 4)
                outside += mass * p[i]
    assert total == 1
    return keep*member, keep*outside


def shared_projection_probe():
    # On a rank-one error the functional misses the discrepancy half the time.
    # Otherwise the discrepancy and normal give independent bits at each probe.
    passes = Counter()
    for killed, h, e in product(range(2), range(8), range(8)):
        if killed or e in (0, h):
            passes[h] += 1
    assert passes == Counter({0: 9, **{h: 10 for h in range(1, 8)}})
    # Even a different retention probability for each value of h cannot help
    # this test once true acceptance is at least two thirds.
    assert Q(min(passes.values()), 16)*Q(2, 3) > Q(1, 3)
    print("Shared functional probe, rank-one pass rates by normal:", dict(passes), "/ 16")


def dot(x, y):
    return (x & y).bit_count() % 2


def apply(columns, z):
    out = 0
    for j, col in enumerate(columns):
        if (z >> j) & 1:
            out ^= col
    return out


def geometry():
    # Keep the sender map, actual proposal and projection, without first
    # translating to zero. Check zero outputs and all dependent projections.
    checked = degenerate = 0
    for n, m in ((1, 0), (1, 2), (2, 1), (2, 2), (3, 1)):
        points = range(1 << n)
        values = range(1 << m)
        for normal in range(1, 1 << n):
            h = [x for x in points if not dot(normal, x)]
            hp = range(4)
            buckets = {}
            for a in product(hp, repeat=n):
                key = tuple(apply(a, z) for z in h)
                buckets.setdefault(key, set()).add(a)
            assert len(buckets) == 4**(n-1)
            assert all(len(v) == 4 for v in buckets.values())
            maps = list(product(values, repeat=n))
            proposals = {tuple(apply(a, z) for z in h) for a in maps}
            assert len(proposals) == (1 << m)**(n-1)
            for sender, w in product(maps, proposals):
                diff = {apply(sender, z) ^ b for z, b in zip(h, w)}
                present = 0
                for a, b in product(values, repeat=2):
                    pi = [2*dot(a, x)+dot(b, x) for x in values]
                    projected = tuple(pi[x] for x in sender)
                    proposed = buckets[tuple(pi[y] for y in w)]
                    present += projected in proposed
                    checked += 1
                    degenerate += len(set(pi)) < 4
                assert Q(present, len(values)**2) == Q(1, len(diff)**2)
    print("Projection instances and dependent pairs:", checked, degenerate)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    shared_projection_probe()
    geometry()
    pinned = laws([5]*5+[13]*3, [1]*5+[2]*3, Q(31, 32))
    blank = laws([24]*4+[25]*3+[85], [1]*7+[5], Q(1))
    for name, (p, q) in (("pinned", pinned), ("blank", blank)):
        false = (p+3*q)/4
        assert q < p and p > Q(2, 3) and false < Q(1, 3)
        for h, v in product(range(2), repeat=2):
            assert h*v*(1-p) < Q(1, 3) and h*v*false < Q(1, 3)
        print(name, "true, outsider, worst false:", p, q, false)
    p, q = blank
    assert p == Q(171, 256)
    probs = [Q(24, 256)]*4 + [Q(25, 256)]*3
    assert q == sum(x*(1-(1-x)**4) for x in probs)
    # Three inclusion-exclusion terms use at most four labels including
    # the sent one. The loss of the last term fits inside the margin.
    capped = sum(x*(4*x-6*x*x+4*x**3) for x in probs)
    assert q < capped and (p+3*capped)/4 < Q(1, 3)
    print("Blank with four-wise independence, false upper bound:", (p+3*capped)/4)
