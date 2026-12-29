"""Print the tree diagram, grid paths and exterior routes described in assembly.md.

Read a JSON object from standard input. Vertices are numbered from 0.
The output is a template schedule, not the expanded tetrahedra.
"""

import argparse
from collections import Counter
import json
import sys


WINDOW = [-3] * 4 + [2] * 6 + [3] * 5 + [-2] * 6
SEED = [1, 2] * 5


def require(test, problem):
    if not test:
        raise ValueError(problem)


def edge(a, b):
    return (a, b) if a < b else (b, a)


def erase(walk):
    """Delete returns, retaining the two endpoints."""
    path, seen = [], set()
    for v in walk:
        if v in seen:
            while path[-1] != v:
                seen.remove(path.pop())
        else:
            path.append(v)
            seen.add(v)
    return path


def prepare(data, degree=None, limit=None):
    s = data["s"]
    require(type(s) is int and s > 0, "positive integer s required")
    tree = [[] for _ in range(s)]
    host = set()
    circles = []

    def vertex(v):
        require(type(v) is int and 0 <= v < s, "invalid vertex")

    def add(a, b):
        vertex(a)
        vertex(b)
        require(a != b and edge(a, b) not in host, "invalid or repeated host edge")
        host.add(edge(a, b))

    require(len(data["tree"]) == s - 1, "wrong number of tree edges")
    for a, b in data["tree"]:
        add(a, b)
        tree[a].append(b)
        tree[b].append(a)
    seen, stack = {0}, [0]
    while stack:
        a = stack.pop()
        for b in tree[a]:
            if b not in seen:
                seen.add(b)
                stack.append(b)
    require(len(seen) == s, "tree is disconnected")

    for a, b, walk in data["extra"]:
        require(walk and walk[0] == a and walk[-1] == b, "wrong path ends")
        for v in walk:
            vertex(v)
        require(all(edge(x, y) in host for x, y in zip(walk, walk[1:])),
                "path uses unavailable edge")
        path = erase(walk)
        if limit is not None:
            require(len(path) - 1 <= limit, "long path")
        add(a, b)
        circles.append([a] + path[::-1])
    max_degree = max(Counter(v for e in host for v in e).values(), default=0)
    if degree is not None:
        require(max_degree <= degree, "host degree too high")

    neighbors = {}
    for a in data["marked"]:
        vertex(a)
        require(a not in neighbors, "repeated marked vertex")
        neighbors[a] = []
    require(neighbors, "at least one marked vertex required")
    pairs = set()
    for a, b in data["pairs"]:
        vertex(a)
        vertex(b)
        require(a in neighbors and b in neighbors and edge(a, b) in host,
                "pair is outside the marked subgraph")
        require(edge(a, b) not in pairs, "repeated pair")
        pairs.add(edge(a, b))
        neighbors[a].append(b)
        neighbors[b].append(a)
    return tree, circles, neighbors, sorted(pairs), max_degree


def tour(tree):
    """Each corner is named by its vertex and next outgoing tree side."""
    if len(tree) == 1:
        yield 0, None
        return
    turn = {}
    for a, row in enumerate(tree):
        row = sorted(row)
        for prev, nxt in zip(row, row[1:] + row[:1]):
            turn[prev, a] = nxt
    a, b = 0, min(tree[0])
    for _ in range(len(turn)):
        yield a, b
        a, b = b, turn[a, b]
    require((a, b) == (0, min(tree[0])), "open contour")


def letter(b, sign):
    f, d = (24, 5), -2 * sign
    return [f, (b, 5), (b, 2), (b + d, 2), (b + d, -2),
            (b - d, -2), (b - d, 2), (b, 2), (b, 5), f]


def units(knots):
    """Expand a rectilinear path to the list of integer grid vertices."""
    out = [knots[0]]
    for a, b in zip(knots, knots[1:]):
        delta = [j - i for i, j in zip(a, b)]
        require(sum(d != 0 for d in delta) == 1, "expected one nonzero coordinate")
        axis = next(i for i, d in enumerate(delta) if d)
        step = 1 if delta[axis] > 0 else -1
        for _ in range(abs(delta[axis])):
            point = list(out[-1])
            point[axis] += step
            out.append(tuple(point))
    return out


def polygon(y, v, w):
    """w=None is a singleton. Otherwise this is an oriented endpoint path."""
    single = w is None
    letters = [letter(28, 1), letter(20, -1)] if single else [letter(28, 1 if v < w else -1)]
    depth = 6 if single else 8
    path = [(24, y + 1, depth)]
    for planar in letters:
        for a, b in zip(planar, planar[1:]):
            y += 1
            path.extend((x, y, z) for x, z in (a, b))
    path.append((24, y, depth))
    if single:
        path.append(path[0])
    return units(path)


def layout(data, degree=None, limit=None):
    tree, circles, neighbors, pairs, max_degree = prepare(data, degree, limit)
    pieces, windows, ports = [], [], {}
    y, auxiliary = 0, 0
    for i, (v, w) in enumerate(tour(tree)):
        # The first root corner straddles the seam. Its initial two idle
        # units and the seed come last in the linear printout.
        begin = y
        if i:
            y += 2
        if v in neighbors:
            readings = []
            for j, u in enumerate([None] + sorted(neighbors.pop(v))):
                path = polygon(y + 9 + 20 * j, v, u)
                readings.append(dict(other=u, path=path))
                if u is not None:
                    ports[v, u] = path[0], path[-1]
            straight = 20 * len(readings)
            crossings = y + 9 + straight
            end = crossings + 16 * len(WINDOW) + 9
            windows.append(dict(vertex=v, begin=y, readings=readings,
                                braid_start=crossings, end=end))
            y = end
            auxiliary += 2 * (straight + 16 * len(WINDOW)) + 6
        y += 2
        pieces.append(dict(corner=v, begin=begin, end=y))
        if w is not None:
            pieces.append(dict(side=[v, w], begin=y, end=y + 4))
            y += 4
    require(not neighbors, "missed a window")
    pieces.append(dict(corner=0, begin=y, end=y + 2 + 16 * len(SEED)))
    seed = y + 2
    period = pieces[-1]["end"]
    routes = []
    for v, w in pairs:
        left, right = ports[v, w], ports[w, v]
        routes.append(dict(edge=[v, w], forward=[left[1], right[0]],
                           back=[right[1], left[0]]))
    return dict(s=len(tree), degree=max_degree, tree=data["tree"], circles=circles,
                pieces=pieces, period=period, window_word=WINDOW, windows=windows,
                seed_word=SEED, seed_start=seed, routes=routes,
                intervals=3 * period + auxiliary,
                writhe=sum(1 if t > 0 else -1 for t in WINDOW) * len(windows)
                + sum(1 if t > 0 else -1 for t in SEED),
                slope=[1, 15], transfer=60)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--degree", type=int)
    cli.add_argument("--limit", type=int)
    args = cli.parse_args()
    json.dump(layout(json.load(sys.stdin), args.degree, args.limit),
              sys.stdout, separators=(",", ":"))
    print()
