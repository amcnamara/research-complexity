"""Exact small checks for directions of faces and endpoint switches."""

from itertools import combinations, product
from math import gcd


def line(a):
    # Primitive representative up to sign, zero discarded by callers.
    sign = next((1 if x > 0 else -1 for x in a if x), 0)
    if sign == 0:
        return None
    return tuple(sign * x // gcd(*a) for x in a)


def switches(columns):
    yield from columns
    for a, b in combinations(columns, 2):
        for s in [-1, 1]:
            yield tuple(x + s * y for x, y in zip(a, b))


def images(columns):
    return set(map(line, switches(columns))) - {None}


def face(mask):
    # On the face with no row pairs, all choices of the exit flags occur.
    ends = []
    for x in (0, 1):
        for flags in product(range(2), repeat=len(mask)):
            penalty = 0
            for y, s in zip(flags, mask):
                diff = x + y - 2 * x * y
                assert diff == x ^ y
                penalty += {1: diff, 0: y, -1: 1 - diff}[s]
            if not penalty:
                ends.append(flags)
    a, b = ends
    assert tuple(v - u for u, v in zip(a, b)) == mask
    return line(mask)


def checks():
    for d in (2, 3):
        forced = {face(v) for v in product((-1, 0, 1), repeat=d) if any(v)}
        units = [tuple(int(i == j) for j in range(d)) for i in range(d)]
        assert images(units) <= forced
        assert len(images(units)) == d * d
        assert len(forced) == (3**d - 1) // 2
        print(f"{d} ports: {len(forced)} lines, {d * d} endpoint lines")
    tetrahedron = [(1, s, t) for s, t in product([-1, 1], repeat=2)]
    assert images(tetrahedron) == forced

    # Rank-three sections in the root configuration on five coordinates.
    e = [tuple(int(i == j) for j in range(5)) for i in range(5)]
    rays = images(e)

    def eliminate(v, basis):
        for pos, b in basis:
            if v[pos]:
                v = tuple(b[pos] * x - v[pos] * y for x, y in zip(v, b))
        return v

    count = 0
    peak = 0
    for triple in combinations(sorted(rays), 3):
        basis = []
        for v in triple:
            w = eliminate(v, basis)
            if any(w):
                basis.append((next(i for i, x in enumerate(w) if x), w))
        if len(basis) == 3:
            count += 1
            peak = max(peak, sum(not any(eliminate(v, basis)) for v in rays))
    assert peak == 9
    print(f"{count} bases tested in rank five, section maximum {peak}")


if __name__ == "__main__":
    checks()
