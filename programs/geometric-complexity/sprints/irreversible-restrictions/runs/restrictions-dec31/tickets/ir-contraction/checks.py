"""Finite exact tests of the layered pyramid and relaxed sharing. No dependencies."""

from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def unit(n, i):
    return tuple(int(k == i) for k in range(n))


def minus(x, y, scale=1):
    return tuple(a - scale * b for a, b in zip(x, y, strict=True))


def support(vertices, w):
    return max(dot(v, w) for v in vertices)


def display(word):
    return tuple(word) + tuple(x * y for x, y in combinations(word, 2))


def test_layers():
    # Six labels. A product completion on label 3 and two unconstrained
    # auxiliary bits give four different preimages of each retained word.
    words = list(product((0, 1), repeat=6))
    displayed = [display(x) for x in words]
    q = (0, 0, 0, -3, 0, 0, -1, 0, 2, 0, 0, 0, 2) + (0,) * 8
    face = [v for v in displayed if dot(v, q) == 0]
    assert support(displayed, q) == 0
    assert face == [v for v in displayed if v[3] == v[0] * v[1]]
    layers = [[v for v in face if sum(v[:3]) == j] for j in range(4)]
    assert list(map(len, layers)) == [4, 12, 12, 4]
    for j, layer in enumerate(layers):
        score = lambda v: (2 * j - 1) * sum(v[:3]) - 2 * sum(v[h] for h in (6, 7, 11))
        assert [v for v in face if score(v) == j * j] == layer
        assert max(map(score, face)) == j * j

    # Use Q=C_6, hence Q_j=L_j. The kernel retraction drops the retained
    # display and label 3 by subtracting the linear section on the top layer.
    e = unit(21, 0)
    pieces = [[minus(v, e, j) for v in layer] for j, layer in enumerate(layers)]
    z = [minus(v, layers[-1][0]) for v in layers[-1]]
    assert len(set(z)) == 4 and all(all(v[h] == 0 for h in (0, 1, 2, 6, 7, 11)) for v in z)
    plane = [(0,) * 21, unit(21, 7), unit(21, 11)]
    # The symmetric hull of three times the projected differences suffices
    # instead of a basis box for the top-layer test in this finite example.
    random = Random(114)
    probes = [tuple(random.randrange(-4, 5) for _ in range(21)) for _ in range(128)]
    u = (1, 1, 1) + (0,) * 18
    probes += [tuple(t * a + b for a, b in zip(u, unit(21, j), strict=True))
               for t in range(-10, 11) for j in range(21)]
    probes += [u, q, (0,) * 21]
    strict_apex = ties = 0
    for w in probes:
        box = 3 * max(abs(dot(v, w)) for part in pieces for v in part)
        costs = [support(part, w) for part in pieces]
        base = sum(costs) + box
        poly = support(plane, w)
        apex = dot(e, w)
        kernel = support(z, w)
        top = support(layers[-1], w)
        whole = support(face, w)
        assert top == dot(layers[-1][0], w) + kernel
        later = max(2 * support(layer, w) - j * apex + sum(costs) - costs[j]
                    for j, layer in enumerate(layers)) + box
        assert later == whole + base
        if apex >= base:
            assert top == whole
        strict_apex += apex > base + poly
        ties += apex == base + poly
        negative = max(base + poly, apex) + kernel
        positive = max(later + poly, top + apex) + kernel
        assert positive == whole + negative
    assert strict_apex and ties
    print(f"layers {list(map(len, layers))}, prices {len(probes)}, strict apex {strict_apex}, ties {ties}")


def solve(rows):
    a = [list(map(F, row)) for row in rows]
    for j in range(len(a)):
        pivot = next((k for k in range(j, len(a)) if a[k][j]), None)
        if pivot is None:
            return None
        a[j], a[pivot] = a[pivot], a[j]
        a[j] = [v / a[j][j] for v in a[j]]
        for i, row in enumerate(a):
            if i != j and row[j]:
                a[i] = list(minus(row, a[j], row[j]))
    return tuple(row[-1] for row in a)


