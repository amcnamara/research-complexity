"""Finite controls for flag counts, sign projections and the relative bill."""

from fractions import Fraction as F
from itertools import combinations, product

from checks import loss


def pyramid():
    # 1000-fold scale. The old square is at height 1000.
    pts = [(x, y, 1000) for x, y in product((-1000, 1000), repeat=2)]
    pts += [(0, 0, -1000)]
    base = frozenset(range(4))
    labels = [frozenset((i,)) for i in range(5)]
    edges = [frozenset((i, j)) for i, j in combinations(range(5), 2)
             if j == 4 or i ^ j in (1, 2)]
    faces = [base] + [edge | {4} for edge in edges if 4 not in edge]
    for group, factor in ((faces, F(11, 10)), (edges, F(101, 100))):
        for face in group:
            labels.append(face)
            pts.append(tuple(sum(pts[i][j] for i in face)*factor/len(face)
                             for j in range(3)))

    def diff(x, y):
        return tuple(a-b for a, b in zip(x, y))

    def cross(x, y):
        return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3))

    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))

    triangles = set()
    for i, j, k in combinations(range(len(pts)), 3):
        normal = cross(diff(pts[j], pts[i]), diff(pts[k], pts[i]))
        if not any(normal):
            continue
        excess = [dot(normal, diff(p, pts[i])) for p in pts]
        if min(excess) < 0 < max(excess):
            continue
        assert excess.count(0) == 3
        triangles.add((labels[i], labels[j], labels[k]))
    expected = {(frozenset({i}), face, edge) for face in faces
                for edge in edges if edge < face for i in edge}
    assert triangles == expected
    return len(pts), len(triangles), sum(face == base for _, face, _ in triangles)


def groups():
    r = 3
    # Flip all six signs with equal weight. Correlate one pair by 1/32.
    # Summing all remaining signs is equivalent to independent fair signs there.
    slots = [(i, a) for i in range(r) for a in (1, 2)]
    pairs = [(s, t) for s, t in combinations(slots, 2) if s[0] != t[0]]
    c = F(1, 32)
    seen = tested = 0
    for left, right in pairs:
        mass = {}
        for bits in product((-1, 1), repeat=2*r):
            signs = dict(zip(slots, bits))
            prob = (1+c*signs[left]*signs[right])/2**(3*r)
            for indexes in product((1, 2), repeat=r):
                a = sum(1 << (3*i+(j if signs[i, j] > 0 else 0))
                        for i, j in enumerate(indexes))
                mass[a] = mass.get(a, 0)+prob
        assert sum(mass.values()) == 1
        for s, t in pairs:
            pair = sum(1 << (3*i+j) for i, j in (s, t))
            w = sum(v for a, v in mass.items() if pair & a == pair)
            assert 16*w-1 == (c if (s, t) == (left, right) else 0)
            seen += 1
        base = {a: F(1, 2**(2*r-sum((a >> (3*i)) & 1 for i in range(r))))
                for a in mass}
        assert sum(base.values()) == 1
        for word in product(range(2), range(2), range(1 << (3*r))):
            m = sum(v*loss(a, word) for a, v in mass.items())
            g = sum(v*loss(a, word) for a, v in base.items())
            assert (1-3*c)*g <= m <= (1+3*c)*g
            tested += 1
    return seen, tested


if __name__ == "__main__":
    print("pyramid vertices, facets, top facets", pyramid())
    print("projected entries, word comparisons", groups())
