"""Finite checks for the regular lift, switches and cyclic remainder. Python 3.12+."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from random import Random


def balls(d, r):
    return [[v for v in range(1 << d) if (c ^ v).bit_count() <= r] for c in range(1 << d)]


def lift(base, copies, bijections):
    it = iter(bijections)
    slots = [set() for _ in range(len(base)*copies)]
    for c, ball in enumerate(base):
        for v in ball:
            images = next(it)
            assert sorted(images) == list(range(copies))
            for j, i in enumerate(images):
                slots[c*copies+j].add(v*copies+i)
    assert next(it, None) is None
    return slots


def rectangles(slots):
    owners = defaultdict(list)
    for j, rows in enumerate(slots):
        for pair in combinations(sorted(rows), 2):
            owners[pair].append(j)
    return {(i, j, u, v) for (u, v), js in owners.items() for i, j in combinations(js, 2)}


def mask_counts(slots):
    """The hit mask of each row support, using the union of its row hit masks."""
    out = [0]
    for u in range(len(slots)):
        hit = sum(1 << j for j, rows in enumerate(slots) if u in rows)
        out += [x | hit for x in out]
    return out


def all_lifts():
    """Exact uniform law on the twofold lifts of the four-center cube."""
    base = balls(2, 1)
    n, N, D = len(base), 2, len(base[0])
    H = n*N
    supports = range(1 << H)
    den = N**D
    numerators = []
    for a in supports:
        free = [N - ((a >> (N*v)) & ((1 << N)-1)).bit_count() for v in range(n)]
        numerators.append([prod(free[v] for v in ball) for ball in base])
    rate = 1 / max(F(a.bit_count()*sum(numerators[a]), H*n*den) for a in supports)
    assert rate == F(32, 3)
    # t_a = gamma |A|/H. Scale each term by unit^H.
    unit = H * rate.denominator
    scale = (4*unit)**H
    factors = [rate.numerator*a.bit_count() for a in supports]
    powers = [[(unit + factors[a])**k * unit**(H-k) for k in range(H+1)] for a in supports]
    hist = [[0]*(1 << H) for _ in supports]
    cycles = Counter()
    per_cycle = Counter()
    certified = positive = total_power = count = 0
    checked_changes = 0
    for maps in product(tuple(permutations(range(N))), repeat=n*D):
        slots = lift(base, N, maps)
        cycles_here = rectangles(slots)
        C = len(cycles_here)
        cycles[C] += 1
        for x, y, u, v in cycles_here:
            per_cycle[x//N, y//N, u//N, v//N] += 1
        count += 1
        potential = 0
        hits = mask_counts(slots)
        for a, hit in enumerate(hits):
            hist[a][((1 << H)-1) ^ hit] += 1
            potential += powers[a][H-hit.bit_count()]
        total_power += potential
        if potential * n**4 + C*scale <= 2*scale*n**4:
            certified += 1
            positive += C > 0
            assert potential <= 2*scale and C <= 2*n**4
        # Very small fibers can lack a partner. If one exists, test the
        # first switch and the two-slot bound simultaneously on all supports.
        if C:
            edge = min(cycles_here)
            new = change(slots, N, D, edge)
            if new is not None:
                assert rectangles(new) < cycles_here
                assert all(abs(x.bit_count()-y.bit_count()) <= 2
                           for x, y in zip(hits, mask_counts(new)))
                checked_changes += 1
    assert count == factorial(N)**(n*D)
    expected_cycles = rectangles(base)
    assert per_cycle == Counter({cycle: count for cycle in expected_cycles})
    assert total_power <= count*scale and 0 < positive <= certified
    assert sum(k*v for k, v in cycles.items()) == count*len(expected_cycles)

    strict = 0
    for a, counts in enumerate(hist):
        # Compare the unexpanded moment with both upper bounds in (5).
        moment = sum(cnt * powers[a][j.bit_count()] for j, cnt in enumerate(counts))
        p = numerators[a]
        rhs = prod((den*unit + factors[a]*num)**N for num in p)
        assert moment*den**H <= count*rhs
        assert rhs <= (2*den*unit)**H
        # The superset sum gives exact joint avoidance counts for each J.
        for i in range(H):
            for j in supports:
                if not j & (1 << i):
                    counts[j] += counts[j | (1 << i)]
        for j, joint in enumerate(counts):
            bound = count * prod(p[i//N] for i in range(H) if j & (1 << i))
            actual = joint * den**j.bit_count()
            assert actual <= bound
            if j.bit_count() <= 1:
                assert actual == bound
            strict += actual < bound
    assert strict and checked_changes
    print(f"Lift law: {count} outcomes, {len(supports)**2} joint tests, {strict} strict")
    print(f"Cycles: {dict(sorted(cycles.items()))}, {certified} certified, "
          f"{positive} with cycles, {checked_changes} tiny switches")

def change(slots, N, degree, target):
    x, _, y, _ = target
    owners = [set() for _ in slots]
    for i, rows in enumerate(slots):
        for u in rows:
            owners[u].add(i)
    blocked_rows = slots[x] | {u for w in slots[x] for j in owners[w] for u in slots[j]}
    blocked_slots = owners[y] | {j for i in owners[y] for v in slots[i] for j in owners[v]}
    assert max(len(blocked_slots), len(blocked_rows)) <= degree + degree**3
    candidates = []
    for a in range((x//N)*N, (x//N + 1)*N):
        b, = (v for v in slots[a] if v//N == y//N)
        if a not in blocked_slots and b not in blocked_rows:
            candidates.append((a, b))
    assert len(candidates) >= N - 2*(degree + degree**3)
    if not candidates:
        return None
    a, b = candidates[0]
    assert a != x and b != y and b not in slots[x] and y not in slots[a]
    new = slots.copy()
    new[a], new[x] = (slots[a] - {b}) | {y}, (slots[x] - {y}) | {b}
    assert len(new[a]) == len(new[x]) == degree
    return new

def cyclic(t, degree):
    offsets = [i + degree*i*i for i in range(degree)]
    assert offsets[-1] < degree**3 and 2*degree**3 <= t
    diffs = {(a-b) % t for a in offsets for b in offsets if a != b}
    assert len(diffs) == degree*(degree-1) and 0 not in diffs
    return [{(j+a) % t for a in offsets} for j in range(t)]


def regular(slots, degree):
    assert all(len(rows) == degree for rows in slots)
    assert Counter(u for rows in slots for u in rows) == Counter(
        {i: degree for i in range(len(slots))}
    )


def fibers(slots, base, N):
    for c, ball in enumerate(base):
        group = slots[c*N:(c+1)*N]
        assert all(sorted(u//N for u in slot) == ball for slot in group)
        assert len(set().union(*group)) == N * len(ball)


def finish(d, r, identity):
    base = balls(d, r)
    n, D = len(base), len(base[0])
    N = 2*(D+D**3) + 1
    rng = Random(76)
    maps = (range(N) if identity else rng.sample(range(N), N) for _ in range(n*D))
    slots = lift(base, N, maps)
    regular(slots, D)
    fibers(slots, base, N)
    old = rectangles(slots)
    start, steps = len(old), 0
    original = slots
    while old:
        target = min(old)
        updated = change(slots, N, D, target)
        assert updated is not None
        new = rectangles(updated)
        assert target not in new and new < old
        slots, old = updated, new
        steps += 1
    assert 0 < steps <= start
    assert sum(s != t for s, t in zip(slots, original)) <= 2*steps
    fibers(slots, base, N)
    H = n*N
    for rows in slots:
        assert all(0 < ((u//N) ^ (v//N)).bit_count() <= 2*r for u, v in combinations(rows, 2))
    for rem in range(n):
        t = 2*n**3 + rem
        h = H+t
        assert N == h//n - 2*n*n and h % n == rem
        family = slots + [{H+i for i in s} for s in cyclic(t, D)]
        regular(family, D)
        assert len(family) == len(set(map(frozenset, family))) == h
        assert not rectangles(family)
        pairs = {p for batch in family for p in combinations(sorted(batch), 2)}
        assert len(pairs) == h*comb(D, 2)
        assert all(v < H or u >= H for u, v in pairs)
    print(f"d={d}, D={D}, N={N}, identity={identity}, {start} cycles, "
          f"{steps} switches, {n} remainders")

def scale():
    """Take m=128, s=n and h>=n^8. Only use rational upper/lower bounds."""
    m, k = 128, 7
    d, r = m**3, m**2
    assert 2**k == m and r*r == d*m and d >= 64
    # n>=2^64, so z=2^-64 bounds 1/n and also 1/sqrt(h).
    z = F(1, 2**64)
    # Dividing N>=n^7-2n^2 and the forbidden-edge bound by n^7.
    assert 1 - 2*z**5 > 2*(z**6 + z**4)
    assert 3*z**4 < 1  # gamma*t/h <= 3/n^4, also m*t/h <= 1
    assert d >= 2*m  # n>=4^m>e^m
    # ln 2 < 0.7 by a partial exponential sum, and ln 2 > 1/2 since e<4.
    assert sum(F(7, 10)**i/factorial(i) for i in range(5)) > 2
    lower = 1 - (1+F(7, 10)*(3+z*z))/(m-1) - 4*z**4 - 3*z**5
    # ln h <= sqrt(h). Two ceilings and the table list cost at most
    # 2 sqrt(h) + 4 bits in total, using 1+h ln 3 <= 4h.
    assert 8*z < 1 and 2*z <= F(1, 2**31)**2
    upper = F(1, 2) + 4*z + F(2*k+1, m) + F(1, 2**31) + 2*z + 4*z*z
    assert lower > F(9755, 10000) and upper < F(6172, 10000)
    assert lower-upper > F(3583, 10000)
    print("m=128: Q_B/h > 0.9755, Q_P/h < 0.6172, gap/h > 0.3583")


if __name__ == "__main__":
    all_lifts()
    for dimension in (1, 2, 3, 4):
        finish(dimension, 1, dimension <= 2)
    scale()
