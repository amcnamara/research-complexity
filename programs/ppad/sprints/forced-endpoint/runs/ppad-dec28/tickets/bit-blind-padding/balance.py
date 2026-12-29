"""Synthetic incidence and one-entry neighbour tests. No graph search."""
from collections import Counter
from itertools import product


def diagram(s, p, depth, expand=0):
    """Canonical words after the prefix tests. expand=0 denotes the direct version."""
    n, h = len(s), len(s)//2
    assert p[0] == p[s[0]] == 0 and s[0] != 0
    edges = [(x, y) for x, y in enumerate(s) if p[y] == x]
    out, inc = {x for x, y in edges}, {y for x, y in edges}
    a = sum(x < h <= y for x, y in edges)
    d = sum(y < h <= x for x, y in edges)
    sign = {x: int(x in inc) - int(x in out) for x in out ^ inc}
    colour = {("O",): 0, **{("H", x): int(x >= h) for x in range(n)}}
    links = []

    def append_path(verts):
        links.extend(zip(verts, verts[1:]))

    start = [("Z", j) for j in range(depth+1)]
    colour.update(dict.fromkeys(start, 0))
    append_path([("O",), *start, ("H", 0)])
    for x, y in edges:
        left = [("F", x, j) for j in range(depth+1)]
        right = [("R", y, j) for j in reversed(range(depth+1))]
        colour.update(dict.fromkeys(left, int(x >= h)))
        colour.update(dict.fromkeys(right, int(y >= h)))
        append_path([("H", x), *left, *right, ("H", y)])
    # Membership uses the local flag at each red vertex, never the count d.
    for v in range(h, n):
        if s[v] < h and p[s[v]] == v:
            continue
        cycle = [("D", v, j) for j in range(4)]
        colour.update(zip(cycle, [0, 0, 1, 1]))
        append_path(cycle + cycle[:1])
    source = ("O",)
    if expand:
        # C(X) is represented by X here. Each edge gets its own two slot lists.
        old = links
        source = ("U",)
        colour[source] = 0
        links = [(source, ("O",))]
        for x, y in old:
            left = [("L", x, j) for j in range(expand)]
            right = [("M", y, j) for j in reversed(range(expand))]
            colour.update(dict.fromkeys(left, colour[x]))
            colour.update(dict.fromkeys(right, colour[y]))
            append_path([x, *left, *right, y])

    tails = {x for x, y in links}
    heads = {y for x, y in links}
    assert len(tails) == len(heads) == len(links)
    image = {source if x == 0 else ("H", x): (v, int(x >= h)) for x, v in sign.items()}
    assert {x: (int(x in heads)-int(x in tails), colour[x])
            for x in tails ^ heads} == image
    crossing = [(x, y) for x, y in links if colour[x] != colour[y]]
    assert len({x for pair in crossing for x in pair}) == 2*len(crossing)
    up = sum(colour[y] for x, y in crossing)
    down = len(crossing)-up
    assert (up, down, len(crossing)) == (h+a-d, h, 2*h+a-d)
    colours = {int(x >= h) for x in sign if x}
    side = str(next(iter(colours))) if len(colours) == 1 else "mixed"
    if side != "mixed":
        assert int(side) == a-d
    return side, (a, d), (up, down, len(crossing))


def tests():
    def reg(b, t):
        y, u, v = t
        return b, y & (1-v), u

    for bits in product(range(2), repeat=8):
        a, b, x, y = bits[0], bits[1], bits[2:5], bits[5:]
        assert (reg(a, x) == y and reg(b, y) == x) == (not any(bits))

    cases = {}
    maps = list(product(range(4), repeat=4))
    for s, p in product(maps, repeat=2):
        if s[0] and p[0] == p[s[0]] == 0:
            obs = diagram(s, p, 2)
            assert obs == diagram(s, p, 2, 3)
            cases[sum(v << (2*i) for i, v in enumerate(s+p))] = obs
    print("two-bit inputs", len(cases), Counter(obs[0] for obs in cases.values()))
    sides, changed = Counter(), 0
    for w, (c, raw, new) in cases.items():
        for i in range(16):
            z = w ^ (1 << i)
            if z in cases and w < z:
                c1, raw1, new1 = cases[z]
                sides[tuple(sorted((c, c1)))] += 1
                if c1 == c != "mixed":
                    assert new == new1
                    changed += raw != raw1
    print("unordered single-entry neighbours", sum(sides.values()), sorted(sides.items()))
    print("same promise, different old counts", changed)
    assert not changed and sides["0", "1"] and sides["0", "mixed"] and sides["1", "mixed"]

    # The last successor bit reads only the middle bit (one old entry flips).
    for value in (0, 1):
        s = (1, 1, 6+value, 2+value, 5, 5, 6+value, 2+value)
        p = (0, 0, 2, 7, 4, 5, 6, 2)
        assert diagram(s, p, 3) == diagram(s, p, 3, 3) == (
            "0", (value, value), (4, 4, 8))
    print("one shared-row change: (0,0) to (1,1), both give (4,4,8)")
    controls = [[(0, 1)], [(0, 4), (5, 6)], [(0, 1), (2, 4), (4, 2)],
                [(0, 4), (1, 2)], [(0, 1), (2, 4)]]
    for edges in controls:
        s, p = list(range(8)), list(range(8))
        for i, j in edges:
            s[i], p[j] = j, i
        result = diagram(s, p, 4)
        assert result == diagram(s, p, 4, 3)
        print(edges, result)


if __name__ == "__main__":
    tests()
