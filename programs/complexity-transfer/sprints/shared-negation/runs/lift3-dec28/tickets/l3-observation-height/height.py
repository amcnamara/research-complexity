"""Finite tests for observation height. Run with Python 3 from any directory."""

from itertools import combinations, permutations, product


def subsets(mask):
    sub = mask
    while True:
        yield sub
        if sub == 0:
            break
        sub = (sub - 1) & mask


def parity(x):
    return x.bit_count() % 2


def unary(n):
    return (1 << n) - 1


def decoder(d=3):
    """All raw edges of the added face. The last digit is the deciding row OR."""
    M = 1 << d
    heights = {}
    record = {}
    table = set()
    for raw in range(2 * M * M):
        x, e = raw >> 1, raw & 1
        lo, hi = x & (M - 1), x >> d
        full, clash = lo | hi == M - 1, bool(lo & hi)
        value = M - 1 if clash else hi if full else 0
        y = 2 * value + e
        flags = unary(y)
        table.add((flags, e))
        rank = int(full) + clash + e
        record[raw] = flags, rank
        height = 0
        for i in range(2 * d + 1):
            if raw & (1 << i):
                prev = raw ^ (1 << i)
                old, r = record[prev]
                assert old & ~flags == 0 and r + (flags != old) <= rank
                height = max(height, heights[prev] + (old != flags))
        heights[raw] = height
    assert table == {(unary(j), j % 2) for j in range(2 * M)}
    assert all(unary(j + 1) ^ unary(j) == 1 << j for j in range(2 * M - 1))
    assert max(heights.values()) == 3
    return len(record), len(table), max(heights.values())


def rank_node(m, h):
    """Overapproximate child states and controls, then test all comparable pairs."""
    child = [(v, r) for v in range(m + 1) for r in range(h + 1)
             if (r or not v) and (r < h or v == m)]
    states = []
    for a, p, q, b, D in product(range(2), repeat=5):
        if a > p or (p and not a and not D) or (q and not b and D):
            continue
        for (vl, rl), (vr, rr) in product(child, repeat=2):
            word = ((unary(m) if a else p * unary(vl))
                    | ((unary(m) if b else q * unary(vr)) * a << m))
            v = word.bit_count()
            assert word == unary(v)
            r = max(p * D * rl, a, a * D * h, a * q * (1 + rr), a * b * (h + 1))
            assert 0 <= r <= h + 1
            assert (r or not v) and (r < h + 1 or v == 2 * m)
            states.append(((a, p, q, b, D), vl, rl, vr, rr, v, r))
    assert {s[-2] for s in states} == set(range(2 * m + 1))
    checked = 0
    for x, y in product(states, repeat=2):
        if any(i > j for i, j in zip(x[0], y[0])):
            continue
        if any(x[i-1] > y[i-1] or x[i] > y[i] or (x[i] == y[i] and x[i-1] != y[i-1]) for i in (2, 4)):
            continue
        assert x[-2] <= y[-2] and x[-1] + (x[-2] != y[-2]) <= y[-1], (x, y)
        checked += 1
    return len(states), checked


