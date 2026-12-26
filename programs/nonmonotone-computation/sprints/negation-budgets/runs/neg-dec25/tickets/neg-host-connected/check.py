"""Finite structural controls for cycles.md. No matching algorithm or host search."""

from collections import Counter, defaultdict
from itertools import product
from math import isqrt


def moves(v, t):
    x, y = divmod(v, t)
    return (((x + y) % t) * t + y, ((x + y + 1) % t) * t + y,
            x * t + (y + x) % t, x * t + (y + x + 1) % t)


def sizes(m):
    t = isqrt(m // 17)
    a = t * t
    k, rem = divmod(m, a)
    return t, [k + (v < rem) for v in range(a)]


def third(t, ks, r, source):
    """Return pairs of endpoint tuples, always (left, right)."""
    a = len(ks)
    extra = {(u, u) for u in range(r, a)}
    left, right, named = Counter(), Counter(), {}
    for u, v in sorted(source | extra):
        assert left[u] < 3 and right[v] < 3
        named[u, v] = ((u, left[u]), (v, right[v] + 3))
        left[u] += 1
        right[v] += 1
    free_l = [(u, i) for u in range(a) for i in range(left[u], 3)]
    free_r = [(u, i) for u in range(a) for i in range(3 + right[u], 6)]
    edges = set(named.values()) | set(zip(free_l, free_r, strict=True))
    for u, k in enumerate(ks):
        for d, v in enumerate(moves(u, t)):
            edges.add(((u, 6 + d), (v, 10 + d)))
        for i in range(3, 6):
            edges.add(((u, i), (u, i - 3)))
        for i in range(10, 14):
            edges.add(((u, i), (u, i - 4)))
        for i in range(14, k):
            edges.add(((u, i), (u, 14 if i == k - 1 else i + 1)))
    return edges, named, extra


def check_colors(m, ks, edges):
    """Check three perfect matchings, simplicity, relevance and connectivity."""
    pairs = {(u, i) for u, k in enumerate(ks) for i in range(k)}
    assert len(pairs) == m
    same = {(x, x) for x in pairs}
    back = {((u, i), (u, (i - 1) % ks[u])) for u, i in pairs}
    for color in (same, back, edges):
        assert len(color) == m
        assert {x for x, y in color} == pairs == {y for x, y in color}
    host = same | back | edges
    assert len(host) == 3 * m
    for w in {3 * m // 2, (3 * m + 1) // 2}:
        # The two other colors supply exactly 2m - 2 edges away from
        # any designated left vertex. One such edge can pay for a swap.
        assert 1 <= w - (m - 1) <= 2 * m - 2
    # Contract the cycles. All their vertices are connected by construction.
    adj = defaultdict(set)
    for (u, _), (v, _) in edges:
        adj[u].add(v)
        adj[v].add(u)
    seen = {0}
    todo = [0]
    while todo:
        for v in adj[todo.pop()] - seen:
            todo.append(v)
            seen.add(v)
    assert len(seen) == len(ks)
    return same | back


def cycle_edge(u, pos):
    """Edge at cyclic position pos, excluding the closing edge."""
    return (u, (pos + 1) // 2), (u, pos // 2)


def check_subdivision(ks, cycles):
    on, optional = set(), []
    for u, k in enumerate(ks):
        assert 17 <= k <= 68
        for j in [0, 1, 2, 3, 5, 7, 8, 9, 10, *range(12, 2 * k, 2)]:
            on.add(cycle_edge(u, j))
        optional.extend(cycle_edge(u, j) for j in range(13, 2 * k - 1, 2))
        # Break the cycle at each omitted edge. Check component orders
        # before and after enabling every optional edge.
        for all_on in (False, True):
            links = set(optional[-(k - 7):]) if all_on else set()
            ends = [j + 1 for j in range(2 * k - 1)
                    if cycle_edge(u, j) not in on and cycle_edge(u, j) not in links]
            cuts = [0, *ends, 2 * k]
            orders = [b - a for a, b in zip(cuts, cuts[1:])]
            expected = [2 * (k - 6)] if all_on else [2] * (k - 6)
            assert orders == [5, 2, 5, *expected]
    assert on.isdisjoint(optional) and on | set(optional) <= cycles
    assert len(on) == sum(ks) + 3 * len(ks)
    assert len(set(optional)) == len(optional) == sum(ks) - 7 * len(ks)
    return len(on), len(optional)


def sources(a):
    yield 0, set()  # all extra pairs
    yield a, set()  # every source vertex isolated
    r = max(1, a - 1)
    yield r, {(u, (u + d) % r) for u in range(r) for d in range(3)
              if (u + 2 * d) % 5 in {0, 1, 2}}
    yield a, {(u, (u + d) % a) for u in range(a) for d in range(3)}


def check_hosts(counts):
    for m in range(3, 17):
        check_colors(m, [m], {((0, j), (0, (j + 1) % m)) for j in range(m)})
        counts["initial"] += 1
    lengths = set(range(17, 274))
    lengths.update(17 * t * t + d for t in (5, 6, 7, 8, 12, 16) for d in (-1, 0, 1))
    for m in sorted(lengths):
        t, ks = sizes(m)
        a = len(ks)
        assert a == t * t and sum(ks) == m and m < 68 * a
        for r, source in sources(a):
            edges, named, extra = third(t, ks, r, source)
            cycles = check_colors(m, ks, edges)
            assert set(named) == source | extra and source.isdisjoint(extra)
            assert len(set(named.values())) == len(named)
            # Decode the surviving bridges using the path positions alone.
            for (x, y), ((u, i), (v, j)) in named.items():
                assert (u, v) == (x, y)
                assert 2 * i in (0, 2, 4) and 2 * j + 1 in (7, 9, 11)
            fixed, available = check_subdivision(ks, cycles)
            for w in {3 * m // 2, (3 * m + 1) // 2}:
                for b in range(len(source) + 1):
                    z = w - b - fixed - len(extra)
                    assert 0 <= z <= available
                    assert fixed + len(extra) + z == w - b
                    counts["placements"] += 1
            counts["embeddings"] += 1
            counts["edges"] += 3 * m


def check_local(counts):
    for x, y, z, h, i, j, k in product((0, 1), repeat=7):
        equations = (x + h == h + i == i + y + j == j + k == k + z == 1)
        forced = x + y + z == 1 and (h, i, j, k) == (1 - x, x, z, 1 - z)
        assert equations == forced
        counts["path_states"] += 1
    for t in (1, 2, 3):
        a = t * t
        arcs = [(u, v) for u in range(a) for v in moves(u, t)]
        for mask in range(1 << a):
            s = mask.bit_count()
            c = sum(((mask >> u) ^ (mask >> v)) & 1 for u, v in arcs)
            assert min(s, a - s) <= 6 * c
            counts["torus_cuts"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    tally = Counter()
    check_local(tally)
    check_hosts(tally)
    print(dict(tally))
