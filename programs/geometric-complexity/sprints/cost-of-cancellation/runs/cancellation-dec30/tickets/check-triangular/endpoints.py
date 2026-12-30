"""Exact tests of a four-dimensional example, using only the standard library.

The 4-bit labels select a lower (0) or upper (1) endpoint in order t1,...,t4.
The projected target is the horizontal segment [-1,1] at height zero.
"""
from itertools import product


def corner(cap, label):
    a, b, d, e = label
    t4 = cap * e
    t3 = (3 - t4) * d
    t2 = (1 + t4) * b
    t1 = (4 + t2 - t3 + t4) * a
    return t1, t2, t3, t4


def image(t):
    t1, t2, t3, t4 = t
    return t1 - t4, t2 - t3 - t4


def dot(p, t):
    return sum(a * b for a, b in zip(p, t, strict=True))


def winners(points, price):
    values = {label: dot(price, t) for label, t in points.items()}
    best = max(values.values())
    return best, frozenset(lab for lab, val in values.items() if val == best)


def check():
    labels = list(product((0, 1), repeat=4))
    lifts = [{m: corner(c, m) for m in labels} for c in (1, 2)]
    images = [{m: image(t) for m, t in lift.items()} for lift in lifts]
    for lift in lifts:
        assert len(set(lift.values())) == 16
        for _, t2, t3, t4 in lift.values():
            assert min(4 + t2 - t3 + t4, 1 + t4, 3 - t4) >= 1

    # Prescribe each adjusted sign pattern, then recover a raw price.
    # Inspect every endpoint directly, without using a predicted optimum.
    faces = set()
    for z in product((-1, 0, 1), repeat=4):
        r1, r2, r3, r4 = (max(0, zi) for zi in z)
        u = z[0], z[1] - r1, z[2] + r1, z[3] - r1 - r2 + r3
        expected = frozenset(m for m in labels if all(
            zi == 0 or bit == (zi > 0) for bit, zi in zip(m, z, strict=True)))
        (h1, f1), (h2, f2) = (winners(lift, u) for lift in lifts)
        assert f1 == expected == f2
        assert h1 == 4 * r1 + r2 + 3 * r3 + r4 and h2 - h1 == r4
        faces.add(f1)
    assert len(faces) == 81

    prices = list(product(range(-2, 3), repeat=2))
    traces = []
    for x, y in prices:
        (h1, f1), (h2, f2) = (winners(points, (x, y)) for points in images)
        assert f1 == f2 and h2 - h1 == abs(x)
        traces.append([frozenset(img[m] for m in f1) for img in images])

        # One unit of bias can change the comparison on an entire ray.
        a = max(0, x)
        b = max(0, y + a + 1)
        d = max(0, -y - a)
        biased = max(0, a + b - d - x - y)
        assert abs(biased - abs(x)) <= 1

    for left, right in product(traces, repeat=2):
        assert (left[0] <= right[0]) == (left[1] <= right[1])
    assert len(set(map(tuple, traces))) == 9
    m, n = (0, 0, 0, 1), (0, 1, 1, 1)
    for img in images:
        assert {m, n} <= winners(img, (-1, 0))[1]
    assert images[0][m] == images[0][n] == (-1, -1)
    assert (images[1][m], images[1][n]) == ((-2, -2), (-2, 0))
    print("81 lifted faces, 9 projected faces, 625 ordered price pairs")
    print("The winning labels 0001 and 0111 coincide only at cap one.")


if __name__ == "__main__":
    check()
