"""Finite adverse tests for the two counts. Run with Python 3.10 or later."""
from collections import defaultdict
from itertools import product


def pairs(order):
    assert len(order) % 2 == 0
    return [(order[i], order[i + 1]) for i in range(0, len(order), 2)]


def add(vectors):
    out = 0
    for v in vectors:
        out ^= v
    return out


def masks(v):
    return [
        tuple(i for i in range(4) if mask >> i & 1)
        for mask in range(16)
        if not add(v[i] for i in range(4) if mask >> i & 1)
        and all(v[i] for i in range(4) if mask >> i & 1)
    ]


def check_classes():
    """Three-dimensional vector representatives, padded by zero as needed."""
    marked = rows = changes = 0
    for v in product(range(8), repeat=4):
        balanced = masks(v)
        force = balanced == [(), (0, 1, 2, 3)]
        marked += force
        for active in balanced:
            rows += 1
            static = []
            if len(active) == 4 and not force:
                j = next(i for i in (1, 2, 3) if v[0] == v[i])
                static = [(0, j), tuple(i for i in (1, 2, 3) if i != j)]
                assert all(v[i] == v[k] for i, k in static)
            for z in range(8):
                changes += 1
                kept = [i for i in active if (v[i] & z).bit_count() % 2]
                if force and kept:
                    assert len(active) == 4
                if static:
                    assert all((i in kept) == (j in kept) for i, j in static)
                elif len(active) <= 3:
                    assert len(kept) in (0, 2)
                else:
                    assert force
                    assert len(kept) == 2 * len(pairs(kept))
    print("class tuples, marked, balanced masks, switch tests:", 8**4, marked, rows, changes)


# A triangular prism. Charge only D. Use a copy per legal row. The tree wire
# at D has bit 1 if and only if that copy is active. All other host edges
# in a copy have selector equal to its activation bit.
source = dict(a="AB", b="AC", c="BC", p="DE", q="DF", r="DB", s="EF", x="EA", y="FC")
vertices = set("ABCDEF")
legs = [
    {"a": "A", "b": "C", "c": "B"},
    {"a": "B", "p": "D", "q": "F"},
    {"b": "A", "q": "D", "r": "D"},
    {"c": "C", "p": "E", "r": "B"},
]
first_leg = "apbr"
port = [f"H{i}" for i in range(4)]
labels = {}
inc = defaultdict(list)


def edge(a, b, support):
    h = tuple(sorted((a, b)))
    assert a != b and h not in labels
    inc[a].append(b)
    inc[b].append(a)
    labels[h] = set(support)


def build():
    assert all(sum(u in ends for ends in source.values()) == 3 for u in vertices)
    for e in "abcpqr":
        assert sorted(row[e] for row in legs if e in row) == sorted(source[e])
    for i, row in enumerate(legs):
        edge("W", port[i], row)
        for e, v in row.items():
            leaf = f"{i}{e}"
            edge(port[i], leaf, e)
            edge(leaf, v, e)
    for e in "sxy":
        edge(*source[e], e)
    assert max(map(len, inc.values())) == 4 and len(inc["D"]) == 3
    assert max(map(len, labels.values())) == 3
    seen, todo = {"D"}, ["D"]
    while todo:
        for u in inc[todo.pop()]:
            if u not in seen:
                seen.add(u)
                todo.append(u)
    assert seen == set(inc)
    # Ternary prefix tree on address rows. The final level is the copy roots.
    m = 3
    copies = m ** len(source)
    tree = (copies - 1) // (m - 1)
    assert m + 1 == 4
    for active_child in range(m):
        assert sum(j == active_child for j in range(m)) == 1
    print("copies, total vertices, total edges:", copies, tree + copies * len(inc),
          m * tree + copies * len(labels))


def switches(word):
    out = defaultdict(list)
    for (a, b), support in labels.items():
        if len(support & word) % 2:
            out[a].append(b)
            out[b].append(a)
    return out


def evaluate():
    for bits in product((0, 1), repeat=len(source)):
        word = {e for e, b in zip(source, bits) if b}
        defects = {"D"}
        for e in word:
            defects ^= set(source[e])
        for active in (False, True):
            g = switches(word if active else set())
            wrong = {u for u, adj in g.items() if len(adj) % 2}
            if active:
                wrong ^= {"D"}  # external tree contribution
            assert wrong == (defects if active else set())
    print("active/inactive word tests:", 2 ** (len(source) + 1))


def record(route, word, enlarge):
    seen = set()
    data = []
    for a, b in zip(route, route[1:]):
        support = labels[tuple(sorted((a, b)))].copy()
        if enlarge:
            # W and each H_i have four distinct nonzero responses with zero
            # sum and no equal pair on the unrestricted template domain.
            for w in (a, b):
                if w == "W" or w in port:
                    for u in inc[w]:
                        support.update(labels[tuple(sorted((w, u)))])
        data.append(tuple((0, int(e in word)) for e in sorted(support - seen)))
        seen.update(support)
    return tuple(data)


def exits_and_return():
    old, new = set(), set()
    for i, extra in enumerate("rpq", start=1):
        word = set("abc" + extra)
        g = switches(word)
        assert set(g["W"]) == {port[0], port[i]}
        assert {u for u in g if len(g[u]) % 2} == set(source[extra])
        route = [port[0], "W", port[i]]
        old.add(record(route, word, False))
        new.add(record(route, word, True))
    assert len(old) == 1 and len(new) == 3
    print("three exits, common data before enlargement:", next(iter(old)))
    print("different augmented data records:", len(new))

    word = set("abcpqrs")
    g = switches(word)
    assert {u for u in g if len(g[u]) % 2} == {"B", "D"}
    # The two terminal classes are B and D. Decode all helpers to C.
    mate = {}
    for v, adj in g.items():
        if v in {"D", "B"}:
            continue
        if v == "W":
            adj = port
        elif v in port:
            i = port.index(v)
            front = ["W", f"{i}{first_leg[i]}"]
            adj = front + sorted(set(adj) - set(front))
        assert set(adj) == set(g[v])
        for a, b in pairs(adj):
            mate[v, a], mate[v, b] = b, a
    route = ["D", "1p"]
    used = set()
    while True:
        prev, v = route[-2:]
        h = tuple(sorted((prev, v)))
        assert v in g[prev] and h not in used
        used.add(h)
        if v in {"D", "B"}:
            break
        route.append(mate[v, prev])
    assert route.count("W") == 2 and route[-1] == "B"
    for a, b, c in zip(route, route[1:], route[2:]):
        assert mate[b, c] == a
    for path in (route, route[::-1]):
        for i, v in enumerate(path):
            if v == "W":
                # Even a fresh record at the incoming edge sees all six.
                assert len(record(path[i-1:i+1], word, True)[0]) == 6
    print("crossing route using both pairs:", " ".join(route))


def comb(length):
    records = set()
    for i in range(length):
        spine = ["u"] * (i + 1)
        trail = spine + [f"v{i}"]
        seen = set()
        data = []
        for e in trail:
            if e not in seen:
                data.append((int(e != "u"), 0, 1))
                seen.add(e)
        records.add(tuple(data))
    assert len(records) == 1
    print("bad pairing: private leaves, distinct naive records:", length, len(records))


if __name__ == "__main__":
    check_classes()
    build()
    evaluate()
    exits_and_return()
    comb(100)
