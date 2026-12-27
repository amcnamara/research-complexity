"""Replay the two-edit cubic projection on whole source cubes. Python 3.12+."""

from collections import Counter, defaultdict
from itertools import combinations, product

TRIPLES = list(product(range(2), repeat=3))
ROWS = {
    "free": ("000", "100"),
    "pin": ("100", "111"),
    "sum": ("000", "110", "101"),
    "copy": ("000", "111"),
    "unused": ("000", "110"),
    "path": ("000", "110"),
    "rise": ("000", "110"),
    "fall": ("000", "110"),
}
EXTRA = {"rise": "010", "fall": "100"}
STATS = Counter()


def bit(x, i):
    return (x >> i) & 1


def boundary(edges, f):
    result = 0
    for i, (u, v) in enumerate(edges):
        if bit(f, i):
            result ^= (1 << u) ^ (1 << v)
    return result


def cuts(n, edges):
    """An odd set gives a certificate when all its boundary edges are deleted."""
    for y in range(1 << n):
        if y.bit_count() % 2:
            yield sum((bit(y, u) ^ bit(y, v)) << i
                      for i, (u, v) in enumerate(edges)), y


def odd_component(n, edges, x):
    parts = [{u} for u in range(n)]
    for i, (u, v) in enumerate(edges):
        if not bit(x, i):
            merged = parts[u] | parts[v]
            for j in merged:
                parts[j] = merged
    return any(len(c) % 2 for c in parts)


def graph_check(rows, values, cubic):
    ends = defaultdict(list)
    for w, (_, wires, _) in enumerate(rows):
        assert len(wires) == 3 if cubic else 1 <= len(wires) <= 3
        for i in wires:
            ends[i].append(w)
    assert set(ends) == set(range(len(values)))
    assert all(len(pair) == 2 and pair[0] != pair[1] for pair in ends.values())
    assert len(set(map(tuple, ends.values()))) == len(ends)
    return ends


def guest(n, edges, positive, witness):
    """Geometry is fixed. Wire values are addresses on yes and slopes on no."""
    values, rows = [], []

    def wire(value):
        values.append(value)
        return len(values) - 1

    def triangle(kind, outside):
        assert len(outside) == 3
        a = [values[i] for i in outside]
        if (kind == "sum") == positive:
            assert sum(a) % 2 == 0
        else:
            assert len(set(a)) == 1
        inside = []
        for j in range(3):
            pair = a[j] & a[(j + 1) % 3]
            if kind == "sum":
                inside.append(wire(pair if positive else 1))
            else:
                inside.append(wire(a[0] if positive else 1 - pair))
        for j in range(3):
            rows.append((kind, [outside[j], inside[j], inside[j-1]], None))
        if not positive and kind == "copy":
            STATS["idle copy triangles"] += int(not any(a))

    color = [wire(bit(witness, u) if positive else 1) for u in range(n)]
    ends = [[i] for i in color]
    for i, (u, v) in enumerate(edges):
        a = bit(witness, u if positive else i)
        b = bit(witness, v if positive else i)
        left, mid, right = wire(a), wire(a | b), wire(b)
        ends[u].append(left)
        ends[v].append(right)
        rows.append(("rise", [left, mid], i))
        rows.append(("fall", [mid, right], i))
    for group in ends:
        if len(group) == 4:
            middle = wire(values[group[0]] if positive
                          else values[group[0]] ^ values[group[1]])
            triangle("copy", group[:2] + [middle])
            triangle("copy", group[2:] + [middle])
        elif len(group) == 3:
            triangle("copy", group)
        else:
            rows.append(("free" if len(group) == 1 else "path", group, None))
    root = color[0]
    for leaf in color[1:]:
        parent = wire(values[root] ^ values[leaf] if positive else 1)
        triangle("sum", [parent, root, leaf])
        root = parent
    rows.append(("pin", [root], None))
    assert len(rows) + len(values) <= 30*n
    graph_check(rows, values, False)
    return rows, values


def host(rows, values, positive):
    """Make a simple cubic host with long paths, a chord and unused vertices."""
    ends = graph_check(rows, values, False)
    spare = int(not positive)

    def fresh(b):
        values.append(b)
        return len(values) - 1

    for e, (_, v) in ends.items():
        last = e
        for _ in range(1 + e % 4):
            nxt = fresh(values[e])
            rows.append(("path", [last, nxt], None))
            STATS["idle path vertices"] += int(not positive and not values[e])
            last = nxt
        inputs = rows[v][1]
        inputs[inputs.index(e)] = last

    # Two distant internal vertices use the same spare edge.
    a, b = rows[-1][1], rows[-9][1]
    assert set(a).isdisjoint(b)
    chord = fresh(spare)
    a.append(chord)
    b.append(chord)
    spokes = []
    for _, inputs, _ in rows:
        while len(inputs) < 3:
            e = fresh(spare)
            inputs.append(e)
            spokes.append(e)
    ring = [fresh(spare) for _ in spokes]
    assert len(ring) >= 3
    for j, e in enumerate(spokes):
        rows.append(("unused", [e, ring[j-1], ring[j]], None))
    ends = graph_check(rows, values, True)
    return rows, values, ends


