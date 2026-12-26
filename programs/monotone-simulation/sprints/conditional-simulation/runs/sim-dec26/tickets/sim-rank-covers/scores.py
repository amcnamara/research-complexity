"""Finite tests for swaps and simultaneous prefix control. No circuit search."""

from itertools import combinations
from math import exp
from random import Random


def monotone(r):
    # Truth tables, little-endian, split on the high input bit.
    tables = [0, 1]
    for j in range(r):
        tables = [a | (b << (1 << j)) for a in tables for b in tables if not a & ~b]
    return tables


def plateaus():
    # One core bit and four free bits. Test every binary monotone rank.
    tables = monotone(5)
    assert len(tables) == 7581
    pairs = [a + b for a, b in combinations([1, 2, 4, 8], 2)]
    checks = forced = 0
    for table in tables:
        r = [(table >> i) & 1 for i in range(32)]
        for u in range(16):
            if u.bit_count() > 2:
                continue
            x = 16 | u
            i = r[x]
            fresh = [p for p in pairs if not u & p]
            if any(r[x | p] > i for p in fresh):
                continue
            for term in range(16):
                if term & ~x:
                    continue
                # Best possible name of a guard avoiding the core.
                label = max((y.bit_count() for y in range(16)
                             if r[y] == i and not term & ~y), default=0)
                checks += 1
                if label <= x.bit_count():
                    for p in fresh:
                        assert r[u | p] < i
                        forced += 1
    return len(tables), checks, forced


def weighted(v=160):
    # A finite stress test. Check (5) directly and enforce (6) after each
    # sampled step. The asymptotic matching estimate is not used here.
    rng = Random(4385)
    b = 3
    edges = list(combinations(range(v), 2))
    n = len(edges)
    core = {e for e, (_, j) in enumerate(edges) if j < v // 2}
    opt = {e for e, (i, j) in enumerate(edges) if v // 2 <= i and j < v - 1}
    p = n // (64 * b)
    lam = p / (3 * b)
    weights = [[rng.randrange(256) for _ in edges] for _ in range(6)]
    for _ in range(4):
        guard = set(rng.sample(sorted(core), 6))
        weights.append([int(i in guard) for i in range(n)])
    orders = []
    for w in weights:
        order = list(range(n))
        rng.shuffle(order)
        order.sort(key=w.__getitem__, reverse=True)
        orders.append(order)

    def potential(used):
        phi = 0
        for order in orders:
            count = available = 0
            for size, e in enumerate(order, 1):
                count += e in used
                available += e in opt
                if size >= p:
                    assert 16 * available >= size
                    if 32 * count >= size:
                        return float("inf")
                    phi += exp(lam * count / size)
        return phi

    used = set()
    phi = potential(used)
    assert phi < float("inf")
    assignments = rejected = 0
    for step in range(16):
        chosen = rng.sample(range(6), b - 1) + [rng.randrange(6, 10)]
        fresh = opt - used
        eligible = core.difference(*(orders[i][:p] for i in chosen))
        assert 8 * len(eligible) >= n
        swap = {e: set() for e in eligible}
        for i in chosen:
            slots = []
            k = 0
            for e in orders[i]:
                if e in fresh:
                    slots.append(e)
                if e in eligible:
                    f = slots[k // 32]
                    assert weights[i][f] >= weights[i][e]
                    swap[e].add(f)
                    k += 1
                    assignments += 1
        load = {f: 0 for f in fresh}
        for e, added in swap.items():
            for f in added:
                load[f] += 1
            for i in chosen:
                assert sum(weights[i][f] for f in added) >= weights[i][e]
        assert max(load.values()) <= 32 * b
        assert max(load.values()) / len(eligible) + 2 / len(fresh) <= 320 * b / n
        # Sample feasible outcomes. The mean bound in the proof is analytic.
        for _ in range(100):
            e = rng.choice(sorted(eligible))
            y = swap[e] | set(rng.sample(sorted(fresh), 2))
            assert 2 <= len(y) <= 3 * b
            nxt = potential(used | y)
            if nxt <= (1 + 640 * lam * b / n) * phi:
                used |= y
                phi = nxt
                break
            rejected += 1
        else:
            raise AssertionError(f"no sampled outcome meets all prefix bounds at step {step+1}")
    return len(orders) * (n - p + 1), assignments, len(used), rejected


if __name__ == "__main__":
    print("ranks, supports, forced drops", plateaus())
    print("prefixes, assignments, used optionals, rejected", weighted())
