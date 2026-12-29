"""Finite checks of the identities, with no circuit optimizer or external data."""

from itertools import product


def subsets(seq):
    return (set(x for x, b in zip(seq, bits) if b)
            for bits in product(range(2), repeat=len(seq)))


def local_cross(cross, f, g):
    return {x: y for x, y in enumerate(f)
            if x not in cross and y and g[y] == x}


def names():
    ys = set(range(4))
    functions = list(product(ys, repeat=4))
    count = 0
    for cross in subsets([1, 2, 3]):
        for f in functions:
            for g in functions:
                steps = local_cross(cross, f, g)
                i, o = {0, *steps.values()}, cross | steps.keys()
                assert len(steps) == len(i) - 1 == len(o) - len(cross)
                assert len(i ^ o) + len(cross) == 1 + 2 * len(o - i)
                loops = ys - (i | o)
                assert ys - i - loops == o - i
                if len(cross) <= 1:
                    assert bool(i ^ o) == (not cross or bool(o - i))
                count += 1
    print("local proposal and crossing triples", count)


def mutual(s, p):
    return {x: y for x, y in s.items() if p[y] == x}


def incidences(vs, edges):
    small, large = set(edges), set(edges.values())
    assert len(small) == len(large)
    return large - small, small - large - {0}, vs - (small | large)


def bank(vs, edges, sinks, sources, isolated):
    # Ordinary labels stand for old names, and 4+v for either bank side.
    base = {v: v + 4 for v in sinks}
    base.update({v + 4: v for v in sources})
    base.update({y + 4: x + 4 for x, y in edges.items()})
    base.update({v + 4: v + 4 for v in isolated})
    bs = {v + 4 for v in vs}
    assert set(base) == sinks | (bs - {4})
    assert set(base.values()) == sources | bs
    assert len(base) == len(set(base.values()))
    reverse = {v: u for u, v in base.items()}
    for w in sinks | sources:
        shift = base.copy()
        shift[4] = shift.pop(w + 4)
        assert set(shift) == (sinks | bs) - {w + 4}
        assert set(shift.values()) == sources | bs
        assert reverse[shift[4]] == w + 4
        for v in sinks | sources:
            assert (shift[4] == base[v + 4]) == (v == w)


def overlay(vs, edges, sinks, sources, pairs, mode):
    # Rename root v by v, and the private vertex y at root v by 4 + 4*v + y.
    universe = set(range(20))
    s, p = ({x: x for x in universe} for _ in range(2))
    assigned_out, assigned_in = set(), set()

    def join(x, y):
        assert x not in assigned_out and y not in assigned_in
        assigned_out.add(x)
        assigned_in.add(y)
        s[x], p[y] = y, x

    def tag(v, y):
        return 4 + 4 * v + y

    for x, y in edges.items():
        join(x, y)
    for x, y in pairs:
        join(tag(x, y), tag(y, x))
    expected_sinks, expected_sources = set(), set()
    misses = 0
    for v in sinks | sources:
        cross = {b for a, b in pairs if a == v} | {a for a, b in pairs if b == v}
        if mode == "sparse":
            steps = {}
        elif mode == "broken":
            steps = local_cross(cross, (2, 2, 0, 1), (3, 3, 0, 1))
        else:
            steps = {y: y for y in vs - {0} - cross}
            if cross:
                steps[0] = min(cross)
        arcs = [(v, tag(v, 0))]
        arcs += [(tag(v, x), tag(v, y)) for x, y in steps.items()]
        for x, y in arcs:
            join(x, y) if v in sinks else join(y, x)
        i, o = {0, *steps.values()}, cross | steps.keys()
        misses += len(o - i)
        if v in sources:
            i, o = o, i
        expected_sinks.update(tag(v, y) for y in i - o)
        expected_sources.update(tag(v, y) for y in o - i)

    actual = mutual(s, p)
    assert s[0] != 0 and p[0] == p[s[0]] == 0
    assert set(actual.items()) == {(x, s[x]) for x in assigned_out} | {
        (x, x) for x in universe - assigned_out - assigned_in
    }
    t, a, _ = incidences(universe, actual)
    assert (t, a) == (expected_sinks, expected_sources)
    assert len(t | a) + 2 * len(pairs) == len(sinks | sources) + 2 * misses
    projection = {(x - 4) // 4 for x in t | a}
    assert projection and projection <= sinks | sources
    if mode == "minimal" and len({w for pair in pairs for w in pair}) == 2 * len(pairs):
        assert projection == (sinks | sources) - {w for pair in pairs for w in pair}


def small_graphs():
    vs = set(range(4))
    maps = [dict(enumerate(z)) for z in product(vs, repeat=4)]
    graphs = overlays = moved = excess = 0
    for s, p in product(maps, repeat=2):
        if p[0] or not s[0] or p[s[0]]:
            continue
        edges = mutual(s, p)
        t, a, isolated = incidences(vs, edges)
        bank(vs, edges, t, a, isolated)
        graphs += 1
        moved += len(t | a)
        for b in subsets(list(product(t, a))):
            # The rectangular extension, including a column for the distinguished row.
            rect = [(0, 4)] + [(y, x) for x, y in edges.items()]
            rect += [(x, x) for x in isolated] + [(y, x) for x, y in b]
            if len({w for pair in b for w in pair}) == 2 * len(b):
                cols, rows = {x for _, x in rect}, {y for y, _ in rect}
                assert len(rect) == len(cols) == len(rows)
                assert (vs | {4}) - cols == t - {x for x, _ in b}
                assert vs - rows == a - {y for _, y in b}
            else:
                excess += 1
            for mode in ("minimal", "sparse", "broken"):
                overlay(vs, edges, t, a, b, mode)
                overlays += 1
    print("valid width-two graphs, reassignments, overlays, overfull relations",
          graphs, moved, overlays, excess)


if __name__ == "__main__":
    names()
    small_graphs()
