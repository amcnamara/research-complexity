"""Generate labelled test graphs. Construction keys are discarded by the reader."""
from random import Random


def address(x, y, r):
    z, place = 0, 1
    while x or y:
        x, i = divmod(x, r)
        y, j = divmod(y, r)
        z += place*(i+r*j)
        place *= r*r
    return z


def history(tiles, width, height, choice):
    # Follow a supplied branch. No attempt to find accepting choices.
    tape = [tiles.blank]*width
    head, state = 0, tiles.initial
    rows = []
    for time in range(height):
        options = [p for p in tiles.rules if p[:2] == (state, tape[head])]
        rule = options[choice.get(time, 0)]
        row = [None]+[(a, None) for a in tape]+[None]
        row[head+1] = (tape[head], rule)
        rows.append([tiles.ids[tuple(row[i:i+3])] for i in range(width)])
        tape[head], head, state = rule[2], head+rule[3], rule[4]
        assert 0 <= head < width
    return rows


def build(layout, levels, choice=None, seed=7):
    a, r, m = layout, layout.r, levels
    width, height = r**((m+1)//2), r**(m//2)
    rows = history(a.tiles, width, height, choice or {})
    index = {}
    adj = []

    def add(key):
        assert key not in index
        index[key] = len(adj)
        adj.append(set())

    def link(x, y):
        i, j = index[x], index[y]
        assert i != j
        adj[i].add(j)
        adj[j].add(i)

    def data(key, code):
        add(key)
        link(key, ("arm", 3, 1))
        value = a.index[code]
        for b in range(a.g-1):
            if value >> b & 1:
                link(key, ("arm", b+4, 1))

    add("center")
    for length in a.lengths:
        prev = "center"
        for s in range(1, length+1):
            v = ("arm", length, s)
            add(v)
            link(prev, v)
            prev = v
    for i in range(a.fill):
        data(("pad", i), ("pad", i))
    for j in range(1, m+1):
        data(("I", j), ("I", "XY"[(j-1) % 2]))
        data(("R", j), ("R", None))
        for role in ["M"]+a.channels[1:]:
            data((role, j), (role, None))
            link((role, j), ("I", j))
        for i in range(1, j+1):
            link(("I", j), ("R", i))

    for j in range(1, m+1):
        for z in range(r**j):
            digits = [(z//r**i) % r for i in range(j)]
            x = sum(value*r**i for i, value in enumerate(digits[::2]))
            y = sum(value*r**i for i, value in enumerate(digits[1::2]))
            assert z == address(x, y, r)
            for role in a.words:
                if role in a.sparse and not z:
                    continue
                key = (role, j, z)
                data(key, (role, rows[y][x] if role in a.tiled else None))
                link(key, ("M", j))
                for level, digit in enumerate(digits, 1):
                    for p, q in enumerate(a.channels):
                        if digit >> p & 1:
                            link(key, (q, level))
                if role == "B":
                    for k in range(1, j+1):
                        link(key, ("A", k, z % r**k))
                elif role != "A":
                    link(key, ("A", j, z))
    for y in range(height):
        for x in range(width):
            src = ("S", m, address(x, y, r))
            if x+1 < width:
                link(src, ("H", m, address(x+1, y, r)))
            if y+1 < height:
                link(src, ("V", m, address(x, y+1, r)))

    n = len(adj)
    assert n+1 == r**(a.d+m)
    labels = list(range(n))
    Random(seed).shuffle(labels)
    # Relabel in place before passing just the sets of neighbors to the reader.
    edges = [None]*n
    for i, neighbors in enumerate(adj):
        edges[labels[i]] = {labels[j] for j in neighbors}
        adj[i] = None
    return edges, {v: labels[i] for v, i in index.items()}
