"""A supplied integer octagon with side walls. No search for vertices or extrema."""

from itertools import product

SIGNS = (-1, 1)


def table(extra, shift):
    # Paired offsets 8+shift, 8-shift, diagonals 12, horizontal sides at +-8.
    zero = (0,) * extra
    rows = [((i, 0) + zero, 8 + i * shift) for i in SIGNS]
    rows += [((0, j) + zero, 8) for j in SIGNS]
    rows += [((i, j) + zero, 12) for i, j in product(SIGNS, repeat=2)]
    for k in range(extra):
        for i, j in product(SIGNS, repeat=2):
            rows.append(((i, 0) + tuple(j * int(k == l) for l in range(extra)), 24))

    # In every record the position in this list is the same vertex label.
    corners = [(8 * i + shift, (4 - i * shift) * j) for i, j in product(SIGNS, repeat=2)]
    corners += [(4 * i, 8 * j) for i, j in product(SIGNS, repeat=2)]
    if extra:
        corners += [(0, 8 * j) for j in SIGNS]
    for x, y in corners:
        for signs in product(SIGNS, repeat=extra):
            point = (x, y) + tuple(j * (24 - abs(x)) for j in signs)
            active = []
            for normal, bound in rows:
                value = sum(i * j for i, j in zip(point, normal, strict=True))
                assert value <= bound
                if value == bound:
                    active.append(normal)
            assert len(active) == (1 + 2 * extra if x == 0 else 2 + extra)
            yield point, tuple(active)


def control():
    records = moved = normals = 0
    for extra in range(6):
        base = list(table(extra, 0))
        for shift in (1, 2, 3):
            plus = list(table(extra, shift))
            minus = list(table(extra, -shift))
            assert {tuple(-v for v in p) for p, _ in plus} == {p for p, _ in minus}
            for (p, a), (q, b), (r, c) in zip(base, plus, minus, strict=True):
                records += 1
                assert a == b == c
                assert all(y + z == 2 * x for x, y, z in zip(p, q, r, strict=True))
                if p == q:
                    continue
                moved += 1
                # Within each moved cone the first components have a common
                # strict sign and dominate the norm of every transverse part.
                for w in a:
                    assert w[0] * p[0] > 0
                    assert w[0] ** 2 >= sum(z * z for z in w[1:])
                    normals += 1
    return records, moved, normals


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    print("vertex triples, moved triples, incident normals", control())