def vertices():
    # Variables a0,a1,z00,z01,z10,z11. The remaining mass goes to either apex.
    # The sum of the two plane vectors lies in (a0+a1) conv(0,e1,e2).
    rows = [(1, 1, 0, 0, 0, 0, 1), (-1, -1, 1, 1, 1, 1, 0),
            (0, 0, -1, 0, -1, 0, 0), (0, 0, 0, -1, 0, -1, 0)]
    for j in range(4):
        for sign in (-1, 1):
            rows.append(minus((0,) * 7, minus(unit(7, j // 2), unit(7, 2 + j), sign)))
    points = set()
    for active in combinations(rows, 6):
        x = solve(active)
        if x is not None and all(dot(r[:-1], x) <= r[-1] for r in rows):
            points.add(x)
    assert points and all(x[0] >= 0 and x[1] >= 0 for x in points)
    return points


def mixed(points, base, apex, slopes):
    best = max(apex)
    return max(dot(x, (*[s - best for s in base], *slopes)) + best for x in points)


def test_sharing():
    points = vertices()
    # A strict gain from the relaxation. Neither label alone exceeds zero.
    assert mixed(points, [0, 0], [0, 0], [-2, 0, 0, 0]) == 1
    # An unprotected unequal increment would change the difference.
    assert mixed(points, [3, 0], [3, 0], [-2, 0, 0, 0]) == 3

    # Two fixes on C_4 with Q a point. Both terms use the relaxed plane.
    pairs = list(combinations(range(4), 2))
    all_words = [display(x) for x in product((0, 1), repeat=4)]
    faces = [[v for v in all_words if not v[i]] for i in range(2)]
    center = [F(sum(v[j] for v in all_words), 16) for j in range(10)]
    shifts = []
    for face in faces:
        c = [F(sum(v[j] for v in face), len(face)) for j in range(10)]
        shifts.append(tuple(100000 * z for z in minus(c, center)))
    cubes = second = ties = 0
    tests = [(a, b, 0, 0, c, 0, d, 0, 0, e)
             for a, b, c, d, e in product(range(-1, 2), repeat=5)]
    edge = (-1000, 0, 0, 0, 999, 0, 0, 0, 0, 0)
    tests.append(edge)
    random = Random(19)
    tests += [tuple(random.randrange(-3, 4) for _ in range(10)) for _ in range(64)]
    for w in tests:
        c = support(all_words, w)
        base, apex, higher_base, higher_apex, guards, slopes = [], [], [], [], [], []
        for i in range(2):
            tag = dot(shifts[i], w)
            singles = [w[j] for j in range(4) if i != j]
            retained = [w[j + 4] for j, ij in enumerate(pairs) if i not in ij]
            dropped = [w[j + 4] for j, ij in enumerate(pairs) if i in ij]
            box = sum(abs(s - singles[0]) for s in singles) + sum(map(abs, retained))
            base.append(tag + 3 * box)
            apex.append(tag + singles[0])
            slopes.extend([retained[0] - retained[2], retained[1] - retained[2]])
            higher_base.append(base[-1] + support(faces[i], w))
            higher_apex.append(apex[-1] + sum(singles) + sum(retained))
            outside = w[i] + sum(max(0, x) for x in dropped)
            guards.append(tag + 10000 * (outside + sum(map(abs, singles + retained))))
        branch = max(guards) + 500 * sum(map(abs, w))
        x = mixed(points, base, apex, slopes)
        y = mixed(points, higher_base, higher_apex, slopes)
        assert y <= x + c and max(y, branch + c) == max(x, branch) + c
        cubes += x > branch
        second += x < branch
        ties += x == branch
        for i in range(2):
            if w == minus((0,) * 10, unit(10, i)):
                assert x > branch and x == y == dot(shifts[i], w)
        if w == edge:
            assert {v for v in all_words if dot(v, w) == c} == set(faces[0])
            assert branch > x
    assert cubes and second and ties
    print(f"sharing {len(points)} vertices, strict relaxation 1, prices {len(tests)}, "
          f"local {cubes}, second {second}, ties {ties}, boundary escape")


if __name__ == "__main__":
    test_layers()
    test_sharing()
