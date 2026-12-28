"""Finite controls for the periodic tilings in tiles.md. Python 3, standard library."""
from collections import Counter, defaultdict


def pair(a, b):
    return tuple(sorted((a, b)))


def tiling(m, n, subdivide):
    def v(i, j):
        return i % (2*m), j % (2*n)
    sides = defaultdict(list)
    faces = defaultdict(set)
    for i in range(2*m):
        for j in range(2*n):
            x, y = v(i, j), v(i+1, j)
            a, b = v(i, j+1), v(i+1, j-1)
            triangles = [(x, a, b), (y, a, b)] if i%2 == j%2 == 0 else [
                (x, y, a), (x, y, b)]
            for verts in triangles:
                tri = tuple(sorted(verts))
                for u in tri:
                    for w in tri:
                        if u < w:
                            sides[u, w].append(tri)
    triangles = sorted({t for side in sides.values() for t in side})
    ids = {t: i for i, t in enumerate(triangles)}
    g = [set() for _ in triangles]
    for (u, w), (s, t) in sides.items():
        path = [ids[s], ids[t]]
        if subdivide and u[1] % 2 == w[1] % 2 == 0:
            path.insert(1, len(g))
            g.append(set())
        for i, j in zip(path, path[1:]):
            g[i].add(j)
            g[j].add(i)
            for f in (u, w):
                faces[f].add(pair(i, j))
    assert len(g) == (8 + int(subdivide))*m*n
    assert len(faces) == 4*m*n
    return g, set(map(frozenset, faces.values()))


def cycles(g, cap):
    def grow(path):
        start, u = path[0], path[-1]
        for v in g[u]:
            if v == start and len(path) >= 3 and path[1] < u:
                yield frozenset(pair(a, b) for a, b in zip(path, path[1:]+[start]))
            if v > start and v not in path and len(path) < cap:
                yield from grow(path+[v])
    for r in range(len(g)):
        yield from grow([r])


def layers(g, r):
    a = g[r]
    b = set().union(*(g[v] for v in a)) - a - {r}
    c = set().union(*(g[v] for v in b)) - b - a - {r}
    return a, b, c


def local_tests(g, r):
    _, b, c = layers(g, r)
    return (any(g[x] & b for x in b),
            any(g[x] <= b for x in c),
            any(g[x] & c for x in c))


def check(m, n, subdivide):
    g, faces = tiling(m, n, subdivide)
    small = list(cycles(g, 7))
    assert len(small) == len(faces) and set(small) == faces
    incidences = [[] for _ in g]
    for f in small:
        for x in {u for e in f for u in e}:
            incidences[x].append(f)
    essential = set()
    flags = Counter()
    for r, fs in enumerate(incidences):
        five, sat, seven = local_tests(g, r)
        flags[len(g[r]), five, sat, seven] += 1
        tiny = [f for f in fs if len(f) < 7]
        large = [f for f in fs if len(f) == 7]
        assert seven == (len(g[r]) == 3)
        if len(tiny) == 1 and (sat if subdivide else five):
            essential.update(tiny)
        if len(large) == 1 and seven:
            assert not any(len(f) == 5 and f not in fs
                           for x in g[r] for f in incidences[x])
            essential.update(large)
    assert essential == faces
    normalized = {k: c//(m*n) for k, c in sorted(flags.items())}
    assert all(flags[k] == count*m*n for k, count in normalized.items())
    print((m, n), len(g), sorted(Counter(map(len, small)).items()),
          len(essential), normalized)
    return normalized


if __name__ == "__main__":
    for change in (False, True):
        base = check(16, 16, change)
        assert check(17, 19, change) == base
