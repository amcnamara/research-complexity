"""Exhaustive checks of the subcube, pair obstruction, and (6)."""
from itertools import product
from random import Random


def check_maps():
    # Variables 0..3 followed by constants 0 and 1.
    yes, no = [3, 12], [5, 10, 9, 6]
    vals = {x: [(x >> i) & 1 for i in range(4)] + [0, 1] for x in yes + no}

    def read(x, slots):
        on = [vals[x][i] for i in slots]
        sums = [a+b for a, b in zip(on[::2], on[1::2])]
        return 2 in sums, sum(s > 0 for s in sums)

    kept = tests = 0
    for slots in product(range(6), repeat=6):
        tests += 1
        if any(read(x, slots)[0] != (x in yes) for x in yes + no):
            continue
        kept += 1
        overlap = sum(4 not in pair for pair in zip(slots[::2], slots[1::2]))
        assert overlap >= 2
        total = sum(read(x, slots)[1] for x in yes)
        for a, b in zip(no[::2], no[1::2]):
            assert read(a, slots)[1] + read(b, slots)[1] == total + overlap
            assert max(read(x, slots)[1] for x in [a, b]) > min(read(x, slots)[1] for x in yes)
    assert kept
    print("three pairs, maps, correct on layer, reversed", tests, kept, kept)

    # A gate depending on two other pairs is frozen. Vary four free
    # pairs in complementary halves and independently randomize dead slots.
    rng = Random(9304)
    for _ in range(1000):
        pins = [(i, i+1) for i in range(0, 12, 2)]
        pins += rng.choices(pins, k=4)
        pins += [(12, rng.randrange(15)) for _ in range(12)]
        rng.shuffle(pins)
        f, g = rng.randrange(2), rng.randrange(2)
        base = [f, 1-f, g, 1-g]
        rows = [[1, 0]*4, [0, 1]*4, [1]*4+[0]*4, [0]*4+[1]*4]
        counts = []
        for tail in rows:
            data = base + tail + [0, 1, f & g]
            counts.append(sum(data[a] | data[b] for a, b in pins))
        assert sum(counts[:2]) >= sum(counts[2:])+4
        assert max(counts[:2])//2 > min(counts[2:])//2
    print("seeded extra-gate cases", 1000)


