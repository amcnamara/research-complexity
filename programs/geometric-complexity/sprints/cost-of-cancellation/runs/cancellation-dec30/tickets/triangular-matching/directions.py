"""Double the K4 graph and check all formal ternary resolutions exactly."""

from itertools import product
from faces import GRID, pre


def doubled():
    # Original five hinges from faces.md including a redundant split.
    matrix = [(), (), (0, 0), (0, 0, -1), (1, -1, 1, 1)]
    rows = []
    for i, row in enumerate(matrix):
        for sign in (1, -1):
            new = [0] * len(rows)
            for j, a in enumerate(row):
                new[2*j] = sign * max(0, sign*a)
                new[2*j+1] = -sign * max(0, -sign*a)
            rows.append(new)
    # c=(0,0,0,0,1) plus one neutral unit per pair, then a last hinge.
    rows.append([1, -1]*4 + [2, -1])
    return rows


def check():
    a = doubled()
    for i, row in enumerate(a):
        assert len(row) == i
        assert all(b * (-1)**(i+j) >= 0 for j, b in enumerate(row))
    for w in GRID:
        v, x, y = w
        h = []
        for i, b in enumerate([v, v, x, y, 0]):
            for slot in (2*i, 2*i+1):
                z = b + sum(c*t for c, t in zip(a[slot], h, strict=True))
                assert z == pre(w)[i]
                h.append(max(0, z))
        assert sum(c*t for c, t in zip(a[-1], h, strict=True)) == max(0, x, y)
    scale = 2**len(a)
    masks = 0
    for s in product((0, 1, 2), repeat=len(a)):
        # Each s[j] is twice the fraction at j.
        lam = [0]*(len(a)-1) + [scale]
        for i in reversed(range(len(a))):
            assert s[i]*lam[i] % 2 == 0
            d = s[i]*lam[i]//2
            for j, c in enumerate(a[i]):
                lam[j] += d*c
        assert all((-1)**j*v >= scale*s[-1]//2 for j, v in enumerate(lam[:-1]))
        if s[-1] == 0:
            assert not any(lam[:-1])
        masks += 1
    print(f"prices={len(GRID)}, ternary masks={masks}, lifted hinges={len(a)}")


if __name__ == "__main__":
    check()
