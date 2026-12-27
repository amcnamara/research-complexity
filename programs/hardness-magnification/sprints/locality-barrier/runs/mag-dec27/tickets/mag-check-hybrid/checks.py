"""Finite stress tests for the hybrid count. Standard library, no input files."""
from collections import Counter
from itertools import combinations, product

RAW = (0, 1, 2)
# 3 is a formal answer. Gates have distinct predecessors, in topological order.
GATES = (4, 5, 6)
UNITS = [set(u) for size in (1, 2) for u in combinations(RAW, size)]


def graphs(full, kept, removed):
    """All normalized pin sets and partial matchings in these dimensions."""
    if len(full) == len(GATES):
        yield full, kept, removed
        return
    v = GATES[len(full)]
    for a, b in combinations(range(v), 2):
        more = {**full, v: {a, b}}
        yield from graphs(more, {**kept, v: {a, b}}, removed)
        for ctl, tail in ((a, b), (b, a)):
            if ctl in RAW and all(c != ctl for c, _ in removed.values()):
                yield from graphs(more, {**kept, v: {ctl}}, {**removed, v: (ctl, tail)})


def reach(pred, unit, blocked):
    seen = unit - blocked
    for v in GATES:
        if v not in blocked and pred[v] & seen:
            seen.add(v)
    return seen


def owners(kept, taps, counts):
    """Count exits with individual terminal copies, even on the same tail."""
    live = set(taps)
    exits = Counter(taps)
    for v in reversed(GATES):
        if v in live:
            exits.update(kept[v])
            live.update(kept[v])
    groups = Counter()
    used = live.intersection(RAW)
    for x in used:
        while exits[x] == 1 and x not in taps:
            x, = (v for v in GATES if v in live and x in kept[v])
        groups[x] += 1
    unmatched = sum(len(kept[v]) == 2 for v in GATES)
    picked = len(RAW) - len(used) + sum(n // 2 for n in groups.values())
    assert len(groups) <= unmatched + 2 * len(taps) - len(used)
    assert 2 * picked >= 2 * len(RAW) - unmatched - 2 * len(taps)
    counts["owner tests"] += 1


def paths():
    stats = Counter()
    for full, kept, removed in graphs({}, {}, {}):
        stats["graphs with matching"] += 1
        tails = [tail for _, tail in removed.values()]
        if len(set(tails)) < len(tails):
            stats["repeated tails"] += 1
        for taps in ((), (6,), (0, 6), (3, 5, 6), (6, *tails)):
            owners(kept, taps, stats)
        for unit in UNITS:
            for intercept in (set(), *({g} for g in GATES)):
                cut = reach(kept, unit, intercept)
                force = {v for v, (ctl, tail) in removed.items()
                         if tail in cut and ctl not in unit}
                # All possible taps at once. Even an agreeing inside controller
                # may start a replacement path, as it belongs to unit.
                assert reach(full, unit, intercept | force) <= cut
                stats["restorations"] += 1
                if reach(full, unit, intercept) - cut:
                    stats["failures without controls"] += 1
    assert stats["failures without controls"] and stats["repeated tails"]
    # x0 has no kept path to tap 4. Its pruned tail at the removed pin
    # matters as soon as the gate is restored.
    assert reach({4: {1}, 5: {1, 3}, 6: {1, 3}}, {0}, set()) == {0}
    assert 4 in reach({4: {0, 1}, 5: {1, 3}, 6: {1, 3}}, {0}, set())
    print(dict(stats))


def signs():
    # Verify the raw forcing prescription for either sign on either input.
    for is_or, neg, other_neg in product((0, 1), repeat=3):
        raw = is_or ^ neg
        for other in (0, 1):
            x, y = raw ^ neg, other ^ other_neg
            assert (x | y if is_or else x & y) == is_or
        assert len({raw ^ other for other in (0, 1)}) == 2  # XOR fails
    for x in (0, 1):
        assert x & x == x | x == x
        assert (x & (1 - x), x | (1 - x)) == (0, 1)

    # Crossed matching g0, g1 controlled by x, y. The last gate has
    # outside controller c. Keep background bit b fixed within comparisons.
    for c, b in product((0, 1), repeat=2):
        rows = []
        for x, y in product((0, 1), repeat=2):
            g0, g1 = x & (1 - y), (1 - y) | x
            hit = g0 | (1 - g1)
            a = x & b
            answers = (a, (a ^ y) & b)
            taps = (hit, c | (1 - g0), *answers)
            rows.append((hit, answers, taps))
        same = [(u, v) for u, v in combinations(rows, 2) if u[0] == v[0]]
        failures = [(u, v) for u, v in same if u[1] == v[1] and u[2] != v[2]]
        if c == 1:
            assert not failures
            if b == 1:
                assert any(u[2] != v[2] for u, v in same)  # answers needed
        elif b == 0:
            assert failures  # outside forcing needed
    print("signed pins, repeated inputs, crossed gates and negative controls passed")


def partitions(points):
    """Maximal nonempty members after adding singletons partition the labels."""
    if not points:
        yield []
        return
    x = min(points)
    for size in range(3):  # up to 3 points in a member
        for extra in combinations(sorted(points - {x}), size):
            part = {x, *extra}
            for rest in partitions(points - part):
                yield [part, *rest]


def splits():
    # Every partition of 7 labels into maximal pieces of size at most 3.
    # The split must leave at least u = 2 points on either side.
    labels = set(range(7))
    total = 0
    for parts in partitions(labels):
        assert any(2 <= sum(len(a) for a in cut) <= 5
                   for k in range(len(parts) + 1) for cut in combinations(parts, k))
        total += 1
    print("laminar partitions", total)


def moments():
    # All affine planes on three bits. Four partners per block, the same
    # number of heads, from completely local to completely crossed.
    planes = [{x for x in range(8) if (x & normal).bit_count() % 2 == offset}
              for normal in range(1, 8) for offset in (0, 1)]
    assert len({frozenset(s) for s in planes}) == 14
    assert all(len(s) == 4 for s in planes)
    assert all(sum({a, b} <= s for s in planes) == 3 for a, b in combinations(range(8), 2))
    for cross in range(5):
        for block in (0, 1):
            usable = []
            for slices in product(planes, repeat=2):
                hits = sum(x in slices[block ^ int(x < cross)] and x + 4 not in slices[block]
                           for x in range(4))
                usable.append(hits)
            # p = 1/2, mu = 2. Check E Z >= (1-p)mu and E Z^2 <= mu+mu^2.
            assert sum(usable) >= len(usable)
            assert sum(z*z for z in usable) <= 6 * len(usable)
    print("affine block tests", 5 * 2 * len(planes)**2)


if __name__ == "__main__":
    signs()
    paths()
    splits()
    moments()
