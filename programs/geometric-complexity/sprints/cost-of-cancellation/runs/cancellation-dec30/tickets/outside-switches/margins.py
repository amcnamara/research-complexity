"""Test the affine direction and the room left in the average in averages.md."""
from itertools import product
from absorption import (C, E, M, U, add, col, dot, outside, prices, radius,
                        row, sets, zero)

families = [a for a in sets if 0 not in a]


def canonical(y, i, j, u):
    # The all-zero word is the anchor. All remaining choices are separated.
    indices = (0, y//4, i, i, j, j)
    order = tuple(sorted(indices))
    triple = order[2:4], order[4:], order[:2]
    point = outside(indices), add(U[y], u)
    bound = radius(triple[1], triple[2])-E
    assert max(map(abs, point[1])) + M-2*E <= bound
    return point, col(point, (0,)*16, triple, (point[1], bound), 1)


def displacement(v):
    # Stored columns are twice their value.
    return (0,)*28 + tuple(-2*x for x in v) + tuple(2*x for x in v) + (0,)


def data():
    a = families[0]
    i = a[0]
    _, orig = canonical(4*i, i, i, zero)
    for k in range(7):
        unit = tuple(int(h == k) for h in range(7))
        assert 2*C*M >= 1
        _, altered = canonical(4*i, i, i, unit)
        assert add(orig, displacement(unit)) == altered
    count = 0
    for w, z in prices:
        if z == zero:
            continue
        sign = tuple((v > 0)-(v < 0) for v in z)
        f, h = row(w, z)
        acc = []
        for a in families:
            y = max((4*x+t for x in a for t in range(4)), key=lambda i: dot(z, U[i]))
            i, j = max(a), min(a)
            size = radius((i, i), (j, j))
            assert all(size >= radius((p, p), (q, q)) for p, q in product(a, repeat=2))
            point, vector = canonical(y, i, j, tuple(size*t for t in sign))
            assert dot(f, vector) == 2*(h-dot(w, point[0])-dot(z, point[1]))
            acc.append(vector)
        step = tuple((M-2*E)*v for v in sign)
        change = displacement(step)
        before = add(*acc)
        after = add(before, *(change for _ in acc))
        assert min(after) >= 0
        assert dot(f, before)-dot(f, after) == 2*len(acc)*(M-2*E)*sum(map(abs, z))
        count += 1
    print("affine directions, tied or strict primaries, nonzero price tests",
          len(zero), len(families), count)


if __name__ == "__main__":
    data()
