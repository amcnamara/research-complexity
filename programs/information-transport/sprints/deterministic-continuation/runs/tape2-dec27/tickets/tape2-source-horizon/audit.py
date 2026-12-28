"""Small structural tests and exact integer checks for the SOURCE horizon.

No input to a reader is decided here. All examples are finite graphs or
arithmetic checks of sufficient conditions on the parameters.
"""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb


def lifts():
    """Every pattern of binary shifts on the nine edges of K3,3."""
    names = tuple(product(range(3), repeat=2))
    counts = Counter()
    for bits in product(range(2), repeat=9):
        edges = [((x, i), (y, i + s))
                 for (x, y), s in zip(names, bits) for i in range(2)]
        for side in range(2):
            adj = defaultdict(list)
            for pair in edges:
                adj[pair[1 - side]].append(pair[side])
            sites = sorted({pair[side] for pair in edges})
            for k in range(2, min(4, len(sites)) + 1):
                for chosen in combinations(sites, k):
                    z = Counter(x for x, _ in chosen)
                    charges = Counter()
                    large = Counter()
                    passes = set()
                    for (y, j), nbrs in sorted(adj.items()):
                        used = [x for x in nbrs if x in chosen]
                        if len(used) < 2:
                            continue
                        # Vary the witnessing pair, including at a full star.
                        u, v = list(combinations(used, 2))[j % comb(len(used), 2)]
                        assert u[0] != v[0]
                        x, w = sorted((u[0], v[0]), key=lambda a: (z[a], a))
                        if z[x] != z[w]:
                            counts["unequal"] += 1
                        charges[y, x] += 1
                        large[y, w] += 1
                        assert charges[y, x] <= z[x]
                        passes.add((y, x, w))
                    budget = 0
                    for i in range(1, max(z.values()) + 1):
                        active = {x for x in z if z[x] >= i}
                        ok = {y for y, x, w in passes if {x, w} <= active}
                        budget += sum(x in active and y in ok for x, y in names)
                    assert charges.total() <= budget
                    counts["tests"] += 1
                    counts["witnesses"] += charges.total()
                    if any(number > max(z[x] for yy, x, ww in passes
                                        if (yy, ww) == (y, w))
                           for (y, w), number in large.items()):
                        counts["larger_charge_fails"] += 1
    assert counts["unequal"] and counts["larger_charge_fails"]
    print("two neighbors", dict(counts))


def rounds():
    """Encode K4,4 in K5,5 with intervals [0,1/4), [1/4,1/2), [1/2,1)."""
    host = set(range(10))
    target = tuple(range(1, 9))
    neighbors = {x: {y for y in host if (y < 5) != (x < 5)} for x in host}
    samples = seeds = max_round = 0
    for ts in product(range(4), repeat=8):
        time = dict(zip(target, ts))
        initial = {x for x in target if time[x] == 0}
        rest = []
        for start in (1, 2):
            prior = {x for x in target if time[x] < start}
            bucket = {x for x in target if start <= time[x] < 2 * start}
            extra = {x for x in bucket if len(prior & neighbors[x]) < 2}
            initial.update(extra)
            rest.append(bucket - extra)
        known = initial.copy()
        code = []
        for arrived in rest:
            cand = sorted(x for x in host - known if len(known & neighbors[x]) >= 2)
            code.append([cand.index(x) for x in sorted(arrived)])
            known |= arrived
        decoded = initial.copy()
        for idx in code:
            cand = sorted(x for x in host - decoded if len(decoded & neighbors[x]) >= 2)
            decoded.update(cand[i] for i in idx)
        assert decoded == set(target)
        samples += 1
        seeds += len(initial)
        max_round = max(max_round, *(map(len, rest)))
    # Probability of 0 or 1 earlier neighbor among four at the two cutoffs.
    assert seeds == samples * 8 * (256 + 81 + 108 + 2 * (16 + 64)) // 1024
    print("rounds", samples, "total seeds", seeds, "largest round", max_round)


