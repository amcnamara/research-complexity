"""Exact controls for the smaller centered trace systems in restricted.md."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt


def first(r, j0, law):
    """Check (65)-(67) with a zero-residual rational first digit."""
    k = 3 * r
    assert all(len(a) == r and set(a) <= set(range(k)) for a in law)
    mass = sum(law.values())
    edges = list(combinations(range(k), 2))
    z = dict.fromkeys(edges, 0)
    for a, weight in law.items():
        for e in combinations(sorted(a), 2):
            z[e] += weight
    least, scale = min(z.values()), max(z.values()) - min(z.values())
    assert scale > 0
    v = {e: val - least for e, val in z.items()}
    total = F(sum(v.values()), comb(r, 2))
    rho = F(256 * k * scale // mass, 256 * k)
    high = set()
    for i in range(k):
        p = F(sum(weight for a, weight in law.items() if i in a), mass)
        t = F(sum(val for e, val in v.items() if i in e), r - 1) - total / 3
        assert p == F(1, 3) + t / mass
        est = F(1, 3) + rho * t / scale
        assert abs(est - p) < F(1, 8 * j0)
        if est >= F(3, 4 * j0):
            high.add(i)
            assert p >= F(1, 2 * j0)
        else:
            assert p < F(1, j0)
            assert p >= F(1, 2 * j0) - 8 * F(scale, mass)
    return high


def blocks(pool, extra, s, u):
    out = [set(pool[i:i+u]) for i in range(0, len(pool), u)]
    if extra:
        if not out:
            out.append(set())
        out[0].update(extra)
    assert len(out) * u <= u + (len(pool) if len(pool) > u else 0)
    assert all(0 < len(b) <= u + s for b in out)
    assert set().union(*out) == set(pool) | set(extra)
    assert sum(map(len, out)) == len(pool) + len(extra)
    return out


def budget():
    r = 9
    k, s, u = 3 * r, 2, 2
    tail = {k-2, k-1}
    ground = set(range(r))
    law = {frozenset(a): w for a, w in (
        (ground, 10**70), (set(range(7, 15)) | {k-1}, 1),
        (set(range(5, 12)) | tail, 10**25),
        (set(range(17, 24)) | tail, 3),
        ({0, 2, 4, 6, 8, 10, 12} | tail, 5))}
    h = first(r, 4, law)
    assert h == ground
    count = overflow = mixed = 0
    for codes in product(range(3), repeat=r):
        mandatory = {i for i, code in enumerate(codes) if code == 1}
        available = {i for i, code in enumerate(codes) if code == 2}
        paid = heavy = third = mass = miss = 0
        for a, wt in law.items():
            hits = len(a & mandatory)
            mass += wt * (hits - 1) * (hits - 2) // 2
            third += wt * (hits >= 3)
            if hits:
                continue
            miss += wt
            active = sorted(a & available)
            extra = a & tail
            chunks = blocks(active, extra, s, u)
            heavy += wt * len(active) * (len(active) > u)
            paid += len(chunks) * wt
            mixed += bool(extra and len(chunks) >= 2)
        assert paid * u <= u * miss + heavy
        assert mass >= miss + third
        if paid > mass:
            assert heavy > u * third
            overflow += 1
        count += 1
    return count, overflow, mixed


if __name__ == "__main__":
    print("partitions, excess costs, mixed splits", budget())
    checked = 0
    for size in (9, 15, 25, 33):
        # Fixed core and two distinct, potentially very unequal layers.
        core = set(range(size - 2))
        outside = range(size - 2, 3 * size)
        for ratio in (1, size, 10**90):
            law = {frozenset(core | {i, j}): ratio if i % 2 else j
                   for i, j in combinations(outside, 2)}
            for j0 in (4, isqrt(3*size)+1, 3*size):
                h = first(size, j0, law)
                assert core <= h
                assert max(len(a-h) for a in law) <= 2
                checked += 3 * size
    print("additional frequency tests", checked)
