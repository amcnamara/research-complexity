"""Finite controls for a single extension shared by all masks and all losses."""
from collections import Counter
from functools import lru_cache
from itertools import combinations


def bits(s):
    while s:
        v = s & -s
        yield v
        s ^= v


def sets(s):
    u = s
    while u:
        yield u
        u = (u-1) & s
    yield 0


def choose(s, d):
    for vs in combinations(bits(s), d):
        yield sum(vs)


def mask_count():
    report = Counter()
    universe = 31
    for family in combinations(range(32), 3):
        for p in range(32):
            left = p
            for i in range(1, 4):
                f = max(family, key=lambda f: (left & f).bit_count())
                left &= ~f
                for g in family:
                    assert i*(g & left).bit_count()+left.bit_count() <= p.bit_count()
                    report["maxima"] += 1
                assert left & ~universe == 0
    return dict(report)


def examples(m, k):
    # Degree below two. Nonconstant maps are injective at the k arguments.
    cube = (1 << m)-1
    images = sorted({sum(1 << ((a*j+b) % m) for j in range(1, k+1))
                     for a in range(1, m) for b in range(m)})

    @lru_cache(None)
    def h(x):
        return any(x & y == y for y in images)

    pool = next(p for p in choose(cube, m//2) if not h(p))
    assert not h(pool)
    witnesses = {}
    for image in images:
        core = image & ~pool
        for v in bits(core):
            if h((core ^ v) | pool):
                core ^= v
        assert all(not h(pool | (core ^ v)) for v in bits(core))
        w = next(y for y in images if y & (pool | core) == y)
        assert w & core == core
        witnesses[core] = w
    return cube, h, pool, witnesses


def exchange(m, k):
    cube, h, pool, ws = examples(m, k)
    # Pairs separated by two steps plus all singletons.
    masks = [0] + list(bits(cube)) + [(1 << i) | (1 << ((i+2) % m)) for i in range(m)]
    report = Counter(cores=len(ws))
    d, D = 2, 4

    @lru_cache(None)
    def labels(z):
        n = z.bit_count()
        value = h(z)
        return tuple(n >= start+span or (n >= start and value)
                     for span in range(d+1) for start in range(-1, m+2))

    @lru_cache(None)
    def retained(before, after):
        return all(not a or b for a, b in zip(labels(before), labels(after)))

    for core, base in ws.items():
        for u in sets(pool & ~base):
            x = base | u
            for z in choose(pool & ~x, D):
                report["draws"] += 1
                if any((z & ~w).bit_count() < d+1 for w in masks if not w & core):
                    report["avoid"] += 1
                    continue
                if any(z & ~w == 0 for w in masks):
                    continue
                report["accepted"] += 1
                for v in bits(core):
                    y = (x ^ v) | z
                    assert not h(y) and h(x) and h(x | z)
                    assert y.bit_count() == x.bit_count()+D-1
                    for w in masks:
                        assert retained(x & ~w, y & ~w)
                        report["losses_times_masks"] += 1
                    # A count reading just v defeats the exchange.
                    assert not retained(x & v, y & v)
                    report["singleton"] += 1
                    # Even a single negated literal on a fresh bit can fail.
                    hit = z & -z
                    assert not x & hit and y & hit
                    report["signed_failure"] += 1
                    for paid in choose(cube, 2):
                        if paid & (z | v):
                            continue
                        # Equality suffices for every truth table on paid.
                        assert (x & paid) == (y & paid)
                        report["signed_preserved"] += 1
    assert report["accepted"] and report["avoid"]
    return dict(report)


if __name__ == "__main__":
    print(mask_count())
    for params in ((17, 6), (19, 7), (23, 8)):
        print(params, exchange(*params))