def rotation():
    """Two unequal-alphabet lifts. Recompute the inverse by left prefixes."""
    k, copies = 4, 8
    left = list(product(range(k), range(3), range(2)))
    right = list(product(range(k), range(5), range(4)))
    edge = {(t, x): n for n, (t, x) in enumerate(product(range(k), left))}

    def shift(u, v, prefix):
        return (u + 3 * v + u * v + (prefix + 1) * (v + 1)) % 2

    def image(t, x):
        u, a, b = x
        v = (u + t) % k
        return v, a + shift(u, v, -1), b + shift(u, v, a)

    def inverse(t, z):
        v, c, d = z
        u = (v - t) % k
        a = c - shift(u, v, -1)
        b = d - shift(u, v, a)
        if 0 <= a < 3 and 0 <= b < 2:
            return u, a, b
        return None

    rows = list(product(range(k), left, range(copies)))
    maps = [{e: (n // copies ** j) % copies for e, n in edge.items()}
            for j in range(3)]
    # Any pair separated by a digit, but the last digit is indispensable here.
    tests = 0
    for e, f in combinations(edge, 2):
        assert any(h[e] != h[f] for h in maps)
        tests += 1
    assert any(all(h[e] == h[f] for h in maps[:-1])
               for e, f in combinations(edge, 2))
    missed = 0
    for d in [dict.fromkeys(edge, 0)] + maps:
        sweeps = []
        for is_right in (False, True):
            seen = []
            for t in range(k):
                for outer in (0, 1):
                    for z in right if is_right else left:
                        if (int(z[0] < t) if is_right else 0) != outer:
                            continue
                        x = inverse(t, z) if is_right else z
                        if x is None:
                            missed += 1
                            continue
                        if is_right:
                            assert image(t, x) == z
                        delta = d[t, x]
                        for inner in (0, 1):
                            for j in range(copies):
                                if int(j < delta) == inner:
                                    seen.append((t, x, (j - delta) % copies))
            assert seen == rows
            sweeps.append(seen)
        membership = Counter((t, x, (i + d[t, x]) % copies)
                             for t, x, i in sweeps[1])
        assert len(membership) == len(rows) and max(membership.values()) == 1
    assert missed == (len(right) - len(left)) * k * 4
    print("sweeps", len(rows), "rows per side per map,", tests, "pairs,", missed, "holes")


def ceil_log2(x):
    return (x - 1).bit_length()


def root3(x):
    lo, hi = 1, x + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** 3 > x:
            hi = mid
        else:
            lo = mid
    return lo


def integer_checks(l, q):
    """Use bit lengths even for huge q. All powers here have short exponents."""
    assert q.bit_length() == l + 1
    v = 9 * q // 16
    h1, h2 = 5 * q // (2 * l), 5 * q // (512 * l)
    m = l // 2
    h, f = 7 * q // (5 * m), 9 * m // 10
    b = (ceil_log2(((1 << 28) * q + l - 1) // l) + 1) // 2
    assert l * (1 << (2 * b - 2)) < (1 << 28) * q <= l * (1 << (2 * b))
    length = h1 * 2 * l + h2 * 257 * l + h * (l + m)
    assert 100 * length < 1172 * q
    # Phase two: rank cannot avoid floor, and the degree tail gives (5).
    assert q + (4 * l - 240 * l) * h2 + 2 * v + 2 * h2 < 0
    assert (240 * l + 1) ** 2 * 3 < 2 ** (2 * l)
    first = 19 * l // 20
    assert 40 * (2 * ceil_log2(first + 1) + 2) + l < 40 * (l - first)
    assert h2 * (2 * q + (1 << (262 * l))) < q ** 270
    # Phase three: bound the per-vertex description and the reset losses.
    span = root3(q)
    runs = (h + span - 1) // span
    overhead = (span * ceil_log2(f + 1) + 2 ** f * (l + m + 2 + ceil_log2(f))
                + 300 * l)
    assert overhead * 160 < m * (1 << b)
    assert 2048 * 160 * q < m * (1 << (2 * b))
    assert 20 * (2 * ceil_log2(f + 1) + 2) + m < 20 * (m - f)
    assert 12 * (runs * ceil_log2(q) + 3 * h + 2 * v) + q <= 12 * f * (h - h // 32)
    assert 5 * f * h <= 7 * q
    # Description fits the first chunk. Field names, maps and radii.
    assert v + 300 * l + ceil_log2(16 * q * (h1 + h2 + h + 32)) < q
    assert length + 2 * q < 14 * q
    assert 32 * (q - q // 2) - 1 > length + 2 * q
    assert q // 2 + v - 1 + q - 12 * ceil_log2(q) > 2 * q + 18 + 6
    # Traversal and window ratios after taking eighth powers.
    s = 1 << (((q * l).bit_length() - 1) // 4)
    g = 1 << ((l.bit_length() - 1) // 8)
    p = 64 << b
    assert (g + 1) ** 8 * q ** 2 * l <= (4 * s) ** 8
    assert ((g + 1) * p * s) ** 8 * l <= (1 << 192) * q ** 6


if __name__ == "__main__":
    lifts()
    rounds()
    rotation()
    tests = 0
    # Negative control: the asymptotic tail comparison already loses
    # with e replaced by 2 at l=512, m=256, f=230.
    assert (2 * 231 ** 2) ** 20 > (1 << (20 * (256 - 230) - 256))
    for logq in (1023, 1024, 1025, 1537, 2048, 3071, 4096):
        for q0 in (1 << logq, 3 << (logq - 1), (2 << logq) - 1):
            integer_checks(logq, q0)
            tests += 1
    print("integer parameter cases", tests)
