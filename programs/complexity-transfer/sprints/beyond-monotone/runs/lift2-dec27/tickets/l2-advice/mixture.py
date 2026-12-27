"""Exact checks of the conditional distribution, without a distribution on full words."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb

# Petersen graph, charge at 0. A table is coded by its three-bit integer.
edges = ([(i, (i + 1) % 5) for i in range(5)]
         + [(i, i + 5) for i in range(5)]
         + [(5 + i, 5 + (i + 2) % 5) for i in range(5)])
indices = tuple(range(len(edges)))
vertices = set(range(10))
single = {v: [] for v in vertices}
star = (0, 4, 5)


def bit(x, e):
    return (x >> e) & 1


def table_reads(t, z):
    return any(bit(t, i) == z for i in range(3))


def initialize():
    for x in range(1 << len(edges)):
        bad = 1
        for e, (i, j) in enumerate(edges):
            if bit(x, e):
                bad ^= (1 << i) | (1 << j)
        if bad.bit_count() == 1:
            single[bad.bit_length() - 1].append(x)
    assert all(len(v) == 64 for v in single.values())


@cache
def patterns(J):
    """All projected bit masks, independently reconstructed from every allowed target."""
    adj = {v: set() for v in vertices}
    for e, (i, j) in enumerate(edges):
        if e not in J:
            adj[i].add(j)
            adj[j].add(i)
    left = vertices.copy()
    parts = []
    while left:
        piece = {left.pop()}
        todo = list(piece)
        while todo:
            new = left & adj[todo.pop()]
            piece.update(new)
            todo.extend(new)
            left -= new
        parts.append(piece)
    large = max(parts, key=len)
    assert 2 * len(large) > len(vertices)
    mask = sum(1 << e for e in J)
    sets = [{x & mask for x in single[v]} for v in large]
    assert all(s == sets[0] for s in sets)
    return frozenset(sets[0])


def consistency():
    states = maps = constrained = 0
    for k in range(5):
        for selection in combinations(indices, k):
            J = frozenset(selection)
            Q = patterns(J)
            states += 1
            constrained += len(Q) < 2 ** k
            for e in J:
                hist = defaultdict(int)
                for z in Q:
                    hist[z & ~(1 << e)] += 1
                assert set(hist) == patterns(J - {e})
                assert len(set(hist.values())) == 1
                maps += 1
    print("sets, constrained sets, uniform one-step restrictions:", states, constrained, maps)


def law(c, b, test, refine):
    """Pins c map edges to (table, read bit). Keep all flat locations and values
    and the visible tables on test. All omitted nonflat tables are iid uniform.
    A refined outcome additionally records the virtual bits on test.
    """
    C = frozenset(c)
    T = frozenset(test)
    assert not C & T
    fixed = sum(1 << e for e in C)
    q = sum(c[e][1] << e for e in C)
    assert q in patterns(C) and all(table_reads(*pair) for pair in c.values())
    flats = {e: c[e][0] for e in C if c[e][0] in (0, 7)}
    slots = b - len(flats)
    out = defaultdict(Fraction)
    for sel in combinations(sorted(set(indices) - C), slots):
        F = frozenset(sel)
        scope = C | F | (T if refine else set())
        space = [z for z in patterns(scope) if z & fixed == q]
        assert space
        free = sorted(T - F)
        mass = Fraction(1, comb(len(edges) - len(C), slots) * len(space) * 6 ** len(free))
        for z in space:
            all_flats = flats | {e: 7 * bit(z, e) for e in F}
            desc = tuple(sorted(all_flats.items()))
            for nonflat in product(range(1, 7), repeat=len(free)):
                tables = all_flats | dict(zip(free, nonflat))
                visible = tuple(tables[e] for e in test)
                pin = tuple(bit(z, e) for e in test) if refine else ()
                if refine:
                    assert all(table_reads(t, u) for t, u in zip(visible, pin))
                out[desc, visible, pin] += mass
    assert sum(out.values()) == 1
    return dict(out)


def check(c, b, test):
    """Compare the old law with the joint law and all conditional child laws."""
    before = law(c, b, test, False)
    joint = law(c, b, test, True)
    marginal = defaultdict(Fraction)
    children = defaultdict(lambda: defaultdict(Fraction))
    for (desc, t, q), p in joint.items():
        marginal[desc, t, ()] += p
        children[t, q][desc, (), ()] += p
    assert before == marginal
    for (t, q), counts in children.items():
        mass = sum(counts.values())
        pinned = c | dict(zip(test, zip(t, q)))
        assert law(pinned, b, (), False) == {z: p / mass for z, p in counts.items()}
    # Does every compatible tuple occur? Use tests with sufficient flat slots.
    C, T = set(c), set(test)
    if b - sum(t in (0, 7) for t, _ in c.values()) >= len(test):
        valid = [x for x in patterns(frozenset(C | T))
                 if all(bit(x, e) == c[e][1] for e in c)]
        compatible = {tables for tables in product(range(8), repeat=len(test))
                      if any(all(table_reads(t, bit(x, e)) for e, t in zip(test, tables))
                             for x in valid)}
        assert {t for _, t, _ in before} == compatible
    print("pins, total flats, test, joint outcomes, children:",
          len(c), b, test, len(joint), len(children))
    return before


def probes():
    empty = check({}, 2, (0, 4))
    check({0: (1, 0)}, 2, (4,))
    check({0: (7, 1)}, 2, (4, 5))
    check({0: (1, 0), 4: (3, 0)}, 1, (5,))
    # The threshold for one specified table to be nonflat grows from 13/15
    # to 1 when pinning it to a nonflat child. 'Any flat' is already certain.
    mass = sum(p for (_, t, _), p in empty.items() if t[0] not in (0, 7))
    assert mass == Fraction(13, 15)
    assert all(len(desc) == 2 for desc, _, _ in empty)
    # Conditioning just on tables 0 and 4 being fixed nonflat tables, their
    # virtual bits stay random. Fixing both virtual bits subsequently to zero
    # forces any flat third edge of the charged star to one.
    weights = []
    for x, y in product(range(2), repeat=2):
        data = law({0: (1, x), 4: (3, y)}, 1, (5,), False)
        p = sum(p for (_, t, _), p in data.items() if t == (7,))
        weights.append(13 * p)
    assert weights == [1, 0, 0, 1]
    assert sum(weights) / 4 == Fraction(1, 2)
    print("nonflat mass, flat third bit means given virtual pair:", mass, weights)
    # The parity of all table cells can always be flipped away from a test
    # without changing any flat pattern. A nonflat triple and its complement
    # have opposite parity and are both nonflat.
    assert set(7 ^ t for t in range(1, 7)) == set(range(1, 7))
    assert all((t.bit_count() + (7 ^ t).bit_count()) % 2 == 1 for t in range(1, 7))
    assert all((t.bit_count() - (t ^ (1 << i)).bit_count()) % 2
               for t in range(8) for i in range(3))
    assert {tuple(bit(z, e) for e in star) for z in patterns(frozenset(star))} == {
        x for x in product(range(2), repeat=3) if sum(x) % 2}
    print("one-cell parity changes: 24; nonflat balancing choices: 6")


if __name__ == "__main__":
    initialize()
    consistency()
    probes()
