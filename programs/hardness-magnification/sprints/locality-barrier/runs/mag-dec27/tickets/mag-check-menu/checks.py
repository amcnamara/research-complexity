"""Finite adverse tests for the simultaneous cut proof. No truth tables."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product


def subsets(values):
    values = tuple(values)
    for size in range(len(values) + 1):
        for choice in combinations(values, size):
            yield frozenset(choice)


def menu_test():
    # Four two-element blocks. Each half has two perfect matchings.
    # Vertex-disjoint routes to these taps are just distinct reached taps.
    # Every raw input gets a third exit to an unused gate.
    a = ((0, 2), (1, 3))
    b = ((0, 3), (1, 2))
    c = ((4, 6), (5, 7))
    d = ((4, 7), (5, 6))
    other = ((0, 4), (1, 5), (2, 6), (3, 7))
    pins = Counter(x for gate in a + b + c + d + other for x in gate)
    assert set(pins.values()) == {3}
    faces = [set(i for i in f if i is not None) for f in product(
        *((None, i, i + 1) for i in range(0, 8, 2)))]
    lists = [a + c, b + d, a + d, b + c]

    def loss(face, taps):
        return len(face) - sum(bool(face.intersection(g)) for g in taps)

    best = [max(min(loss(f, taps) for taps in lists[:j]) for f in faces)
            for j in (1, 2, 4)]
    assert best == [2, 1, 0]
    print("toy capped faces and best common savings for 1, 2, 4 lists", len(faces), best)


def fixture(repeat, shared, chain):
    # Raw 8 becomes the private input of a successor. Raw 10 has a
    # path to a tap outside the retained part. Raw 11 is unused.
    raw = 12
    pred = [()] * raw

    def gate(*pins):
        pred.append(pins)
        return len(pred) - 1

    def tree(layer):
        while len(layer) > 1:
            layer = [gate(*layer[i:i + 2]) for i in range(0, len(layer), 2)]
        return layer[0]

    upper = tree([0, 0 if repeat else 1, 2, 3, 4, 5, 8])
    lower = tree([1, 1 if repeat else 0, 2, 3, 4, 5, upper])
    if shared:
        lower = gate(lower, lower)
    end = gate(lower, 9)
    for _ in range(chain):
        end = gate(end)
    gate(end, 10)
    gate(gate(), 10)
    return raw, pred


def reachable(pred, start, cut):
    seen = set(start) - cut
    for v, pins in enumerate(pred):
        if v not in cut and any(p in seen for p in pins):
            seen.add(v)
    return seen


def lift_test(raw, pred, h=12):
    """Use actual paths in the unsimplified DAG to check every lifted cut."""
    real = set(range(len(pred)))
    inputs = set(range(raw))
    ancestors, retained, terminals = [], set(), []
    for v, pins in enumerate(pred):
        anc = {v}.union(*(ancestors[p] for p in pins))
        ancestors.append(anc)
        if len(anc - retained) >= h:
            retained |= anc
            terminals.append(v)
    assert all(len(a - retained) < h for a in ancestors)
    exits = defaultdict(list)
    for v in sorted(retained):
        for u in pred[v]:
            exits[u].append(v)
    for j, v in enumerate(terminals):
        exits[v].append(len(pred) + j)
    upstream = {}
    first_count = len(terminals)
    for v in sorted(retained):
        assert exits[v]
        upstream[v] = set()
        if len(exits[v]) == 1:
            block = {v}.union(*(upstream[p] for p in pred[v]))
            if len(block) >= h:
                exits[v].append(len(pred) + len(terminals))
                terminals.append(v)
            else:
                upstream[v] = block
    assert len(terminals) * h <= 2 * len(pred)
    forks = {v for v in retained if len(exits[v]) >= 2}

    def stretch(x):
        path = [x]
        while x in retained and x not in forks:
            x, = exits[x]
            path.append(x)
        return path

    initial = {x: stretch(x) for x in inputs & retained}
    groups = defaultdict(list)
    for x, path in initial.items():
        groups[path[-1]].append(x)
    rep = {u: min(g) for u, g in groups.items()}
    outgoing = {u: [stretch(x) for x in exits[u]] for u in forks}
    owners = set(rep) & forks
    edges = {u for u in owners if len(exits[u]) == 2}
    congestion = Counter(path[-1] for path in initial.values())
    congestion.update(path[-1] for paths in outgoing.values() for path in paths)
    assert max(congestion.values(), default=0) <= 6 * h + 3
    assert len(edges) - len(forks - owners) - len(terminals) - 1 >= (
        3 * len(rep) - (len(pred) - raw) - 4 * len(terminals) - 1)

    # Record actual successors before lumping and splitting. Use small
    # three-dart groups for this test to force extra copies.
    next_kept = {u: {p[-1] for p in outgoing[u]} for u in edges}
    records = {u: {rep[u]} | {rep[v] for v in next_kept[u] & owners} for u in edges}
    split, degree = defaultdict(set), Counter()
    for u in sorted(edges):
        for path in outgoing[u]:
            v = -1 if path[-1] in owners else path[-1]
            split[u].add((v, degree[v] // 3))
            degree[v] += 1
    all_inputs = set().union(*records.values())
    counts = Counter(second=len(terminals) - first_count)
    counts["loops"] = sum(a[-1] == b[-1] for a, b in (outgoing[u] for u in edges))
    # When two lists leave the same edges, the proposed cuts are
    # identical. Test the union of vertices reachable after these cuts.
    @cache
    def checked(valid):
        union, stats = set(), Counter()
        for chosen in subsets(valid):
            if not chosen:
                continue
            endpoints = set().union(*(next_kept[u] for u in chosen))
            q = endpoints - owners
            w = (endpoints & owners) - chosen
            incident = set().union(*(split[u] for u in chosen))
            assert len(q) <= len(incident)
            covered = {rep[u] for u in chosen | w}
            local = set().union(*(records[u] for u in chosen))
            assert covered == local
            # Also charge representatives for edges discarded by this list.
            for face in (local, all_inputs):
                cut = (face - covered) | (q & real) | w
                assert cut <= real
                assert len(cut) + len(chosen) <= len(face) + len(incident)
                union.update(reachable(pred, face, cut))
                stats["cuts"] += 1
                stats["positive"] += len(chosen) > len(incident)
                stats["outside_owner"] += bool(w)
                stats["formal"] += bool(q - real)
        return union, stats

    for taps in [()] + [(v,) for v in real] + list(combinations(real, 2)) + [(min(raw - 1, 8),) * 2]:
        enlarged = set()
        for v in taps:
            outside = ancestors[v] - retained
            if v in retained:
                enlarged.add(v)
            else:
                enlarged.update(outside & inputs)
                enlarged.update(w for z in outside for w in pred[z] if w in retained)
        assert len(enlarged) <= (3 * h + 1) * len(taps)
        assert reachable(pred, inputs, enlarged).isdisjoint(taps)
        for x in inputs - retained - enlarged:
            assert reachable(pred, {x}, set()).isdisjoint(taps)
        for owner, private in groups.items():
            for x, y in combinations(private, 2):
                if enlarged.isdisjoint(initial[x][:-1] + initial[y][:-1]):
                    assert reachable(pred, {x, y}, {owner} & real).isdisjoint(taps)
                    counts["pairs"] += 1

        def clear(u, use_record):
            sources = records[u] if use_record else {rep[u]}
            return (all(enlarged.isdisjoint(initial[x]) for x in sources)
                    and all(enlarged.isdisjoint(path[:-1]) for path in outgoing[u]))

        valid = {u for u in edges if clear(u, True)}
        targets, stats = checked(frozenset(valid))
        assert targets.isdisjoint(taps)
        counts.update(stats)
        # Control for omitting the initial check on recorded successors.
        if taps == (8,):
            loose = {u for u in edges if clear(u, False)}
            if loose:
                ends = set().union(*(next_kept[u] for u in loose))
                kept = {rep[v] for v in loose | (ends & owners)}
                wrong_cut = (all_inputs - kept) | ((ends - loose) & real)
                if not reachable(pred, all_inputs, wrong_cut).isdisjoint(taps):
                    counts["shortcut_failures"] += 1
    return counts


def check_lifts():
    total = Counter()
    for repeat, shared, chain in product((False, True), (False, True), (5, 14, 20)):
        total.update(lift_test(*fixture(repeat, shared, chain)))
    # One terminal owns several raw inputs, with a parallel wire upstream.
    total.update(lift_test(4, [()] * 4 + [(0, 0), (1, 2), (4, 5), (6, 3)], h=8))
    print("lift checks", sorted(total.items()))
    for field in ("second", "loops", "pairs", "cuts", "formal", "outside_owner",
                  "positive", "shortcut_failures"):
        assert total[field] > 0, field


def check_walks():
    # Two loops, a parallel pair and a degree-two vertex. A dart's
    # low bit is its end of the edge. In particular the loop ends differ.
    tail = (0, 0, 0, 1, 0, 1, 1, 2, 2, 3, 3, 3, 3, 1)
    edges = frozenset(range(len(tail) // 2))
    darts = range(len(tail))
    delta = max(Counter(tail).values())
    length = 3

    def degree(f):
        return Counter(tail[d] for d in darts if d // 2 in f)

    @cache
    def extensions(f, u, steps):
        if not steps:
            return {(): Fraction(1)}
        opts = [d for d in darts if d // 2 in f and d != (u ^ 1) and tail[d] == tail[u ^ 1]]
        return {(d,) + suffix: mass / len(opts) for d in opts
                for suffix, mass in extensions(f, d, steps - 1).items()}

    def support(path):
        return {d // 2 for d in path}

    counts = Counter()
    original = degree(edges)
    for deleted in subsets(edges):
        f = edges - deleted
        while f:
            deg = degree(f)
            peeled = frozenset(e for e in f if min(deg[tail[2*e]], deg[tail[2*e+1]]) >= 2)
            if f == peeled:
                break
            f = peeled
        current = degree(f)
        assert sum(original[v] - current[v] for v in current) <= 2 * len(deleted)
        assert len(f) - len(current) >= len(edges) - len(original) - len(deleted)
        if not f:
            continue
        counts["cores"] += 1
        column = Counter()
        for u in darts:
            if u // 2 not in f:
                continue
            law = extensions(f, u, length)
            assert sum(law.values()) == 1
            for seq, mass in law.items():
                column[tail[seq[-1] ^ 1]] += mass
                ratio = Fraction(1)
                changes = 0
                for d in seq:
                    v = tail[d]
                    changes += current[v] != original[v]
                    ratio *= Fraction(current[v] - 1, original[v] - 1)
                assert extensions(edges, u, length)[seq] == mass * ratio
                assert ratio * delta**changes >= 1
                counts["ratios"] += 1
        assert column == current

    # Full, equal-length walks, counted by their distinct dart lists.
    groups = defaultdict(list)
    for d in darts:
        for rest in extensions(edges, d, length - 1):
            seq = (d,) + rest
            ends = (tail[d], tail[seq[-1] ^ 1])
            groups[ends].append(support(seq))
            for old in subsets(edges):
                fresh = support(seq) - old
                if fresh:
                    gain = len(fresh) - len(set(degree(fresh)) - set(degree(old)) - set(ends))
                    assert gain >= 1
                    counts["increments"] += 1
    for alternatives in groups.values():
        for a, b, c in combinations(alternatives, 3):
            union = a | b | c
            assert len(union) > len(degree(union))
            counts["triples"] += 1
    assert min(counts[name] for name in ("cores", "ratios", "increments", "triples")) > 0
    print("walk checks", sorted(counts.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    menu_test()
    check_lifts()
    check_walks()
