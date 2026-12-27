"""Exact checks of the finite cases in planes.md. No cover enumeration."""
from fractions import Fraction as F
from itertools import product


def counts():
    end = F(3, 8)
    assert (15 - 7*end)/(32 - 15*end) == F(99, 211)
    minimum = 32 - 32*end + 7*end**2
    assert minimum == 20 + F(63, 64)
    assert 4 + 25*end - 7*end**2 < 13
    assert 22*15 - 17*13 < 15*8
    # Heavy inequality is affine in z. Check both endpoints.
    for a, s in product(range(1, 18), range(9)):
        if 3*s >= 8*a:
            assert all((8-8*z)*s > 1+(15-7*z)*a for z in (0, end))
    remaining = []
    for c, r, j in product(range(6, 33), range(21, 26), range(1, 6)):
        if r+j+1 > 33-c or r+j < 24:
            continue
        dim = 32-c-r-j
        clean_rank = min(2, 26-r)  # weight strictly larger than 26-r
        if dim < clean_rank:
            continue
        assert (dim, c, r+j) == (2, 6, 24)
        # Strictly fewer than this real number can fail the triangle test.
        assert r - 4*(r-minimum) > 14
        remaining.append((r, j))
    assert remaining == [(21, 3), (22, 2), (23, 1)]
    print("Counts before the translate test:", remaining)


def projected_mass():
    for k in range(7):
        overlap = 15-k + max(0, 2*k-6)
        assert overlap >= 12
    # Two projected points, with an arbitrary mask of axes for each.
    for masks in product(range(8), repeat=2):
        caps = [1 if m.bit_count() == 1 else F(1, 5) for m in masks]
        total = sum(min(1, sum(c for m, c in zip(masks, caps) if m >> i & 1))
                    for i in range(3))
        assert total <= 2
    print("Checked 64 patterns of use by the three axes.")


def triangles():
    bits = list(product((0, 1), repeat=3))[1:-1]
    classes = {min(t, tuple(1-x for x in t)) for t in bits}
    assert len(classes) == 3
    tested = 0
    for a, b, x, y in product(bits, repeat=4):
        # a and b are coordinates on the first triangle, x and y on the second.
        for sign in (-1, 1):
            if all(a[i]-a[0] == sign*(b[i]-b[0]) for i in (1, 2)):
                if all(x[i]-x[0] == sign*(y[i]-y[0]) for i in (1, 2)):
                    assert all(x[i] == (y[i] if sign == 1 else 1-y[i])
                               for i in range(3))
                    tested += 1
    assert tested == 72
    assert 26 - (3*16//2 - 6) + len(classes) == 11 < 15
    print("Checked 72 compatible pairs of signed coordinate patterns.")


if __name__ == "__main__":
    counts()
    projected_mass()
    triangles()
