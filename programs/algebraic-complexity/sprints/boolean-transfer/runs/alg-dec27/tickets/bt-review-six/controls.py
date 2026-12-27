"""Exact controls for the common slice, the two conditionings and thinning."""

from fractions import Fraction as Q
from itertools import combinations, product


def witness(n, edges, hn):
    """Use the signed weight on complete edge words, then sum on every face."""
    m = len(edges)
    d = (hn - 1) // 2
    weights = []
    for mask in range(1 << n):
        if 2 * mask.bit_count() > n:
            continue
        boundary = sum(1 << i for i, (a, b) in enumerate(edges)
                       if ((mask >> a) ^ (mask >> b)) & 1)
        assert n * boundary.bit_count() >= hn * mask.bit_count()
        assert not mask or boundary.bit_count() >= 3
        if 2 * mask.bit_count() < n and boundary.bit_count() <= d:
            weights.append((boundary, -1 if mask & 1 else 1))

    signed = []
    unshifted = 0
    for z in range(1 << m):
        # Direct parity disagreements at a single charged vertex and its peers.
        defect = 1
        for i, (a, b) in enumerate(edges):
            if z >> i & 1:
                defect ^= (1 << a) | (1 << b)
        assert defect.bit_count() % 2 == 1
        value = sum(sign * (-1)**((z & cut).bit_count()) for cut, sign in weights)
        signed.append(value)
        unshifted += value * defect.bit_count()
    # Intercept zero and slope -1 prove evaluation for every real shift.
    assert unshifted == 0 and sum(signed) == 1 << m

    minimum = [1 << m] * (m + 1)
    for fixed in range(1 << m):
        totals = {}
        for z, value in enumerate(signed):
            key = z & fixed
            totals[key] = totals.get(key, 0) + value
        k = fixed.bit_count()
        minimum[k] = min(minimum[k], min(totals.values()))
        assert len(totals) == 1 << k
    assert min(minimum[:d+1]) >= 0
    # Cube both sides of the claimed negative bound using integer arithmetic.
    for k in range(d+1, m+1):
        assert max(0, -minimum[k])**3 * (1 << (d+1)) <= 1 << (3*m)
    print("cut control", n, m, "d", d, "faces", 3**m,
          "minimum by width", [str(Q(t, 1 << m)) for t in minimum])


def conditioning():
    """Two separate ways to lose the binary point bound after a reveal."""
    n = 1 << 16
    m = 4
    # First and second raw bits in separate retained factors. Each knows one
    # bit. A half of the pool follows the first bit alone. Both bits are zero.
    pool = range(n // 4)
    assert all(x < n // 2 for x in pool)
    rho = Q(4, n)
    assert Q(1, len(pool)) == rho
    # All roles reveal the same prefix. One earlier address is already fixed.
    after_injection = Q(1, len(pool) - 1)
    assert after_injection > rho

    # Separate experiment, no injection. Four one-term factors, three constant.
    # On a set third bit of the first role, the unretained fourth factor
    # requires T+1 specific data bits to be zero. Its dummy still has cost one.
    budget = 4
    threshold = budget + 2*m
    spike = Q(1, 1 << (threshold+1))
    remaining = [1 - spike if x >> 13 & 1 else 1 for x in pool]
    after_cutoff = remaining[0] / sum(remaining)
    assert after_cutoff == rho / (1 - spike/2) > rho
    print("point mass", rho, "injection", after_injection, "cutoff", after_cutoff)


def thinning():
    """One retained block with four light hits. Recompute repeats at every mask."""
    loads = [(1, 15, 0, 0, 0, 0), (1, 15, 0, 0, 0, 0),
             (1, 0, 5, 5, 5, 0), (1, 1, 1, 1, 1, 11)]
    assert all(sum(row) == 16 and row[0] == 1 for row in loads)
    bias_cost = (1, 0, 1, 0)  # two fixed signs and two unbiased ones
    theta = Q(1, 16)
    p = theta/4
    law = []
    for keep in product((0, 1), repeat=6):
        prob = p**sum(keep) * (1-p)**(6-sum(keep))
        free = [i for i, row in enumerate(loads)
                if keep[0] and sum(a*b for a, b in zip(keep, row)) <= 2]
        law.append((prob, free))
    assert sum(prob for prob, _ in law) == 1
    worst = 1
    changed = 0
    # All possible (label-dependent) equivalence relations on these hits,
    # enumerated with repetitions through block names.
    partitions = set()
    for blocks in product(range(4), repeat=4):
        rep = tuple(blocks.index(x) for x in blocks)
        if rep in partitions:
            continue
        partitions.add(rep)
        pairs = [(a, b) for b, a in enumerate(rep) if a != b]
        cost = sum(bias_cost) + 2*len(pairs)
        average = 0
        for prob, free in law:
            repeats = len(free) - len({rep[i] for i in free})
            anchored = sum(a in free and b in free for a, b in pairs)
            assert repeats >= anchored
            changed += repeats > anchored
            average += prob * (sum(bias_cost[i] for i in free) + 2*repeats)
        assert average >= theta/8 * cost
        worst = min(worst, average/cost)
    assert changed > 0 and len(partitions) == 15
    print("thinning", len(law), "masks", len(partitions), "partitions",
          "anchor changes", changed, "minimum fraction", worst, "bound", theta/8)


if __name__ == "__main__":
    witness(4, list(combinations(range(4), 2)), 8)
    witness(6, list(product(range(3), range(3, 6))), 10)
    conditioning()
    thinning()
