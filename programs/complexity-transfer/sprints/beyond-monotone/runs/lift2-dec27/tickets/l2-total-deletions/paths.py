"""Independent checks of local prices and exact prefix sets on fixed fixtures.

For each fixture the positive address or negative tables are given explicitly.
This file counts true action histories, without evaluating the merged gates.
"""

from functools import cache
from random import Random


def equation(mask, rhs):
    return sum(1 << t for t in range(16) if (mask & t).bit_count() % 2 == rhs)


HALVES = {2 * mask + rhs: equation(mask, rhs) for mask in range(1, 16)
          for rhs in (0, 1)}


@cache
def inspect(row):
    assert row
    first = (row & -row).bit_length() - 1
    span = {0}
    for t in range(16):
        if row >> t & 1:
            span |= {a ^ t ^ first for a in span}
    d = len(span).bit_length() - 1
    cost = max(3 - d, 0)
    labels = [j for j, half in HALVES.items() if not row & ~half]
    assert len(labels) == (1 << (4 - d)) - 1
    choices = [[j for j in labels if j >> (i + 1) & 1] for i in range(4)]
    assert all(len(group) in (0, 1 << cost) for group in choices)
    raw = 8 if labels else 16
    assert 7 * cost <= 3 * (raw - row.bit_count())
    return cost, choices


def cycle_square(v):
    pairs = [(u, (u + step) % v) for step in (1, 2) for u in range(v)]
    assert len(set(map(frozenset, pairs))) == 2 * v
    inc = [[e for e, pair in enumerate(pairs) if w in pair] for w in range(v)]
    assert all(len(ids) == 4 for ids in inc)
    return [(u, inc[u].index(e), w, inc[w].index(e)) for e, (u, w) in enumerate(pairs)]


