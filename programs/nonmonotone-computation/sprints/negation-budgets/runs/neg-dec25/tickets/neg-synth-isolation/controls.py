"""Finite controls for masks.md and block.md. Python 3.10+, standard library only."""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb, prod


def images(diagonals, width, bits):
    """Linear part of the hash on the labels 0,...,2^bits-1, low row first."""
    values = [0]
    for col in range(bits):
        column = (diagonals >> col) & ((1 << width) - 1)
        values.extend([z ^ column for z in values])
    return values


def actual_thinning():
    # One 64-label class, labels 0..63, B=4096, rho=1/2. Only 13 leading
    # output rows matter. Bit 6 of each input label is zero. The 12 shift
    # bits on bucket positions only rename buckets, so keep just the top bit.
    hits = 0
    for code in range(1 << 18):
        zs = images(code, 13, 6)
        for half in (0, 1):
            loads = Counter(z & 4095 for z in zs if (z >> 12) == half)
            hits += 1 in loads.values()
    assert hits * 2 >= 1 << 19
    print("64 labels, exact effective seeds with singleton", hits, "of", 1 << 19)


def collections(n):
    # Partitions of all subsets. Each class is a bitmask.
    if not n:
        yield ()
        return
    bit = 1 << (n - 1)
    for cs in collections(n - 1):
        yield cs
        yield cs + (bit,)
        for i, c in enumerate(cs):
            yield cs[:i] + (c | bit,) + cs[i + 1:]


def tiny_boxes():
    # Toy hash alphabet to exhaust all stages, including a thinned stage.
    # 3 input and 4 output bits, 8 buckets. Thin by half only at scale 4.
    # Different constants from the asymptotic proof.
    n = 7
    seeds = [tuple(v ^ b for v in images(t, 4, 3)[:n])
             for t in range(64) for b in range(16)]
    for i, j in combinations(range(n), 2):
        assert Counter((z[i], z[j]) for z in seeds) == Counter(
            {ab: 4 for ab in product(range(16), repeat=2)})

    @cache
    def singleton_laws(union, thin):
        law = Counter()
        for z in seeds:
            buckets = [0] * 8
            for i, x in enumerate(z):
                if (union >> i) & 1 and (not thin or x < 8):
                    buckets[x >> (not thin)] |= 1 << i
            law[sum(b for b in buckets if b.bit_count() == 1)] += 1
        return law

    count = stages = 0
    minimum = len(seeds)
    for cs in collections(n):
        count += 1
        k = len(cs)
        sizes = Counter(c.bit_count().bit_length() - 1 for c in cs)
        union = sum(cs)
        loss = charge = 1
        scale_cost = 0
        for i, m in sorted(sizes.items(), reverse=True):
            scaled = sum(v << j for j, v in sizes.items() if j < i)
            H = m + ((scaled + (1 << i) - 1) >> i)
            scale_cost += H
            B = 1 << (4096 * H - 1).bit_length()
            group = tuple(c for c in cs if c.bit_count().bit_length() == i + 1)
            while group:
                stages += 1
                assert union.bit_count() <= (2 << i) * H
                t = len(group)
                c = t - t // 2
                residuals = Counter()
                for single, freq in singleton_laws(union, i == 2).items():
                    removed = [g for g in group if single & g][:c]
                    if len(removed) == c:
                        rest = tuple(g for g in group if g not in removed)
                        residuals[rest] += freq
                good = residuals.total()
                minimum = min(minimum, good)
                assert good * 2 >= len(seeds)
                rest, freq = residuals.most_common(1)[0]
                factor = 2 * comb(m, t // 2)
                assert len(rest) == t // 2 and factor * freq >= len(seeds)
                loss *= factor
                charge *= comb(B, c)
                union ^= sum(group) ^ sum(rest)
                group = rest
        assert union == 0 and scale_cost <= 3 * k
        assert loss <= 1 << (5 * k)
        assert charge.bit_length() <= 1 + k + 3 * 8192 * scale_cost
    assert count == 4140
    print("toy partitions, stages, least good seeds", count, stages, minimum, "of", len(seeds))


def costs():
    for m in range(1, 513):
        ts = [m >> h for h in range(m.bit_length() + 1)]
        assert sum((h + 1) * t for h, t in enumerate(ts[1:])) <= 2 * m
        assert prod(comb(m, t) for t in ts[1:]) <= 1 << (4 * m)
        assert sum(h * (x-y) for h, (x, y) in enumerate(zip(ts, ts[1:]))) <= m
    print("integer halving bounds, m=1..512")


def nullity(vertices, edges):
    # Count redundant edges. Keep multiplicities after contraction.
    color = list(range(vertices))
    d = 0
    for u, v in edges:
        a, b = color[u], color[v]
        if a == b:
            d += 1
        else:
            color = [a if c == b else c for c in color]
    return d


def anchors():
    n = 4
    names = range(n)
    counts = Counter()
    for g in range(1 << (n*n)):
        rows = [(g >> (n*i)) & ((1 << n)-1) for i in names]
        edges = [(i, n+j) for i in names for j in names if rows[i] & (1 << j)]
        rank = nullity(2*n, edges)
        # Independent criterion by all choices of the left shore.
        max_common = {}
        for p in range(2, n+1):
            max_common[p] = max(sum(all(rows[i] & (1 << j) for i in S) for j in names)
                                for S in combinations(names, p))
        for p, q in product(range(2, n+1), repeat=2):
            base = (p-1)*(q-1)
            if rank > base + min(p, q)-2:
                continue
            counts["under cap"] += 1
            passed = False
            for u in names:
                left = [u == i or (rows[i] & rows[u]).bit_count() >= q for i in names]
                if sum(left) < p:
                    continue
                assert sum(left) == p
                right = [sum(left[i] and bool(rows[i] & (1 << j)) for i in names) >= p
                         for j in names]
                if sum(right) < q:
                    continue
                passed = True
                assert sum(right) == q
                marked = left + right
                for side, threshold in ((left, p), (right, q)):
                    for i in names:
                        assert side[i] != (sum(side[j] for j in names if j != i) >= threshold)
                external = [(2*n if marked[i] else i, 2*n if marked[j] else j)
                            for i, j in edges if not (marked[i] and marked[j])]
                assert len(edges) - len(external) == p*q
                assert nullity(2*n+1, external) == rank - base
                counts["passing anchors"] += 1
                counts["with parallel edges"] += len(set(external)) < len(external)
            assert passed == (max_common[p] >= q)
            counts["with block"] += passed
    print("all 65536 graphs, counts by (graph,p,q) or passing branch", dict(counts))

    for n in range(8, 10001):
        r = (n+1)//4
        assert r*(n-2*r) == n*n//8 and min(r, n-2*r) == r
    print("initial rank floor(n^2/8), n=8..10000")


if __name__ == "__main__":
    costs()
    tiny_boxes()
    actual_thinning()
    anchors()
