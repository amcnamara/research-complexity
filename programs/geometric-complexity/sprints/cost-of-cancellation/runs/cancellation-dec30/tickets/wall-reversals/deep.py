"""Check the deep matching control, square restriction and retry arithmetic."""
from itertools import product
from math import comb

from routes import GRID, LEFT, M, NET, PERMS, RIGHT, W, dot, network, sensitivity


def sorted_rows():
    # When collecting hinges, the affine part substitutes the second slot.
    # Each comparator therefore swaps the two raw wires. A formal injection
    # into a hinge is added to high and subtracted from low.
    a = list(range(1, M+1))
    raw, columns = [], []
    for j, (h, l) in enumerate(NET):
        raw.append(a[h]-a[l])
        a[h], a[l] = a[l], a[h]
        for col in columns:
            col[h], col[l] = col[l], col[h]
        col = [0]*M
        col[h], col[l] = 1, -1
        columns.append(col)
    out = [dot(W, col) for col in columns]
    assert all(raw) and all(out)
    print("collected edges from first and to last chain", raw, out)


def chains():
    tests = 0
    for p in PERMS:
        for c in GRID:
            C = max(c)
            for H in (-1, 0, 1):
                u = tuple(k + (i+1)*H for i, k in enumerate(p))
                up = tuple(k+max(0, j) for k, j in zip(u, c))
                for last in (-1, 30, 80):
                    v = max(last, dot(W, network(u)[0]))
                    vp = max(last, dot(W, network(up)[0]))
                    assert vp >= v and (C > 0 or vp == v)
                    for R in (-1, 0, 1):
                        P = R + max(0, -R+v-vp)
                        assert max(P, C) == max(0, C, R)
                        tests += 1
    print("deep control guard tests", tests)
    # A strictly winning center with all marked chain entries active.
    for p in (LEFT, RIGHT):
        b, s = network(p)
        assert all(sensitivity(s))
        V = dot(b, W)
        assert V > 0
        assert all(max(p[:i]) <= M for i in range(1, M+1))
        R = -1
        def score(perturb):
            marked = V + perturb  # all late comparators propagate the input
            return max(R+max(0, -R+V-marked), -2, V-240, marked-300, -4)
        assert score(0) == 0 and score(0.5) == -0.5 and score(-0.5) == 0.5


def square():
    # Two retained bits, three dropped bits. All quadratic rows in {-1,0,1}
    # on the four retained price coordinates, with a dropped-bit term.
    L, ok = 3, 0
    values = []
    for s, a, b in product(range(L), repeat=3):
        values.append((s*s, -a*a-2*s*a, -b*b-2*s*b, -2*a*b, 2*s-1))
        for x, y in product((0, 1), repeat=2):
            winners = [t for t in range(8) if s*s-(s+a*x+b*y-t)**2 == s*s]
            assert winners == [s+a*x+b*y]
            ok += 1
    tested = 0
    for row in product((-1, 0, 1), repeat=5):
        if not any(row[:-1]):
            continue
        assert sum(dot(row, v) == 0 for v in values) <= 2*L**2
        tested += 1
    print("unique square extensions, grid row bounds", ok, tested)


def retries():
    # Union bound for failure sets of size d, and log M >= g*d implies k >= d.
    count = 0
    for g, d in product(range(1, 17), range(1, 21)):
        assert comb(2*d, d)*(2**(g*d)-1) < 2**(3*g*d)
        count += 1
    for m in (10000, 50000, 100000):
        for budget in (m, m*m, m**5):
            g = (2*(m+1)*(budget+1)-1).bit_length()
            d = m // (20*g)
            r = m-15*g*d
            assert 4*r >= m and d >= 1
            assert 3**r >= 2**r * 2*budget * 2**(g*d)
            assert (1+2*budget)**(d-1) < 2**(g*d)
    print("retry inequalities", count, "large parameter cases", 9)


if __name__ == "__main__":
    sorted_rows()
    chains()
    square()
    retries()
