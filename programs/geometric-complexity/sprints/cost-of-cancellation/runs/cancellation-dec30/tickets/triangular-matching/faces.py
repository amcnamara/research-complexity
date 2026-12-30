"""Exact K4 face and slack tests, in coordinates dual to (a, x, y)."""

from itertools import product

GRID = list(product(range(-2, 3), repeat=3))
MASKS = list(product((0, 1), repeat=5))
P = {(0, 0, 0), (0, 1, 0), (0, 0, 1)}  # translated by -M_0


def dot(x, y):
    return sum(i*j for i, j in zip(x, y, strict=True))


def pre(price):
    a, x, y = price
    z = [a, a, x, y - max(0, x)]
    z.append(sum(max(0, u) * c for u, c in zip(z, (1, -1, 1, 1), strict=True)))
    return tuple(z)


def compatible(s, z):
    return all((2*bit-1)*u >= 0 for bit, u in zip(s, z, strict=True))


def vertex(s, last):
    t5 = s[4] * last
    t4 = s[3] * (1 + t5)
    widths = (1+t5, 3-t5, 4-t4+t5, 1+t5, last)
    assert min(widths) >= 1
    t = tuple(bit * w for bit, w in zip(s, widths, strict=True))
    return widths, t, (t[0]+t[1], t[2], t[3])


def sub(x, y):
    return tuple(i-j for i, j in zip(x, y, strict=True))


def add(x, y):
    return tuple(i+j for i, j in zip(x, y, strict=True))


def face(points, w):
    h = max(dot(p, w) for p in points)
    return frozenset(p for p in points if dot(p, w) == h)


def endpoints(s, last):
    return vertex(s, last)[-1]


def main():
    fans = [[], []]
    ties = spurious = unique_spurious = 0
    for w in GRID:
        z = pre(w)
        allowed = [s for s in MASKS if compatible(s, z)]
        ties += len(allowed) > 1
        for last, fan in enumerate(fans, 1):
            corners = {s: endpoints(s, last) for s in MASKS}
            f = face(set(corners.values()), w)
            assert {s for s in MASKS if corners[s] in f} == set(allowed)
            fan.append(f)
        fq, fr = (fan[-1] for fan in fans)
        fp = face(P, w)
        # Every target vertex on the face has a synchronized pair.
        assert all(any(add(p, q) in fr for q in fq) for p in fp)
        assert max(dot(q, w) for q in fr) - max(dot(q, w) for q in fq) == max(0, w[1], w[2])
        assert all(max(dot(r, u) for r in fr) ==
                   max(dot(p, u) for p in fp) + max(dot(q, u) for q in fq)
                   for u in GRID)
        coherent = set()
        for s in allowed:
            q, r = vertex(s, 1), vertex(s, 2)
            lam, d, x = tuple(sub(b, a) for a, b in zip(q, r, strict=True))
            assert all(v == bit * a for v, bit, a in zip(d, s, lam, strict=True))
            if s[0] == s[1]:
                coherent.add(x)
            if x not in fp:
                spurious += 1
                unique_spurious += len(fp) == 1
            assert dot(w, x) == max(0, w[1], w[2])
            for u in GRID:
                zz = pre(u)
                assert max(0, u[1], u[2]) - dot(u, x) == sum(
                    (a-b)*max(0, h)+b*max(0, -h)
                    for a, b, h in zip(lam, d, zz, strict=True))
        assert coherent == fp
    assert unique_spurious > 0
    for i, j in product(range(len(GRID)), repeat=2):
        assert (fans[0][i] == fans[0][j]) == (fans[1][i] == fans[1][j])
        if fans[0][i] == fans[0][j]:
            assert face(P, GRID[i]) == face(P, GRID[j])
    i, j = GRID.index((-1, 2, 0)), GRID.index((1, 2, 0))
    assert fans[0][i] != fans[0][j] and face(P, GRID[i]) == face(P, GRID[j])
    assert sub(endpoints((1, 0, 1, 0, 1), 2),
               endpoints((1, 0, 1, 0, 1), 1)) == (1, 1, 0)
    print(f"prices={len(GRID)}, tied={ties}, image faces={len(set(fans[0]))}, "
          f"extraneous masks={spurious}, with unique target={unique_spurious}")


if __name__ == "__main__":
    main()
