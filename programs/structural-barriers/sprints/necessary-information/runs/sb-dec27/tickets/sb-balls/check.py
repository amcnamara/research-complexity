"""Exact small cubes and rational finite bounds. Run python3 -B check.py."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial


def union(masks):
    out = 0
    for m in masks:
        out |= m
    return out


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def balls(d, r):
    vertices = range(1 << d)
    return [sum(1 << v for v in vertices if (u ^ v).bit_count() <= r) for u in vertices]


def four_rows():
    """All four-by-four incidence matrices and an exact common decoder."""
    h = 4
    rows = range(h)
    full = 15
    single = [1 << u for u in rows]
    pairs = single + [(1 << u) | (1 << v) for u, v in combinations(rows, 2)]
    batch = single + balls(2, 1)
    assert all(any(s & b == s for b in batch) for s in pairs)
    # Column i contains its allowed rows. Any supplier partition has a
    # cell containing at least two permutations, since 4! > 2^4.
    perms = [sum(1 << (h*i + u) for u, i in enumerate(w)) for w in permutations(rows)]
    minimum = [h, h, h]
    two = 0
    for matrix in range(1 << (h*h)):
        count = sum(matrix & p == p for p in perms)
        if not count:
            continue
        cols = [(matrix >> (h*i)) & full for i in rows]
        # Permanent upper bound to the 12th power clears every root.
        upper = 1
        for col in cols:
            m = col.bit_count()
            upper *= factorial(m)**(12//m)
        assert count**12 <= upper
        if count < 2:
            continue
        two += 1
        assert upper * (2**h)**12 >= factorial(h)**12
        for j, family in enumerate([single, pairs, batch]):
            cap = max(sum(bool(s & col) for col in cols) for s in family)
            minimum[j] = min(minimum[j], cap)
    assert minimum == [2, 3, 4]

    # Four boxes for words missing a letter. Twelve more fix the first
    # two entries and allow either remaining letter in each of the last two.
    boxes = [(full ^ (1 << i),)*4 for i in rows]
    for a, b in permutations(single, 2):
        other = full ^ a ^ b
        boxes.append((a, b, other, other))
    assert len(boxes) == 2**h
    used, cases = set(), 0
    for w in product(rows, repeat=h):
        name = next(j for j, box in enumerate(boxes)
                    if all(box[u] & (1 << w[u]) for u in rows))
        used.add(name)
        for s in pairs:
            required = union(boxes[name][u] for u in members(s))
            assert required.bit_count() <= 3
            hole = (full ^ required) & -(full ^ required)
            for table in range(2**h):
                completed = table ^ (hole if table.bit_count() % 2 else 0)
                report = completed & 7
                decoded = report | ((report.bit_count() % 2) << 3)
                assert all(((decoded ^ table) >> w[u]) & 1 == 0 for u in members(s))
                cases += 1
    assert len(used) == 16 and cases == 40960
    print(f"4 rows: {two} matrices allowing at least two permutations, "
          f"minimum caps {minimum}, {cases} exact pair code checks")


def growth(d, r):
    """(1+sqrt(2/d))^r = (a+b sqrt(2d))/den."""
    a, b, den = 1, 0, 1
    for _ in range(r):
        a, b, den = d*a + 2*d*b, a + d*b, den*d
    return a, b, den


def at_least(d, multiplier, left, right):
    """Check left >= multiplier * right with nonnegative left."""
    assert left >= 0
    if right <= 0:
        return True
    a, b, den = multiplier
    gap = den * left - a * right
    return gap >= 0 and gap**2 >= 2*d*(b*right)**2


def neighborhood_counts(d, r):
    h = 1 << d
    full = (1 << h) - 1
    requests = balls(d, r)
    near = [0]*(full+1)
    rate = growth(d, r)
    for mask in range(1, full+1):
        bit = mask & -mask
        reached = near[mask ^ bit] | requests[bit.bit_length()-1]
        near[mask] = reached
        direct = sum(1 << u for u, s in enumerate(requests) if s & mask)
        assert reached == direct
        m, n = mask.bit_count(), reached.bit_count()
        if r == 1:
            assert n >= m and d*((n-m)*h)**2 >= 2*(m*(h-m))**2
        assert at_least(d, rate, n*(h-m), m*(h-n))
    return near


def deletion(d, r, near):
    """Check the center sum (8) after every deletion with ball labels."""
    h = 1 << d
    full = (1 << h) - 1
    requests = balls(d, r)
    rate = growth(d, r)
    tests = broken = 0
    for radius in range(d+1):
        labels = balls(d, radius)
        t = labels[0].bit_count()
        assert all(union(labels[v] for v in members(s)) == target
                   for s, target in zip(requests, balls(d, radius+r)))
        for z in range(full+1):
            # The label centered at v initially occurs throughout labels[v].
            supports = [s & ~z for s in labels]
            cap = max(s.bit_count() for s in supports)
            total = (h-z.bit_count())*t
            assert sum(s.bit_count() for s in supports) == total
            hits = [union(labels[u] for u in members(s & ~z)).bit_count() for s in requests]
            mass = sum(hits)
            assert mass == sum(near[a].bit_count() for a in supports)
            assert at_least(d, rate, mass*(h-cap), h*total - cap*mass)
            partial = sum(hits[v] for v in members(full ^ z))
            if not at_least(d, rate, partial*(h-cap), h*total - cap*partial):
                broken += 1
            tests += 1
    return tests, broken

def pair_test(d, r):
    h = 1 << d
    req = balls(d, r)
    blocks = [sum(1 << i for i in range(j, min(d, j+2*r))) for j in range(0, d, 2*r)]
    counts = [[0]*h for _ in blocks]
    masks = [[sum(1 << j for j in coords) for coords in combinations(range(d), k)]
             for k in range(1, d+1)]
    paths, legal = [], 0
    for u, v in product(range(h), repeat=2):
        both = (1 << u) | (1 << v)
        ok = (u ^ v).bit_count() <= 2*r
        assert ok == any(both & s == both for s in req)
        if ok:
            legal += 1
            for k, projections in enumerate(masks, 1):
                diff = sum((u & m) != (v & m) for m in projections)
                assert d*diff <= 2*r*k*len(projections)
        w = u
        for j, block in enumerate(blocks):
            nxt = (w & ~block) | (v & block)
            assert (nxt ^ w).bit_count() <= 2*r
            counts[j][nxt] += 1
            paths.append((w, nxt))
            w = nxt
        assert w == v
    assert all(row == [h]*h for row in counts)
    if d <= 3:
        for a in range(1 << h):
            m = a.bit_count()
            gains = sum((a >> u) & 1 == 0 and (a >> v) & 1 == 1 for u, v in paths)
            assert gains >= m*(h-m)
    return h*h, legal


def scale():
    """Certified numerical interval using rational slack, without making the cube."""
    d, r = 4096, 64
    h = 1 << d
    assert r*r == d
    a, b, den = growth(d, r)
    assert a >= 4*den or 2*d*b*b >= (4*den-a)**2
    # ln(2) < 0.6932 by a truncated exponential series.
    log2_cap = F(6932, 10000)
    assert sum(log2_cap**i / factorial(i) for i in range(7)) > 2
    error = F(2*(1+d), h)
    ball_low = 1 - log2_cap/3 - 4*error
    assert ball_low > F(7689, 10000)

    # Length of the two separated tails and the one-decoder overhead.
    cut = (d - 2*r - 1)//2
    assert d - 2*cut > 2*r
    volume = term = 1
    for j in range(cut):
        term = term * (d-j) // (j+1)
        volume += term
    s = min(volume, h//16)
    overhead = d+2  # 1+h ln(3) <= 4h
    ball_high = F(h-s+overhead, h)
    assert ball_high < F(979, 1000)

    steps = (d+2*r-1)//(2*r)
    pair_low = F(1, 2) + F(1, 4*steps+2) - 2*error
    assert pair_low > F(5076, 10000)
    # Verify (10) with its actual box parameters. The p and tail bounds
    # use ln h < d. The extra unit covers the ceiling of the union cap.
    p = F(5001, 10000)
    assert F(1, 2) + F(4*d, h) <= p
    assert 8*d <= h and 2*h*d < h**4
    at = F(7, 10)
    assert (1-p)*sum(at**i / factorial(i) for i in range(6)) > 1
    tail = F(1, 10000)
    assert F(2*d, h) <= tail**2
    k = 6
    assert 2**k * r == d
    eta, freq = F(2*r*k, d), F(1, 2**k)
    pair_high = p + eta*at + 2*at*freq*(1+eta) + tail + F(overhead+1, h)
    assert pair_high < F(658, 1000)
    assert ball_low - pair_high > F(11, 100)
    print("d=4096, r=64: 0.7689 < Q_B/h < 0.979, 0.5076 < Q_P/h < 0.658")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions for this replay")
    four_rows()
    supports = deletions = dropped = endpoints = cooccurring = 0
    for d in range(1, 6):
        for r in range(1, d+1):
            total, valid = pair_test(d, r)
            endpoints += total
            cooccurring += valid
            if d <= 4:
                near = neighborhood_counts(d, r)
                supports += len(near)-1
            if d == 3:
                cases, broken = deletion(d, r, near)
                deletions += cases
                dropped += broken
    assert dropped > 0
    print(f"Expansion: {supports} nonempty support and radius cases")
    print(f"Deletion: {deletions} cases, {dropped} fail if centers are dropped")
    print(f"Paths: {endpoints} endpoint and radius cases, {cooccurring} legal")
    scale()


if __name__ == "__main__":
    main()
