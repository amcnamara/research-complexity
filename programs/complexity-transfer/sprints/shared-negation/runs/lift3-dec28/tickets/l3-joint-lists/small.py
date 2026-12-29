"""Test projected choices and simultaneous checks by finite enumeration."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

n = 9
V = set(range(n))
edges = [(i, (i+d) % n) for d in (1, 2) for i in range(n) if (i, d) != (0, 2)]
all_edges = (1 << len(edges)) - 1
inc = [sum(1 << i for i, e in enumerate(edges) if u in e) for u in V]
old = {(1, 3), (5, 7)}
known = sum(1 << edges.index(e) for e in old)
hidden = sum(1 << edges.index((i, i+1)) for i in (0, 3, 6))
pairs = [(1, 3), (5, 7), (2, 4), (6, 8), (0,)]
systems = (all_edges, all_edges ^ known)
stats = Counter()


def parity(x):
    return x.bit_count() & 1


def bitset(mask):
    return [1 << i for i in range(mask.bit_length()) if mask >> i & 1]


@lru_cache(None)
def one_defect(free):
    active = all_edges ^ free
    witnesses = [[] for _ in V]
    for w in range(1 << len(edges)):
        bad = [u for u in V if parity(w & active & inc[u]) != int(u == 0)]
        assert bad  # incoming one
        if len(bad) == 1:
            witnesses[bad[0]].append(w)
    return witnesses


@lru_cache(None)
def giant(free, observed, avoid=0):
    rest = V - set(observed)
    while rest:
        part = {rest.pop()}
        before = set()
        while before != part:
            before = part.copy()
            for i, (u, v) in enumerate(edges):
                if (free | avoid) & (1 << i) or u in observed or v in observed:
                    continue
                if u in part or v in part:
                    part.update((u, v))
        rest -= part
        if len(part) > n // 2:
            return part
    return set()


def observe(group):
    union = 0
    for u in group:
        union |= inc[u]
    return union


def cut(group):
    ans = 0
    for u in group:
        ans ^= inc[u]
    return ans


def sums_by_component(free, components, cond, a):
    # These are whole-group projections, not just singleton possibilities.
    assert set().union(*map(set, components)) == V
    assert sum(map(len, components)) == n
    parts = []
    seen = observe(cond)
    for group in components:
        scope = tuple(sorted(set(cond).union(group)))
        ps = [{w & cut(group) for w in one_defect(free)[v] if w & seen == a}
              for v in giant(free, scope)]
        assert ps and ps[0] and all(x == ps[0] for x in ps)
        parts.append(ps[0])
    reachable = {0}
    for ps in sorted(parts, key=len):
        reachable = {x ^ y for x, y in product(reachable, ps)}
    assert reachable and all(parity(z & (all_edges ^ free)) for z in reachable)
    return reachable


def shortest_projection(reach):
    assert 0 not in reach
    coords = all_edges
    for b in bitset(coords):
        if all(z & (coords ^ b) for z in reach):
            coords ^= b
    image = {z & coords for z in reach}
    r = coords.bit_count()
    assert len(image) == 1 << (r-1)
    assert all(parity(z) for z in image)
    for b in bitset(coords):
        assert len({z & ~b for z in image}) == 1 << (r-1)
    return r


def check(components, cond):
    boundary = 0
    for group in components:
        boundary |= cut(group)
    endpoint_mask = observe(cond)
    values = {w & endpoint_mask for u in giant(hidden, cond) for w in one_defect(hidden)[u]}
    for a in values:
        reach = sums_by_component(hidden, components, cond, a)
        # Test all combinations of the two fixed masks plus any
        # single postselected equality. Recognize both proof branches.
        for mask, added in product([0, *systems, known], [0, *bitset(all_edges)]):
            m = mask ^ added
            crossing = m & boundary
            if crossing & hidden & ~endpoint_mask:
                assert {parity(x & m) for x in reach} == {0, 1}
                stats["free flip"] += 1
            else:
                assert any(not parity(x & m) for x in reach)
                stats["other zero"] += 1
                if all(giant(hidden, tuple(sorted(set(g).union(cond))), crossing)
                       for g in components):
                    # Compare each block contribution with one common
                    # defective assignment, changing only its projection.
                    root = next(iter(giant(hidden, cond, crossing)))
                    ref = next(w for w in one_defect(hidden)[root] if w & endpoint_mask == a)
                    for g in components:
                        domain = tuple(sorted(set(g).union(cond)))
                        new = next(iter(giant(hidden, domain, crossing)))
                        assert any(w & endpoint_mask == a and not (w ^ ref) & crossing
                                   for w in one_defect(hidden)[new])
                    stats["common avoidance"] += 1
        accepted = {x for x in reach if all(not parity(x & m) for m in systems)}
        assert accepted
        size = shortest_projection(accepted)
        assert size >= 2
        stats[f"minimal arity {size}"] += 1
        for b in bitset(all_edges):
            assert any(not x & b for x in accepted)
            stats["appended edge"] += 1
        stats["pinned lists"] += 1


if __name__ == "__main__":
    assert all(sum(u in e for e in edges) + int(u == 0) <= 4 for u in V)
    # The paired test kills the earlier hidden choice, as it must.
    k = sums_by_component(known, pairs, (), 0)
    assert not any(all(not parity(x & m) for m in systems) for x in k)
    check(pairs, ())
    for i in V:
        if all(giant(hidden, tuple(sorted(set(g) | {i}))) for g in pairs):
            check(pairs, (i,))
    # Overlapping triples {8} union C, with the same value of 8 everywhere.
    overlap_parts = [(8,), (1, 3), (5, 7), (2, 4), (0, 6)]
    check(overlap_parts, (8,))
    print(dict(stats))
