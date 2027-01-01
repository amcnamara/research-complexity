"""Adverse configurations for physical and projected pairs.
Use integer masses and divide by total mass to obtain actual prices.
"""
from collections import Counter, defaultdict
from itertools import combinations, product


def price(law):
    out = Counter()
    for t, mass in law.items():
        for e in combinations(t, 2):
            out[e] += mass
    return out


def incidental(extra):
    # Each named coordinate belongs to a forced atom. Extra disjoint
    # atoms allow support of unbounded length. The central triangle 012
    # uses three observed edges but cannot receive any mass.
    spokes = [(0, 1, 3), (0, 2, 4), (1, 2, 5)]
    atoms = spokes + [(i, i+1, i+2) for i in range(6, 6+3*extra, 3)]
    names = [(0, 3), (0, 4), (1, 5)] + [t[:2] for t in atoms[3:]]
    w = price(dict.fromkeys(atoms, 1))
    available = [t for t in combinations(range(6+3*extra), 3)
                 if all(w[e] > 0 for e in combinations(t, 2))]
    assert set(available) == set(atoms) | {(0, 1, 2)}
    # Maximize a named edge reading on the simplex of their unit vectors.
    # The price face has the simplex on the forced atoms as a subface.
    for t, e in zip(atoms, names):
        assert [a for a in available if set(e) <= set(a)] == [t]
        assert w[e] == 1
    # Summing those readings cuts off the incidental triangle.
    assert sum(w[e] for e in names) == len(atoms)
    assert all(sum(set(e) <= set(t) for e in names) == int(t in atoms)
               for t in available)
    # Every edge direction of the simplex compares two frequencies.
    # At this new price the maximizing face is the entire simplex.
    for i, j in combinations(range(len(atoms)), 2):
        def value(t):
            return int(set(names[i]) <= set(t)) - int(set(names[j]) <= set(t))
        assert (value(atoms[i]), value(atoms[j])) == (1, -1)
    return len(atoms)


def trade():
    laws = [{(a, b+2, c+4): 1 for a, b, c in product(range(2), repeat=3)
             if (a+b+c) % 2 == z} for z in range(2)]
    assert laws[0].keys().isdisjoint(laws[1])
    assert price(laws[0]) == price(laws[1])
    # All eight can coexist in a third representation of the same price.
    assert price(laws[0] | laws[1]) == Counter({e: 2*m for e, m in price(laws[0]).items()})


def blocks(steps, expect_incidental):
    u, k = 24, 2
    bank = range(u)
    who, graph = {}, set()
    for x, a in product(range(4), steps):
        sides = [range(k*p, k*(p+1)) for p in (x, x+a, x+2*a)]
        es = set()
        for t in product(*sides):
            assert t not in who
            who[t] = (x, a)
            es.update(combinations(enumerate(t), 2))
        assert graph.isdisjoint(es)
        graph.update(es)
    all_tri = {t for t in product(bank, repeat=3)
               if graph.issuperset(combinations(enumerate(t), 2))}
    assert set(who) <= all_tri
    if expect_incidental:
        assert all_tri - set(who)
        return len(all_tri)-len(who)
    assert all_tri == set(who)
    profiles = Counter()
    fibers = Counter()
    for t, v in product(all_tri, repeat=2):
        if t == v:
            continue
        mask = tuple(int(a != b) for a, b in zip(t, v))
        last = mask.index(1)
        rest = tuple((a, b) for i, (a, b) in enumerate(zip(t, v)) if i != last)
        fibers[mask, rest] += 1
        profiles[mask] += 1
    assert len(profiles) == 7 and max(fibers.values()) <= k*k
    for mask, count in profiles.items():
        assert count*u*(u-1) <= u**3*(u-1)**sum(mask) * k*k
    # Several marks can nominate the same block to delete.
    marks = list(combinations(sorted(all_tri), 2))[::29]
    deleted = {who[t] for t, _ in marks}
    kept = {t for t in all_tri if who[t] not in deleted}
    assert len(deleted) < len(marks) and not any(t in kept and v in kept for t, v in marks)
    return len(all_tri), sum(profiles.values()), len(fibers)