def cones():
    """Every binary matrix with 3 rows and 4 columns and target e_1."""
    d = 3
    checks = 0
    for cols in product(range(8), repeat=4):
        forms = {sum(parity(c & t) << i for i, c in enumerate(cols))
                 for t in range(1, 8, 2)}
        solutions = {s for s in range(16)
                     if all(parity(s & z) for z in forms)}
        # Direct matrix products and the orthogonal description must agree.
        sums = [0]
        for c in cols:
            sums += [r ^ c for r in sums]
        assert solutions == {i for i, v in enumerate(sums) if v == 1}
        ext = [[s for s in solutions if not s & ~x] for x in range(16)]
        dual = [[z for z in forms if not z & x] for x in range(16)]
        assert all(bool(p) != bool(q) for p, q in zip(ext, dual))
        label = [2 * (x.bit_count() // d) + bool(ext[x]) for x in range(16)]
        for y in range(16):
            for x in subsets(y):
                gap = (x ^ y).bit_count()
                same = x.bit_count() // d == y.bit_count() // d
                # Reference y for downward equality and x for upward inequality.
                down = same and (not ext[y] or any(not z & ~x for z in ext[y]))
                up = not same or (dual[x] and all(z & y for z in dual[x]))
                assert bool(down) == (label[x] == label[y])
                assert bool(up) == (label[x] != label[y])
                if ext[x]:
                    assert len(ext[x]) * 2**gap >= len(ext[y])
                if dual[y]:
                    assert len(dual[y]) * 2**gap >= len(dual[x])
                checks += 1
    return checks


def cosets():
    """Four disjoint triples give a dual of distance three. Reserve the fourth."""
    m, n = 3, 12
    blocks = [7 << (3 * j) for j in range(4)]
    classes = [[] for _ in range(16)]
    switches = range(1 << m)
    edges = 0
    for y in range(1 << n):
        synd = sum(parity(y & mask) << j for j, mask in enumerate(blocks))
        classes[synd].append(y)
        rails = y | ((unary(n) ^ y) << n)
        for S in switches:
            assert (rails | (S << (2*n))).bit_count() == n + S.bit_count()
            # Direct feasibility by allowable changes at the first bit of each block.
            possible = any(all(parity(y & mask) == (z >> j & 1)
                               for j, mask in enumerate(blocks)) for z in subsets(S))
            assert possible == (synd & ~S == 0)
            if synd == S:
                for i in range(m):
                    if S >> i & 1:
                        assert synd & ~(S ^ (1 << i))
                        edges += 1
    for words in classes:
        assert len(words) == 1 << (n - 4)
        for i, j in combinations(range(n), 2):
            mask = (1 << i) | (1 << j)
            assert {sum((y & mask) == t for y in words)
                    for t in subsets(mask)} == {len(words) // 4}
    # Syndrome-aware escape flag is constant on each fixed sign, rises at most
    # once on any path, and detects every moving critical edge.
    paths = 0
    for synd, perm in product(range(16), permutations(range(m))):
        S, count = 0, 0
        for i in perm:
            before = (synd & ~S == 0)
            S |= 1 << i
            after = (synd & ~S == 0)
            assert before <= after
            count += before != after
            if synd == S:
                assert not before and after
        assert count <= 1
        if synd in (0, 1 << m):
            assert count == 0
        paths += 1
    # Revealing the parameter and all but r switches suffices with r probes.
    for r in range(m + 1):
        for j in range(1, m + 1):
            for items in combinations(range(m), j):
                assert sum(i >= r for i in items) >= max(j - r, 0)
    return len(classes), edges, paths


def peel():
    """A dense query and a short affine residual. Compute all allowed paths."""
    n, k = 10, 1
    code = [0, unary(n)]
    checked = 0
    for a, b in combinations(range(1, 1 << n), 2):
        span = {0, a, b, a ^ b}
        if min((c ^ code[1]).bit_count() for c in span) <= 3:
            continue
        J = 0
        while True:
            new = next((c & ~J for c in span if 0 < (c & ~J).bit_count() <= k), 0)
            if not new:
                break
            J |= new
        assert J.bit_count() <= 2 * k
        for c in code:
            for w in span:
                assert not 0 < ((c ^ w) & ~J).bit_count() <= k
                if c:
                    assert (c ^ w) & ~J
        checked += 1
    return checked


def spectrum(t=4):
    # Unnormalized transform, before division by 2^(2t).
    N = 1 << t
    for i, j in product(range(N), repeat=2):
        s = sum((-1)**parity((a & b) ^ (a & i) ^ (b & j))
                for a, b in product(range(N), repeat=2))
        assert abs(s) == N
    return N * N


if __name__ == "__main__":
    print("decoder inputs / messages / height", decoder())
    print("rank states / pairs", rank_node(2, 2), rank_node(4, 3))
    print("cone pairs", cones())
    print("cosets / moving edges / escape paths", cosets())
    print("peeling spaces with ordered-by-value generators", peel())
    print("inner-product coefficients", spectrum())