def panel():
    # Five grandparents on a path with one two-edge arm apiece.
    # Use the cubic cycle-plus-matching completion and exchange scheme
    # of ../l2-residual/span.py. The matrix and the witnesses differ.
    m = 5
    tree = [(i, i+1) for i in range(m-1)]
    edges = tree.copy()
    for i in range(m):
        edges += [(i, m+i), (m+i, 2*m+i)]
    z = 3*m
    spare = len(edges)
    edges += [(z, z+1), (z+2, z+3), (z+3, z+4), (z+4, z+5)]
    core = z+6
    need = [u for u in range(core) for _ in range(4-sum(u in e for e in edges))]
    h = len(need)
    assert h % 2 == 0
    edges += [(u, core+i) for i, u in enumerate(need)]
    edges += [(core+i, core+(i+1) % h) for i in range(h)]
    edges += [(core+i, core+i+h//2) for i in range(h//2)]
    v = core+h
    vs = range(v)
    star = [[i for i, e in enumerate(edges) if u in e] for u in vs]
    assert all(len(s) == 4 for s in star)
    assert len({frozenset(e) for e in edges}) == 2*v
    full = (1 << 16)-1

    def row(on):
        return [1 << sum((e in on) << j for j, e in enumerate(star[w])) for w in vs]

    def column(on, odd):
        # Solve the offset equation at a charge away from the tree.
        parent = {v-1: None}
        order = [v-1]
        for w in order:
            for e in star[w]:
                a, b = edges[e]
                u = a+b-w
                if u not in parent:
                    parent[u] = e
                    order.append(u)
        assert len(order) == v
        offset = set()
        for w in order[:0:-1]:
            if (sum(e in offset for e in star[w]) & 1) != (w == odd):
                offset.add(parent[w])
        assert all((sum(e in offset for e in star[w]) & 1) ==
                   ((w == odd) ^ (w == v-1)) for w in vs)
        return [sum(1 << x for x in range(16)
                    if (sum((e in offset) ^ ((e in on) and (x >> j & 1))
                            for j, e in enumerate(star[w])) & 1) == (w == v-1))
                for w in vs]

    def subset(a, b):
        return all(not x & ~y for x, y in zip(a, b))

    def size(y):
        return sum(x.bit_count() for x in y)

    def first(x):
        return x & -x

    base = [1]*v
    for i in range(m):
        deg = sum(i in e for e in tree) + 1
        base[i] = sum(1 << x for x in range(1 << deg) if x.bit_count() % 2 == (i == 0))
    base[z+2:z+6] = [3, 5, 3, 3]
    for i in range(core, v):
        base[i] = (1 << (1+min(7, 4*v-size(base)))) - 1
    assert size(base) == 4*v
    yes = no = exchanges = 0
    for slots in product(range(2), repeat=2*m):
        y = base.copy()
        for i, (b, c) in enumerate(zip(slots[::2], slots[1::2])):
            y[m+i] |= b << 3
            y[2*m+i] |= c << 1
        assert size(y) == 4*v + sum(slots)
        const = y.copy()
        wires = [[0]*v for _ in range(4)]
        match = next((i for i in range(m) if slots[2*i] and slots[2*i+1]), None)
        if match is not None:
            yes += 1
            e = spare
            u, w = edges[e]
            const[u] = const[w] = 0
            wires[0][u] = wires[2][w] = 1
            wires[1][u] = wires[3][w] = 2
            on = set(range(match)) | {m-1+2*match, m+2*match}
            rows = row(on), row(on | {e})
            target = column({e}, u)
        else:
            no += 1
            slopes = set(range(m-1))
            for i in range(m):
                slopes.add(m-1+2*i)
                if slots[2*i]:
                    slopes.add(m+2*i)
            target = column(slopes, 0)
            assert subset(y, target)
            e = spare+2
            u, w = edges[e]
            const[u] = const[w] = 0
            wires[1][u], wires[2][w] = y[u], y[w]
            wires[0][u] = (1 << 1) | (1 << 5)
            wires[3][w] = (1 << 3) | (1 << 7)
            rows = row({e-1}), row(set(range(m-1)) | {e, e+1})
            for i in range(m):
                if all(rr[i] & y[i] for rr in rows):
                    continue
                exchanges += 1
                assert rows[0][i] != rows[1][i]
                for pool, a, b in [(y[i], 2, 1), (full ^ y[i], 0, 3)]:
                    x0, x1 = [rr[i] & pool for rr in rows]
                    x0 = x0 or first(pool ^ x1)
                    x1 = x1 or first(pool ^ x0)
                    wires[a][i], wires[b][i] = x0, x1
                const[i] ^= wires[2][i] | wires[1][i]
        columns = {6: target, 9: column({e}, w), 3: column(set(), w), 12: column(set(), u)}
        for i in vs:
            occupied = const[i]
            for wire in wires:
                assert not occupied & wire[i]
                occupied |= wire[i]
        for src in range(16):
            out = const.copy()
            for j in range(4):
                if src >> j & 1:
                    out = [x | b for x, b in zip(out, wires[j])]
            if src in [5, 10, *columns]:
                assert size(out) == size(y)
            if src == (6 if match is None else 5):
                assert out == y
            for idx, rr in zip([5, 10], rows):
                if src & idx == idx:
                    assert subset(rr, out)
            for idx, col in columns.items():
                if not src & ~idx:
                    assert subset(out, col)
    print("host order, yes, no, exchanges, tied raw images, closure checks",
          v, yes, no, exchanges, (yes+no)*6, (yes+no)*16)


if __name__ == "__main__":
    check_maps()
    panel()