def contact():
    # Nine bits, one in each bank for each column, with two copies per sign.
    labels = list(product(range(3), range(3), (-1, 1), range(2)))
    ids = range(len(labels))
    pairs = list(combinations(ids, 2))
    tight, aligned = [], []

    def edge(e):
        (i, a, r, _), (j, b, s, _) = map(labels.__getitem__, e)
        if (i, a) == (j, b):
            return -2 if r != s else 4
        return 1 if i == j else int(r != s)*2

    def coord(e, j):
        (i, a, r, _), (k, b, s, _) = map(labels.__getitem__, e)
        return r*s*int(i == 0 and k == 1 and a == b == j)

    def score(w):
        return tuple(sum(v*coord(e, i) for e, v in w.items()) for i in range(3))

    records = defaultdict(set)
    for t in combinations(ids, 3):
        data = [labels[i] for i in t]
        atoms = list(combinations(data, 2))
        zero = any(x[:2] == y[:2] and x[2] != y[2] for x, y in atoms)
        bank = len({x[0] for x in data}) == 3 and len({x[2] for x in data}) == 1
        val = sum(edge(e) for e in combinations(t, 2))
        assert val >= 0 and (val == 0) == (zero or bank)
        if zero:
            tight.append(t)
            assert score(price({t: 1})) == (0, 0, 0)
        if bank:
            aligned.append(t)
            records[tuple(x[1] for x in data)].add(score(price({t: 1})))
    assert len(records) == 27 and all(len(s) == 1 for s in records.values())

    # Distinct powers preserve all incident sets, hence all strict orders.
    w = price({t: 1 << i for i, t in enumerate(tight)})
    assert len(w) == len(pairs) == len(set(w.values()))
    assert min(w.values()) > 0 and score(w) == (0, 0, 0)
    # A coordinate ordering body therefore has one winner persisting
    # under tiny moves toward every signed pattern of three distinct bits.
    patterns = set()
    for t in combinations(ids, 3):
        data = sorted(labels[i] for i in t)
        if len({x[:2] for x in data}) == 3:
            patterns.add(tuple((i, a, s*data[0][2]) for i, a, s, _ in data))
    assert len(patterns) == 4*84
    ordered = sorted(w, key=w.get)
    assert all(2*w[a]+1 < 2*w[b] for a, b in zip(ordered, ordered[1:]))

    # Three disjoint atoms use non-designated copies. Their mean lies
    # in the relative interior of a price triangle, off each edge.
    reps = [tuple(labels.index((i, a, (-1)**a, 1)) for i in range(3)) for a in range(3)]
    single = [score(price({t: 1})) for t in reps]
    assert single == [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    y = price(dict.fromkeys(reps, 1))
    assert score(y) == (1, 1, 1)
    # The whole same face wins at y and at this strictly ordered price.
    near = Counter({e: 2*w[e]+y[e] for e in pairs})
    assert score(near) == (1, 1, 1)
    assert sorted(near, key=near.get) == ordered and min(near.values()) > 0
    assert len(set(near.values())) == len(pairs)
    for i, j in combinations(range(3), 2):
        assert (single[i][i]-single[i][j], single[j][i]-single[j][j]) == (1, -1)
    return len(tight), len(aligned), len(pairs), len(patterns)


if __name__ == "__main__":
    print("forced support lengths", [incidental(i) for i in (0, 1, 5, 32)])
    trade()
    print("triangles, ordered pairs, completion counts", blocks((0, 1, 3), False))
    print("extra triangles when a progression is present", blocks((0, 1, 2), True))
    print("tight triples, aligned triples, ordered edges, patterns", contact())
