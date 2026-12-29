"""Adversarial inputs, checks of the exterior traffic and grid-level mark replay."""

from collections import Counter
from itertools import pairwise

from layout import edge, layout


def chain(n):
    path = [(j, j + 1) for j in range(n - 1)]
    return dict(s=n, tree=path, extra=[], marked=list(range(n)), pairs=path)


def tower(k):
    """Simplified Margulis--Gabber--Galil graphs with reduction modulo half."""
    prev = {}
    tree, extra = [], []
    count = 0
    for r in range(k + 1):
        side = 2 ** r
        level = {}
        parent = {}
        for x in range(side):
            for y in range(side):
                level[x, y] = v = count
                count += 1
                if r:
                    parent[v] = prev[x % (side // 2), y % (side // 2)]
                    tree.append((parent[v], v))
        edges = set()
        directed = Counter()
        for (x, y), v in level.items():
            for i in (0, 1):
                for target in (((x + 2*y + i) % side, y), (x, (y + 2*x + i) % side)):
                    w = level[target]
                    if v != w:
                        edges.add(edge(v, w))
                        directed[v, w] += 1
                        directed[w, v] += 1
        assert max(directed.values(), default=0) <= 2
        lifts = Counter()
        for v, w in sorted(edges):
            a, b = parent[v], parent[w]
            if a != b:
                lifts[edge(a, b)] += 1
            extra.append((v, w, [v, a, w] if a == b else [v, a, b, w]))
        assert max(lifts.values(), default=0) <= 8
        prev = level
    return dict(s=count, tree=tree, extra=extra, marked=list(level.values()),
                pairs=sorted(edges))


def decode(path):
    """Read intersections with the five downward slits at c + 1/2."""
    word = []
    for a, b in pairwise(path):
        assert sum(abs(i - j) for i, j in zip(a, b)) == 1
        x, _, z = a
        if z <= -2 and x != b[0]:
            slot = (min(x, b[0]) - 4)
            if slot % 8 == 0:
                word.append((slot // 8 + 1) * (b[0] - x))
    return word


def check_grid(source, plan):
    """Read the two-letter words without using the printer's formula."""
    n, s, e = len(source["marked"]), source["s"], len(source["pairs"])
    pieces = plan["pieces"]
    assert pieces[0]["begin"] == 0 and pieces[-1]["end"] == plan["period"]
    assert all(a["end"] == b["begin"] for a, b in pairwise(pieces))
    assert pieces[0]["corner"] == pieces[-1]["corner"] == 0
    assert all("corner" in p if i % 2 == 0 else "side" in p
               for i, p in enumerate(pieces[:-1]))
    sides = set()
    for i, p in enumerate(pieces):
        if "side" in p:
            assert p["end"] - p["begin"] == 4
            assert p["side"] == [pieces[i-1]["corner"], pieces[i+1]["corner"]]
            sides.add(tuple(p["side"]))
    assert sides == {(v, w) for a, b in source["tree"] for v, w in ((a, b), (b, a))}
    assert len(pieces) - 1 == max(1, 4*s - 4)
    assert plan["period"] == 4*max(1, 4*s - 4) + 160 + 374*n + 40*e
    assert plan["intervals"] == 3*plan["period"] + 718*n + 80*e
    assert plan["writhe"] == 10 + n and plan["seed_start"] + 160 == plan["period"]
    assert plan["windows"][-1]["end"] <= plan["seed_start"]
    assert sorted(w["vertex"] for w in plan["windows"]) == sorted(source["marked"])
    assert all(a["end"] < b["begin"] for a, b in pairwise(plan["windows"]))

    seen, ends, words = set(), {}, {}
    corner = {}
    for p in pieces:
        if "corner" in p:
            corner.setdefault(p["corner"], p)
    for window in plan["windows"]:
        v, start = window["vertex"], window["begin"]
        assert corner[v]["begin"] <= start < window["end"] <= corner[v]["end"]
        assert window["braid_start"] + 16*len(plan["window_word"]) + 9 == window["end"]
        for j, reading in enumerate(window["readings"]):
            w, path = reading["other"], reading["path"]
            single = w is None
            assert len(path) - 1 == (96 if single else 44)
            assert (path[0] == path[-1]) == single
            level = start + 9 + 20*j
            assert level + 20 <= window["braid_start"]
            for x, y, z in (path[:-1] if single else path):
                assert level < y < level + 20 and 0 < x < 40 and -8 < z <= 8
                assert all(max(abs(x-c), abs(z)) > 1 for c in (4, 12, 20, 28, 36))
                assert (x, y, z) not in seen
                seen.add((x, y, z))
            assert [a for a in path if a[2] == 8] == ([] if single else [path[0], path[-1]])
            key = v, w
            assert key not in words
            words[key] = decode(path)
            if single:
                assert words[key] == [4, -3]
            else:
                assert words[key] == ([4] if v < w else [-4])
                ends[key] = path[0], path[-1]
    assert [tuple(r["edge"]) for r in plan["routes"]] == sorted(edge(*p) for p in source["pairs"])
    for route in plan["routes"]:
        v, w = route["edge"]
        a, b = ends.pop((v, w))
        c, d = ends.pop((w, v))
        assert route["forward"] == [b, c] and route["back"] == [d, a]
    assert not ends and len(words) == n + 2*e
    return words


def traffic(plan):
    tree = {edge(*p) for p in plan["tree"]}
    used = Counter()
    available = set(tree)
    for cycle in plan["circles"]:
        assert cycle[-1] == cycle[0] and len(set(cycle)) == len(cycle) - 1
        new = edge(*cycle[:2])
        assert new not in available
        assert all(edge(a, b) in available for a, b in pairwise(cycle[1:]))
        used.update(edge(a, b) for a, b in pairwise(cycle))
        available.add(new)
    assert all(edge(*r["edge"]) in available for r in plan["routes"])
    return (max((used[x] for x in tree), default=0),
            max((used[x] for x in available - tree), default=0))


def cases():
    yield "disk", chain(1), 0, 0
    yield "branch", dict(s=6, tree=[(0, 4), (0, 2), (2, 5), (2, 1), (4, 3)],
                         extra=[(3, 5, [3, 4, 0, 2, 5]), (3, 1, [3, 5, 2, 1])],
                         marked=[1, 5, 3], pairs=[(3, 5), (1, 3)]), 3, 4
    yield "path", chain(2049), 2, 0
    for k in range(1, 6):
        graph = tower(k)
        assert graph["s"] * 3 == 4 * len(graph["marked"]) - 1
        a, b = graph["marked"][0], graph["marked"][2**k]
        assert (a, b) in graph["pairs"]
        parent = {v: u for u, v in graph["tree"]}
        length = 0
        while a != b:
            a, b = parent[a], parent[b]
            length += 2
        assert length == 2*k
        yield "tower" + str(k), graph, 13, 3


def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    for name, data, d, limit in cases():
        plan = layout(data, d, limit)
        check_grid(data, plan)
        vertical, horizontal = traffic(plan)
        if name.startswith("tower"):
            assert vertical <= 8 and horizontal <= 9
        print(name, data["s"], len(data["marked"]), len(data["pairs"]),
              plan["degree"], plan["period"], plan["intervals"], vertical, horizontal)
    for bad in (dict(extra=[(0, 2, [0, 2])]), dict(pairs=[(0, 2)]),
                dict(tree=[(0, 1), (1, 0)]), dict(marked=[0, 0])):
        try:
            layout(chain(3) | bad)
        except ValueError:
            continue
        raise AssertionError(bad)


if __name__ == "__main__":
    run()
