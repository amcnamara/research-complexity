"""Finite checks for dyadic sampling and two-scale exit partitions."""
from fractions import Fraction as Q
from itertools import accumulate, product
from random import Random


def ramp(p, a):
    return min(a, max(0, p - a))


def sampler():
    trials = 0
    for m in [1, 3, 16, 49, 127, 1024]:
        a0 = Q(1, 10_000 * m)
        scales = []
        a = a0
        while a < 1:
            scales.append(a)
            a *= 2
        for p in ([Q(i, 120) for i in range(121)] +
                  [a * r for r in [Q(99, 100), 1, Q(101, 100)] for a in scales if a*r <= 1]):
            for e in (Q(1, 2), Q(1, 10**13)):
                affected, errors, ideal = 0, 0, 0
                for j, a in enumerate(scales):
                    mass = ramp(p, a)
                    ideal += (2**j) * mass / a / (10_000 * m)
                    bad = max(abs(ramp(p + sign*a*e, a)-mass) for sign in [-1, 1])
                    if bad:
                        affected += a
                    errors += bad
                    trials += 1
                assert ideal == max(0, p-a0)
                assert affected <= 4*p and errors <= 4*p*e
    return trials


def partitions():
    # Four base-four digits, two per coarse digit. End with unused padded ranks.
    rng = Random(999)
    gaps, heavy, boundaries, same_prefix = 0, 0, 0, 0
    for rep in range(120):
        m = 256-rep
        weights = [rng.choice([0, 0, 0, 1, 2, 5]) for _ in range(m)] + [0]*(256-m)
        weights[rng.randrange(m)] += 50
        if rep % 3 == 0:
            weights = [x if i % 7 == rep % 7 else 0 for i, x in enumerate(weights)]
        # Wide thresholds to force both routes on tiny trees.
        limit = sum(weights)//20
        coarse_cap = 4*limit
        kept = {0: {0}}
        for d in range(1, 5):
            width = 4**(4-d)
            kept[d] = {i for i in range(4**d) if i//4 in kept[d-1]
                       and sum(weights[i*width:(i+1)*width]) > limit}
        reconstructed = [0]*256
        landing = [None]*256
        for d in [0, 2, 4]:
            for u in kept[d]:
                if d == 4:
                    reconstructed[u] += weights[u]
                    landing[u] = u
                    continue
                size = 4**(4-d)
                # Build the local message with parent slot and digit.
                current = [u]
                serial = []
                for t in (1, 2):
                    labels = [(j, x) for j, v in enumerate(current) for x in range(4)
                              if v*4+x in kept[d+t]]
                    serial.append(labels)
                    current = [current[j]*4+x for j, x in labels]
                # Users recover only suffixes, without u.
                levels = [[0]]
                for labels in serial:
                    levels.append([levels[-1][j]*4+x for j, x in labels])
                assert levels[-1] == [v-u*16 for v in current]
                bins = {}
                for i in range(16):
                    if i in levels[-1]:
                        continue
                    if i//4 in levels[1]:
                        code = (2, i)
                    else:
                        code = (1, i//4)
                    assert (u*16+i) not in kept[d+2]
                    bins[i] = code
                total = sum(weights[u*size+x] for x in range(size)
                            if x*16//size in bins)
                is_heavy = total > coarse_cap
                heavy += int(is_heavy)
                if not is_heavy:
                    bins = {i: sum(v < i for v in levels[-1]) for i in bins}
                if d == 2 and len(kept[2]) > 1:
                    same_prefix += 1
                for v in set(bins.values()):
                    part = [u*size+x for x in range(size) if bins.get(x*16//size) == v]
                    assert part == list(range(part[0], part[-1]+1))
                    p = sum(weights[i] for i in part)
                    assert p <= (limit if is_heavy else coarse_cap)
                    reconstructed[part[0]] += p
                    for i in part:
                        assert landing[i] is None
                        landing[i] = part[0]
                    gaps += 1
        assert None not in landing
        assert sum(weights) == sum(reconstructed)
        for old, new in zip(accumulate(weights), accumulate(reconstructed)):
            assert 0 <= new-old <= coarse_cap
            boundaries += 1
    assert heavy and same_prefix
    return gaps, heavy, boundaries, same_prefix


def signs():
    for n in range(1, 9):
        # Conditional mean response given the public signs, divided by lambda.
        gram = [[0]*n for _ in range(n)]
        for x in product([-1, 1], repeat=n):
            for i in range(n):
                for j in range(n):
                    gram[i][j] += x[i]*x[j]
        assert gram == [[2**n * (i == j) for j in range(n)] for i in range(n)]


def partial():
    checks = 0
    for s in range(1, 7):
        for lo in range(2**s):
            for hi in range(lo+1, 2**s+1):
                for end in range(lo, hi):
                    digits = []
                    for bit in reversed(range(s)):
                        if end & (1 << bit):
                            start = (end >> (bit+1)) << (bit+1)
                            digits += [i for i in range(start, start+(1 << bit))
                                       if lo <= i < hi]
                    assert digits == list(range(lo, end))
                    checks += 1
    return checks


if __name__ == "__main__":
    print("partial run covers", partial())
    print("ramp checks", sampler())
    print("groups, heavy, cuts, multiple same-level prefixes", partitions())
    signs()
    print("sign alphabets 1..8")
