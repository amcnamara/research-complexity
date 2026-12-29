"""Exact common refinement of a model exterior mesh and the rotating cap.

Coordinates are in one lifted strip, with meridian period 1. Compare
the printed affine side map with a PL variant concentrating the fractional
offset in the last unit interval, while retaining the distributed shear.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product


def cycle(v):
    return zip(v, v[1:] + v[:1])


def det(a, b, c):
    return (b[0]-a[0]) * (c[1]-a[1]) - (c[0]-a[0]) * (b[1]-a[1])


def twice_area(poly):
    return sum(x*w - y*z for (x, y), (z, w) in cycle(poly))


def clip(poly, tri):
    """Intersect two closed oriented polygons by three left half-planes."""
    for a, b in cycle(tri):
        cut = []
        for p, r in cycle(poly):
            u, v = det(a, b, p), det(a, b, r)
            if u >= 0:
                cut.append(p)
            if u * v < 0:
                t = u / (u-v)
                cut.append(tuple(x+t*(y-x) for x, y in zip(p, r)))
        poly = cut
    return poly


def sides(m, q, charges, ramp):
    """Raise an exterior tile. An integer vertical translation was suppressed."""
    for i, j, h in product(range(m), range(q), range(3)):
        def point(dx, dh):
            x = i + dx
            drift = F(x == m, q) if ramp else F(x, m*q)
            return F(x), drift + F(3*j-h-dh, 3*q) - charges[i]*dx

        a, b, c, d = point(0, 0), point(0, 1), point(1, 1), point(1, 0)
        # h increases DOWN in this picture. The last side prism in each
        # slab uses the other diagonal because the endpoint order reverses.
        if i + j*m == q*m-1:
            yield i, [a, b, d]
            yield i, [b, c, d]
        else:
            yield i, [a, b, c]
            yield i, [a, c, d]


def mesh(i, lo, hi, width):
    """All lifts of the model exterior triangles meeting these heights."""
    for k in range(lo * width // 1, hi * width // 1 + 1):
        x, y = F(i), F(k, width)
        a, b = (x, y), (x+1, y)
        c, d = (x+1, y+F(1, width)), (x, y+F(1, width))
        yield (i, k % width, 0), [a, b, c]
        yield (i, k % width, 1), [a, c, d]


def check(m, q, charges, ramp, width=4):
    assert len(charges) == m >= 3
    # Sum coverage independently on the two sides. Build links in the
    # projected refinement by coning EACH clipped polygon to its centroid.
    cover = Counter()
    per_exterior = Counter()
    per_side = Counter()
    edges = Counter()
    links = defaultdict(dict)
    vertices = {}
    faces = 0

    def vertex(p):
        return vertices.setdefault((p[0] % m, p[1] % 1), len(vertices))

    for side, (i, triangle) in enumerate(sides(m, q, charges, ramp)):
        assert twice_area(triangle) == F(1, 3*q)
        lo, hi = min(v for u, v in triangle), max(v for u, v in triangle)
        total = 0
        for key, exterior in mesh(i, lo, hi, width):
            poly = clip(triangle, exterior)
            area = twice_area(poly)
            assert area >= 0
            if not area:
                continue
            total += area
            cover[key] += area
            per_exterior[key] += 1
            per_side[side] += 1
            center = vertex(tuple(sum(xs)/len(poly) for xs in zip(*poly)))
            for a, b in cycle([vertex(p) for p in poly]):
                assert len({a, b, center}) == 3
                for x, y, z in [(center, a, b), (a, b, center), (b, center, a)]:
                    edges[x, y] += 1
                    assert y not in links[x]
                    links[x][y] = z
                faces += 1
        assert total == F(1, 3*q)

    assert len(per_side) == 6*q*m
    assert len(cover) == 2*width*m and set(cover.values()) == {F(1, width)}
    assert all(n == 1 and edges[v, u] == 1 for (u, v), n in edges.items())
    assert len(vertices) - len(edges)//2 + faces == 0
    for link in links.values():
        p = start = next(iter(link))
        seen = set()
        while p not in seen:
            seen.add(p)
            p = link[p]
        assert p == start and len(seen) == len(link)
    print(m, q, sum(charges), "ramp" if ramp else "affine", faces,
          max(per_side.values()), max(per_exterior.values()), max(map(len, links.values())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("length q total map faces maxPiecesPerSide maxPiecesPerExterior maxStar")
    for m, q, pattern in [(4, 9, [0]), (5, 60, [0, 1, -1]), (8, 9, [3]),
                          (16, 9, [-2]), (32, 9, [3]), (64, 9, [-2])]:
        charges = [pattern[i % len(pattern)] for i in range(m)]
        for ramp in (False, True):
            check(m, q, charges, ramp)
