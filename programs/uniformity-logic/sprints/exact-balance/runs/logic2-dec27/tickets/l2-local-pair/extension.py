"""Controls for the joint projection. Run with python3 -B extension.py."""

from collections import Counter

from pairs import (bits, cycle, join, layers, matching, ordinary, table, theta,
                   union)


def graph(n, edges):
    g = [set() for _ in range(n)]
    for e in edges:
        join(g, *e)
    assert all(len(ns) <= 3 for ns in g)
    return g


def cycles_at(g, r):
    """Lengths through eight of simple cycles containing r."""
    lengths = set()

    def extend(path):
        for u in g[path[-1]]:
            if u == r and len(path) >= 3:
                lengths.add(len(path))
            elif u not in path and len(path) < 8:
                extend(path + (u,))

    extend((r,))
    return lengths


def contacts(g):
    lengths = [cycles_at(g, v) for v in range(len(g))]
    defects = {v for v, ns in enumerate(g)
               if len(ns) == 1 or lengths[v] & {3, 5}
               or (len(ns) == 2 and 4 in lengths[v])}
    near = defects.copy()
    for _ in range(2):
        near.update({w for v in near for w in g[v]})
    return lengths, defects, {v for v in near if lengths[v] & {7, 8}}


def examine(g):
    lengths, defects, charged = contacts(g)
    pad = cycle(23)
    books = [{}, {}, {}]
    common = {ordinary(pad, 0, books),
              ordinary(union(matching(16), pad), 0, books)}
    padded = union(g, pad)
    checks = Counter()
    for r, ns in enumerate(g):
        assert r not in ns and len(ns) <= 3 and all(r in g[w] for w in ns)
        if not ns:
            continue
        a, b, c, d = layers(g, r)
        # Compute, from scratch, which third-layer sites each first step reaches.
        reach = [{x for u in g[t] & b for x in g[u] & c} for t in a]
        lateral = [(x, y) for x in c for y in g[x] & c]
        sat = [w for w in d if g[w] <= c]
        if 7 not in lengths[r]:
            for x, y in lateral:
                assert any({x, y} <= branch for branch in reach)
                checks["shared7"] += 1
        if 8 not in lengths[r]:
            for w in sat:
                assert any(g[w] <= branch for branch in reach)
                checks["shared8"] += 1
        theory = ordinary(padded, r, books)
        twin = len(ns) == 3 and any(v != r and g[v] == ns for v in b)
        if not ({r} | a | b) & defects and not twin:
            if lateral:
                assert theory in common
            if sat and theory not in common:
                assert any(b <= g[x] for x in c)
                checks["cover"] += 1
        if r in charged:
            checks["charged"] += 1
        if lateral and sat and theory not in common:
            checks["both_other"] += 1
            if twin:
                checks["twin"] += 1
    return checks


def twin_graph():
    g = graph(12, [(x, a) for x in (0, 1) for a in (2, 3, 4)] +
              [(2, 5), (3, 6), (5, 7), (7, 8), (8, 6),
               (5, 9), (9, 10), (10, 11), (11, 6)])
    g = union(g, cycle(9))
    join(g, 4, 12)
    return g


def shared():
    return graph(7, [(0, 1), (1, 2), (1, 3), (2, 4), (3, 5),
                     (4, 5), (4, 6), (5, 6)])


def pentagons(n):
    g = union(*[cycle(5) for _ in range(n)])
    for v in range(5, 5*n, 5):
        join(g, v-3, v)
    return g


def mixed(n):
    # A bridge path of length three keeps the first theta three steps
    # from the pentagons. Later bridges connect the short internal sites.
    g = union(pentagons(n), [set(), set()], *[theta(3, 4, 4) for _ in range(n)])
    join(g, 5*n-3, 5*n)
    join(g, 5*n, 5*n+1)
    join(g, 5*n+1, 5*n+4)
    for start in range(5*n+2, len(g)-10, 10):
        join(g, start+3, start+12)
    return g


def lift(g, twist):
    n = len(g)
    assert twist[1] in g[twist[0]]
    return graph(2*n, [(x+s*n, y+(s ^ int((x, y) == twist))*n)
                       for s in range(2) for x, ns in enumerate(g)
                       for y in ns if x < y])


def switches():
    g = union(theta(3, 4, 4), [set()])
    join(g, 4, 10)
    base = union(g, g, cycle(9))
    pad = cycle(23)
    assert bits(g, 4)[1:] == (1, 1)
    assert 4 in contacts(g)[2]
    lengths = contacts(g)[0]
    assert all(not ({3, 4, 5, 6} & c) for c in lengths)
    for e, pair in [((0, 2), (0, 1)), ((0, 7), (1, 0)), ((0, 4), (0, 0))]:
        h = lift(g, e)
        new_lengths, _, new_charge = contacts(h)
        assert all(ls <= lengths[v % len(g)] for v, ls in enumerate(new_lengths))
        assert all(v % len(g) in contacts(g)[2] for v in new_charge)
        for r in (4, 15):
            assert bits(h, r)[1:] == pair
        for i in range(4):
            books = [{}, {}, {}]
            empty = [set() for _ in range(i)]
            original = union(base, empty)
            changed = union(h, cycle(9), empty)
            for r in range(len(original)):
                assert ordinary(original, r, books) == ordinary(changed, r, books)
            assert ordinary(original, 4, books) not in {
                ordinary(union(pad, empty), 0, books),
                ordinary(union(matching(16), pad, empty), 0, books)}
        print("twist", e, "bits at both copies", pair)


if __name__ == "__main__":
    twins = twin_graph()
    assert not contacts(twins)[1]
    for i in range(4):
        env = union(cycle(23), [set() for _ in range(i)])
        books = [{}, {}, {}]
        common = {ordinary(env, 0, books),
                  ordinary(union(matching(16), env), 0, books)}
        for v in (0, 1):
            assert bits(twins, v)[1:] == (1, 1)
            assert ordinary(union(twins, env), v, books) not in common
    assert bits(shared(), 0)[1:] == (1, 1) and not contacts(shared())[2]
    chain = pentagons(41)
    assert len(contacts(chain)[1]) == 205 and not contacts(chain)[2]
    family = mixed(8)
    lengths, defects, charged = contacts(family)
    assert len(defects) == 40 and sum(7 in c for c in lengths) == 80
    assert not charged and sum(bits(family, r)[1:] == (1, 1)
                               for r in range(len(family))) == 48
    examples = list(table().values()) + [twins, shared(), chain, family, theta(2, 4, 4)]
    # Probe every possible single leaf attachment to these small components.
    more = []
    for g in examples:
        if len(g) > 30:
            continue
        for v, ns in enumerate(g):
            if len(ns) < 3:
                h = union(g, [set()])
                join(h, v, len(g))
                more.append(h)
    tests = Counter()
    for g in examples + more:
        tests.update(examine(g))
    assert all(tests[k] for k in ("shared7", "shared8", "twin", "charged", "cover"))
    print("graphs", len(examples + more), sorted(tests.items()))
    switches()
