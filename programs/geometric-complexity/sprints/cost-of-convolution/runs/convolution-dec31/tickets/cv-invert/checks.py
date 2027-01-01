"""Finite controls for the inversion audit. No input instances or optimization."""

from itertools import combinations, product


def masks():
    """Check the signed union identity at each possible membership pattern."""
    cases = 0
    for r in range(1, 10):
        terms = [(j, 1 if j.bit_count() % 2 else -1) for j in range(1, 1 << r)]
        assert len(terms) == 2**r - 1
        assert sum(sign == 1 for _, sign in terms) == 2 ** (r - 1)
        assert sum(j.bit_count() for j, _ in terms) == r * 2 ** (r - 1)
        for membership in range(1 << r):
            total = sum(sign for j, sign in terms if j & membership == j)
            assert total == int(membership != 0)
            cases += 1
    return cases


def cube():
    """A ternary word describes fixed signs or a free coordinate in each face."""
    sizes = []
    for d in range(2, 9):
        faces = list(product((-1, 0, 1), repeat=d))
        vertices = sum(0 not in face for face in faces)
        proper = len(faces) - 1
        assert vertices == 2**d and proper == 3**d - 1
        # Central chart u = (1,s). Opposite covectors are counted separately.
        orthants = {face[1:] for face in faces if face[0] == 1 and 0 not in face}
        assert len(orthants) == 2 ** (d - 1)
        sizes.append((d, 2 * d, vertices, proper, len(orthants)))
    return sizes


def square(count):
    """Check the given dual segments at heights 2(1+v) and unit grid spacing."""
    directions = []
    for v in range(1, count + 1):
        h = 2 * (1 + v)
        a, b = (h * (1 - v), h), (h * (1 + v), -h)
        # Chart covectors at the two endpoints and the peak of the given hat.
        assert [a[0] + s * a[1] for s in (v - 1, v, v + 1)] == [0, h, 2 * h]
        assert [b[0] + s * b[1] for s in (v - 1, v, v + 1)] == [2 * h, h, 0]
        delta = (b[0] - a[0], b[1] - a[1])
        assert delta[0] + v * delta[1] == 0
        directions.append(delta)
    pairs = 0
    for (a, b), (c, d) in combinations(directions, 2):
        assert a * d != b * c
        pairs += 1
    return pairs


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("membership patterns", masks())
    print("cube (dimension, rows, vertices, proper faces, chart orthants)", cube())
    print("square nonparallel pairs for 128 hats", square(128))
