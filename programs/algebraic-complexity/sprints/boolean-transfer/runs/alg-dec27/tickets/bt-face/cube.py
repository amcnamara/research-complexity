"""Check the face predictions against exact vertex enumeration in dimension three."""
from itertools import combinations, product
from math import gcd


def det(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a * (e*i - f*h) + b * (f*g - d*i) + c * (d*h - e*g)


def solve(triple):
    """Three independent tight inequalities. Return a reduced homogeneous point."""
    m, rhs = zip(*triple)
    d = det(m)
    if not d:
        return None
    columns = list(zip(*m))
    nums = [det(columns[:i] + [rhs] + columns[i+1:]) for i in range(3)]
    k = gcd(d, *nums) * (1 if d > 0 else -1)
    return tuple(v // k for v in (*nums, d))


BITS = tuple(product((0, 1), repeat=3))
ALL = frozenset(BITS)
BOX = [(tuple(s * int(i == j) for j in range(3)), min(s, 0))
       for i in range(3) for s in (-1, 1)]


def margin(y, oriented, scale):
    # distance >= 1/scale, as coefficients . z >= rhs
    a = [1 if not b else (0 if oriented else -1) for b in y]
    return tuple(scale * v for v in a), 1 - (0 if oriented else scale * sum(y))


def incident(triples, planes):
    """Return each actual vertex with the set of rows tight there."""
    result = {}
    for tri in triples:
        p = solve(tri)
        if p is None or p in result:
            continue
        x, y, z, d = p
        slacks = [a*x + b*y + c*z - d*r for (a, b, c), r in planes]
        if min(slacks) >= 0:
            result[p] = {i for i, s in enumerate(slacks) if not s}
    return result


def observed(yes, oriented, scale):
    planes = BOX + [margin(y, oriented, scale) for y in ALL - yes]
    vertices = incident(combinations(planes, 3), planes)
    faces = {frozenset(vertices)}
    for i in range(len(planes)):
        tight = {p for p, active in vertices.items() if i in active}
        faces.update({f & tight for f in faces})
    exact, traces = set(), set()
    for face in faces:
        accepted = frozenset(p[:3] for p in face if p[3] == 1)
        if accepted:
            assert accepted <= yes
            traces.add(accepted)
            if len(accepted) == len(face):
                exact.add(accepted)
    return exact, traces


CUBES = [frozenset(p for p in ALL if all(a == b or a == 2 for a, b in zip(pattern, p)))
         for pattern in product((0, 1, 2), repeat=3)]


def adjacent(x, y):
    return sum(a != b for a, b in zip(x, y)) == 1


def prediction(yes, unit):
    exact, traces = set(), set()
    for cube in CUBES:
        inside = yes & cube
        if not inside:
            continue
        missing = cube - yes
        traces.add(inside)
        if not missing or (unit and not any(adjacent(a, b) for a, b in combinations(missing, 2))):
            exact.add(inside)
    if unit:
        for y in ALL - yes:
            near = [x for x in yes if adjacent(x, y)]
            for size in range(1, len(near) + 1):
                for subset in combinations(near, size):
                    exact.add(frozenset(subset))
                    traces.add(frozenset(subset))
    return exact, traces


def main():
    counts = [0, 0]
    for mask in range(1, 2**len(BITS) - 1):
        yes = frozenset(x for i, x in enumerate(BITS) if mask >> i & 1)
        increasing = all(not all(a <= b for a, b in zip(x, y))
                         for x in yes for y in ALL - yes)
        for scale in (1, 2):
            got = observed(yes, False, scale)
            assert got == prediction(yes, scale == 1), (mask, scale)
            counts[0] += 1
            if increasing and scale == 1:
                simple = {yes & c for c in CUBES if yes & c and len(c - yes) <= 1}
                extra = got[0] - simple
                assert simple <= got[0]
                for face in extra:
                    assert any(all(adjacent(x, y) for x in face) for y in ALL - yes)
        if increasing:
            assert observed(yes, True, 2) == prediction(yes, False)
            counts[1] += 1
    assert counts == [508, 18]
    print(f"3-cube: {counts[0]} ordinary cases (unit and half), {counts[1]} oriented (half)")


if __name__ == "__main__":
    main()
