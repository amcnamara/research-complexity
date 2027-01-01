"""Fixed scalar and tangent inequalities used in the separated-contact test."""

from itertools import combinations, product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def normalized_slope():
    # Check the predicted center and signed tips of the published unit grid.
    counts = 0
    for d, r in product((-1, 0, 1), range(-8, 9)):
        # d + r/24 is strictly inside the center's half-step neighborhood.
        q = 24 * d + r
        for j in (-1, 0, 1):
            assert (q - 24 * j) ** 2 >= r**2
            assert ((q - 24 * j) ** 2 == r**2) == (j == d)
            for sign in (-1, 1):
                dist = (q - 24 * j - 12 * sign) ** 2
                assert dist >= (12 - abs(r)) ** 2
                if dist == (12 - abs(r)) ** 2:
                    assert abs(2 * j + sign - 2 * d) == 1
                    assert (2 * j + sign - 2 * d) * r >= 0
                counts += 1
    return counts


def selector_tangents():
    # The omitted slot is always singleton zero. Test changing which
    # singleton is pinned and tangent vectors involving the omitted slot.
    count = 0
    for n in range(2, 10):
        pairs = list(combinations(range(n), 2))
        dim = n + len(pairs)
        pivot = [-1] * n + [0] * len(pairs)
        for j in range(n):
            u = [-int(i == j) for i in range(n)] + [-int(j in edge) for edge in pairs]
            assert dot(u, pivot) == 1
            for i, k in combinations(range(dim), 2):
                v = [0] * dim
                if u[i] == u[k] == 0:
                    v[i], v[k] = 1, -1
                else:
                    v[i], v[k] = u[k], -u[i]
                assert dot(u, v) == 0 and dot(v, v) > 0
                y = [a - dot(v, pivot) * b for a, b in zip(v, u, strict=True)]
                assert dot(y, pivot) == 0
                z = y[1:]
                assert dot(v, v) <= dim * dot(z, z)
                assert dot(z, z) <= (dim + 1) ** 2 * dot(v, v)
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    print("grid tip checks", normalized_slope())
    print("tangent checks", selector_tangents())
