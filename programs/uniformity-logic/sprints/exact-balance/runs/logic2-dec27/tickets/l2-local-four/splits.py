"""Enumerate abstract refinements, then compare actual two-sheeted covers."""

from collections import Counter
from itertools import combinations
from random import Random

from contacts import classes, graph, layers
from hexagons import build, cover, cycles, k33


def partitions(parts):
    if not parts:
        yield ()
        return
    first, *tail = parts
    for rest in partitions(tail):
        yield (first,) + rest
        for i, part in enumerate(rest):
            yield rest[:i] + (part | first,) + rest[i+1:]


def blocks(g, ball, contacts):
    """Components for distance at most three inside the induced two-ball."""
    remaining = set(contacts)
    groups = []
    while remaining:
        part = {remaining.pop()}
        while True:
            near = part.copy()
            for _ in range(3):
                near.update(set().union(*(g[v] for v in near)) & ball)
            add = near & remaining
            if not add:
                break
            remaining -= add
            part |= add
        groups.append(frozenset(part))
    return tuple(groups)


def record(g, r, stats=None):
    a, b, c = layers(g, r)
    ball = a | b | {r}
    full, partial = classes(a, b, g, {x: len(g[x]) for x in ball})

    def row(part, d):
        return (bool(full & part), bool(full - part), bool(partial & part),
                bool(partial - part), len(part) < d)

    spare = (False, bool(full), True, True, True)
    fixed, bad, incidences = set(), set(), {}
    all_possible = {frozenset()}
    for x in c:
        s, d = g[x] & b, len(g[x])
        parts = blocks(g, ball, s)
        incidences[x] = (parts, d)
        if len(parts) > 1:
            assert s <= partial
        exceptional = len(parts) > 1 and len(s) in (d, len(partial))
        if exceptional and stats is not None:
            stats["exceptions", len(s), d] += 1
        (bad if exceptional else fixed).add(row(s, d))
        choices = set()
        for groups in partitions(parts):
            assert set().union(*groups) == s
            effect = frozenset(row(gp, d) for gp in groups)
            if len(groups) > 1:
                assert effect == {spare}
            choices.add(effect)
        all_possible = {old | delta for old in all_possible for delta in choices}
    passes = not bad or (bad <= fixed and spare in fixed)
    assert passes == (all_possible == {frozenset(fixed | bad)})
    if stats is not None:
        stats["roots"] += 1
        stats["stable"] += passes
        stats["masked"] += int(bool(bad) and passes)
        stats["attainable supports"] += len(all_possible)
    return passes, fixed | bad, incidences, all_possible


def exercise(g, stats, switches=None):
    n = len(g)
    edges = {(x, y) for x in range(n) for y in g[x] if x < y}
    short = [f for f in cycles(g) if len(f) <= 5]
    if switches is None:
        switches = [{e} for e in edges if not any(e in face for face in short)]
    base = [record(g, x, stats) for x in range(n)]
    for switch in switches:
        assert all(len(f & switch) % 2 == 0 for f in short)
        lifted = cover(n, edges, switch)
        stats["lifts"] += 1
        for r, (ok, rows, contacts, possible) in enumerate(base):
            # The second sheet is identical by the sheet exchange.
            after, new_rows, new_contacts, _ = record(lifted, r)
            stats["lifted roots"] += 1
            assert frozenset(new_rows) in possible
            assert not ok or (after and new_rows == rows)
            stats["actual changes"] += (new_rows != rows)
            used = set()
            for y, (parts, degree) in new_contacts.items():
                assert degree == contacts[y % n][1]
                for part in parts:
                    projected = frozenset(b % n for b in part)
                    assert projected in contacts[y % n][0]
                    assert (y % n, projected) not in used
                    used.add((y % n, projected))
            assert used == {(x, p) for x, (parts, _) in contacts.items() for p in parts}
    return [item[0] for item in base]


def controls():
    stats = Counter()
    six = [(0, 1), (0, 2), (1, 3), (2, 4), (3, 6), (4, 6)]
    mask = six + [(1, 5), (3, 7), (5, 8), (8, 9)]
    assert not exercise(graph(7, six), stats)[0]             # coverage and no spare
    assert not exercise(graph(8, six+[(6, 7)]), stats)[0]    # coverage with spare
    assert exercise(graph(7, six+[(1, 2)]), stats)[0]        # short path forces contact
    assert not exercise(graph(9, mask[:-1]), stats)[0]       # missing ordinary row
    assert exercise(graph(10, mask), stats)[0]               # duplicated fixed row
    third = [(0, 5), (5, 7), (7, 6)]
    assert not exercise(graph(8, six+third), stats)[0]       # three paths
    g, _, _, _ = build(k33())
    assert not all(exercise(g, stats))
    print("controls", dict(stats))


def varied():
    stats = Counter()
    rng = Random(246)
    for n in (7, 8, 10, 12, 16, 22, 25, 28):
        edges = list(combinations(range(n), 2))
        for _ in range(20):
            degree = [0]*n
            rng.shuffle(edges)
            chosen = set()
            for x, y in edges:
                if degree[x] < 3 and degree[y] < 3:
                    degree[x] += 1
                    degree[y] += 1
                    chosen.add((x, y))
            g = graph(n, chosen)
            short = set().union(*(f for f in cycles(g) if len(f) <= 5))
            switches = [{e for e in sorted(chosen - short) if rng.randrange(2)}
                        for _ in range(4)]
            exercise(g, stats, switches)
    print("varied", dict(stats))


if __name__ == "__main__":
    controls()
    varied()