def projected(rows, x):
    for kind, _, i in rows:
        active = i is not None and bit(x, i)
        codes = ROWS[kind] + ((EXTRA[kind],) if active else ())
        yield {tuple(map(int, code)) for code in codes}


def correction(rows, ends, charged):
    """Put the requested public charges on the actual host, including the ring."""
    need = [int(w in charged) ^ int(row[0] == "pin") for w, row in enumerate(rows)]
    order = [0]
    parents = {0: None}
    for u in order:
        for e in rows[u][1]:
            v = sum(ends[e]) - u
            if v not in parents:
                parents[v] = (u, e)
                order.append(v)
    assert len(order) == len(rows)
    offset = [0]*len(ends)
    for w in reversed(order[1:]):
        p, e = parents[w]
        offset[e] = need[w]
        need[p] ^= need[w]
    assert need[0] == 0
    return offset


def test(n, edges, label):
    odd_sets = list(cuts(n, edges))
    factors = [f for f in range(1 << len(edges))
               if boundary(edges, f) == (1 << n) - 1]
    shape = None
    yes = no = 0
    for x in range(1 << len(edges)):
        y = next((y for cut, y in odd_sets if cut & ~x == 0), None)
        f = next((f for f in factors if f & x == 0), None)
        positive = y is not None
        assert positive == (f is None) == odd_component(n, edges, x)
        rows, values, ends = host(
            *guest(n, edges, positive, y if positive else f), positive)
        word = list(projected(rows, x))
        if shape is None:
            shape = rows
            assert Counter(i for _, _, i in rows if i is not None) == Counter(
                {i: 2 for i in range(len(edges))})
            base = list(projected(rows, 0))
            pin = next(j for j, r in enumerate(rows) if r[0] == "pin")
            path = next(j for j, r in enumerate(rows) if r[0] == "path")
            charges = [{pin}, {path}, {len(rows) - 1}, {pin, path, len(rows) - 1}]
            tables = [(c, correction(rows, ends, c)) for c in charges]
        assert rows == shape
        assert all(len(z) in (2, 3) and base[w] <= z for w, z in enumerate(word))
        assert sum(map(len, word)) - sum(map(len, base)) == 2*x.bit_count()
        if positive:
            yes += 1
            for z, (kind, wires, _) in zip(word, rows):
                a = tuple(values[e] for e in wires)
                assert a in z
                if kind in EXTRA and a[0] != a[1]:
                    STATS[kind] += 1
        else:
            no += 1
            for charged, offset in tables:
                for w, (z, (_, wires, _)) in enumerate(zip(word, rows)):
                    bob = {a for a in TRIPLES if
                           sum(offset[e] ^ (values[e] & b)
                               for e, b in zip(wires, a)) % 2 == int(w in charged)}
                    assert len(bob) == 4 and z <= bob and len(bob - z) in (1, 2)
                    STATS["Bob rows"] += 1
    print(f"{label}: v={len(shape)} yes={yes} no={no}")
    return yes, no


def obstruction():
    # K4, incidence order by neighbor. Only vertex 0 is an idle sum.
    edges = list(combinations(range(4), 2))
    rows = [{"000", "110", "101"}, {"010", "110", "001"},
            {"000", "100", "011"}, {"000", "100", "011"}]
    stars = [[i for i, e in enumerate(edges) if w in e] for w in range(4)]
    best = 8
    for slopes, offsets in product(range(64), repeat=2):
        defect = []
        for w, star in enumerate(stars):
            bob = {"".join(map(str, a)) for a in TRIPLES if
                   sum(bit(offsets, e) ^ (bit(slopes, e) & b)
                       for e, b in zip(star, a)) % 2 == int(w == 1)}
            if not rows[w] <= bob:
                break
            defect.append(len(bob - rows[w]))
        else:
            best = min(best, max(defect))
    assert best == 5
    # The all-zero Alice word and this covered word disagree forward only at 1.
    assert [w for w, z in enumerate(rows) if "000" not in z] == [1]
    print("K4 idle sum: minimum maximum deletions", best)


if __name__ == "__main__":
    obstruction()
    test(2, [], "isolates")
    test(4, [(0, 1), (1, 2), (2, 3)], "path")
    assert test(4, [(0, j) for j in range(1, 4)], "star") == (7, 1)
    test(4, list(combinations(range(4), 2)), "K4")
    test(6, list(product(range(3), range(3, 6))), "K3,3")
    square = list(product(range(2), range(2, 4)))
    a, b = test(4, square, "K2,2")
    assert test(8, square + [(i+4, j+4) for i, j in square], "two K2,2") == (
        a*a + 2*a*b, b*b)
    assert all(STATS[k] for k in ("idle copy triangles", "idle path vertices",
                                   "rise", "fall", "Bob rows"))
    print(dict(STATS))