def fields(edges, selected):
    masks = [0] * (len(edges) // 2)
    for idx in selected:
        u, i, v, j = edges[idx]
        masks[u] |= 1 << i
        masks[v] |= 1 << j
    return masks


def demand(edges, state):
    for u, i, w, j in edges:
        if (state[u] >> (1 + i)) & 1 and not state[w]:
            return w, j
        if (state[w] >> (1 + j)) & 1 and not state[u]:
            return u, i
    return None


def terminal(edges, state):
    return (sum(c & 1 for c in state) % 2 == 1 and
            all((state[u] >> (i + 1) ^ state[w] >> (j + 1)) & 1 == 0
                for u, i, w, j in edges))


def check(edges, rows, expected_odd, roots):
    """Count every reached prefix. Evaluate four preassigned hash copies."""
    v = len(rows)
    prices, options = zip(*(inspect(row) for row in rows))
    budget = sum(prices)
    full = 1 << budget
    rng = Random(712 * v)
    bits = (v * full * full - 1).bit_length()
    maps = [[[rng.getrandbits(bits) for _ in range(32)] for _ in range(4)]
            for _ in range(v)]
    peak, seen = 0, set()
    for root in roots:
        level = [((0,) * v, full, (0,) * 4)]
        good = {0, 1, 2, 3}
        for step in range(v):
            later = []
            for state, mass, keys in level:
                target = edges[root][:2] if step == 0 else demand(edges, state)
                if target is None:
                    actions = [0]
                    cost = 0
                else:
                    w, i = target
                    assert not state[w]
                    actions = options[w][i]
                    cost = prices[w]
                assert len(actions) <= 1 << cost
                for a in actions:
                    child = state if not a else state[:w] + (a,) + state[w + 1:]
                    h = tuple(key ^ maps[step][t][a] for t, key in enumerate(keys))
                    assert mass >= 1 << cost
                    later.append((child, mass >> cost, h))
            level = later
            assert len(level) <= sum(mass for _, mass, _ in level) <= full
            good = {t for t in good if len({keys[t] for _, _, keys in level}) == len(level)}
            assert good
            peak = max(peak, len(level))
            if not level:
                break
        if any(terminal(edges, st) for st, _, _ in level):
            seen.add(root)
    assert seen == expected_odd
    return budget, peak


def chains(k, spacing):
    v = k * spacing
    es = cycle_square(v)
    slopes = fields(es, range(v))
    edits = list(range(1, v, spacing))
    chords = [v + w for w in edits]
    switches = fields(es, chords)
    address = fields(es, chords)
    assert all(switches[w].bit_count() == 1 for w in edits)
    roots = list(range(2 * v))
    for negative in (True, False):
        # Raw negative with zero offsets, singleton charge at vertex 0.
        # A positive instead has zero cycle addresses and chosen chords one.
        raw = [equation(s, int(negative and w == 0)) for w, s in enumerate(slopes)]
        rows = raw[:]
        for w in edits:
            rows[w] &= equation(switches[w], int(not negative))
        assert sum(a.bit_count() - b.bit_count() for a, b in zip(raw, rows)) == 4 * k
        if not negative:
            assert all(row >> a & 1 for row, a in zip(rows, address))
        # An edited chord cannot be active at its other end. All accepted
        # histories must start on the cycle and use only the cycle mask.
        expect = set(range(v)) if negative else set()
        cost, peak = check(es, rows, expect, roots)
        assert cost == k and peak == 2 ** k
        # Restore one port per edited row. No second label survives there.
        for w in edits:
            lost = raw[w] ^ rows[w]
            rows[w] |= lost & -lost
        assert check(es, rows, expect, roots) == (0, 1)
    print("cycle order, spacing, edited rows, peak, peak after restoration", v, spacing, k, peak, 1)


def shared_cycles(k, gap):
    """All alternative masks have support at the immediate neighbors."""
    n = k * (2 * gap - 1)
    per_side = k * (gap - 1)
    private = [list(range(k + side * per_side, k + (side + 1) * per_side)) for side in (0, 1)]

    def ring(nodes):
        return list(zip(nodes, nodes[1:] + nodes[:1], strict=True))

    pairs = []
    for side in private:
        cycle = []
        for w in range(k):
            cycle += [w] + side[w * (gap - 1):(w + 1) * (gap - 1)]
        pairs += ring(cycle)
    active = set(range(len(pairs)))
    pairs += ring([w for uv in zip(*private, strict=True) for w in uv])
    assert len(set(map(frozenset, pairs))) == len(pairs) == 2 * n
    inc = [[e for e, pair in enumerate(pairs) if w in pair] for w in range(n)]
    assert all(len(ids) == 4 for ids in inc)
    es = [(u, inc[u].index(e), w, inc[w].index(e)) for e, (u, w) in enumerate(pairs)]
    both = fields(es, active)
    first = fields(es, range(k * gap))
    for negative in (True, False):
        address = fields(es, [] if negative else range(0, len(active), 3))
        raw = [equation(s, (s & address[w]).bit_count() % 2 ^ int(negative and w == k))
               for w, s in enumerate(both)]
        rows = raw[:]
        for w in range(k):
            rows[w] &= equation(first[w], (first[w] & address[w]).bit_count() % 2)
        assert sum(x.bit_count() - y.bit_count() for x, y in zip(raw, rows)) == 4 * k
        if not negative:
            assert all(row >> a & 1 for row, a in zip(rows, address))
        # Every supported incidence is matched. Iterating support removal changes nothing.
        for idx, (u, i, w, j) in enumerate(es):
            left, right = inspect(rows[u])[1][i], inspect(rows[w])[1][j]
            assert bool(left) == bool(right) == (idx in active)
            if idx in active:
                assert len(left) == (2 if u < k else 1)
                assert len(right) == (2 if w < k else 1)
        expect = active if negative else set()
        assert check(es, rows, expect, range(len(es))) == (k, 1 << k)
        for w in range(k):
            lost = rows[w] ^ raw[w]
            rows[w] |= lost & -lost
        assert check(es, rows, expect, range(len(es))) == (0, 1)
    print("two cycles: order, spacing, persistent ambiguities, peak", n, gap, k, 1 << k)


def idle():
    v = 16
    es = cycle_square(v)
    odd = {0, 1, v}
    even = {6, 7, v + 6}
    support = fields(es, odd | even)
    raw = [equation(s, int(w == 0)) for w, s in enumerate(support)]
    assert all(r.bit_count() == (8 if s else 16) for r, s in zip(raw, support))
    rows = raw[:]
    rows[4] &= equation(1, 1)  # true witness uses idle despite one nonidle option
    rows[6] &= equation(15, 0)  # two equations in the unneeded even component
    assert sum(x.bit_count() - y.bit_count() for x, y in zip(raw, rows)) == 12
    small = fields(es, odd)
    cover = [equation(s, int(w == 0)) for w, s in enumerate(small)]
    assert all((r & c) == r for r, c in zip(rows, cover))
    extra = sum(x.bit_count() - y.bit_count() for x, y in zip(cover, rows))
    assert extra == 36
    assert check(es, rows, odd, range(2 * v))[0] == 1
    print("idle case: raw price, trimmed cover price, successful roots", 12, extra, len(odd))


if __name__ == "__main__":
    counts = [0] * 4
    for mask in range(1, 1 << 16):
        counts[inspect(mask)[0]] += 1
    print("nonempty rows by penalty", counts)
    for size, gap in [(2, 6), (4, 9), (5, 13), (2, 64)]:
        chains(size, gap)
    for count, separation in [(3, 5), (5, 7), (2, 32)]:
        shared_cycles(count, separation)
    idle()
