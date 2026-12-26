"""Exact finite checks for the profile comparison on eight cells. No dependencies."""

from fractions import Fraction as F
from itertools import product


CELLS = range(8)
NORMALS = range(1, 8)
CHI = [tuple((-1)**((a & x).bit_count()) for x in CELLS) for a in CELLS]
PLANES = tuple(tuple(x for x in CELLS if CHI[a][x] == sign)
               for a in NORMALS for sign in (1, -1))


def coefficients(p):
    return [sum(p[x]*CHI[a][x] for x in CELLS) for a in NORMALS]


def check_signs():
    families = {}
    reverse = set()
    for c, flip, sign in product(CELLS, CELLS, (-1, 1)):
        row = tuple(sign*CHI[a][c]*(-1 if a == flip else 1) for a in NORMALS)
        assert row not in families
        families[row] = (c, flip, sign)
        if flip and sign < 0:
            reverse.add(row)
        for x in CELLS:
            indicator = int(x == c)
            direct = sum(row[a-1]*CHI[a][x] for a in NORMALS)
            base = 8*indicator - 1
            adjustment = 2*CHI[flip][x]*CHI[flip][c] if flip else 0
            assert direct == sign*(base-adjustment)
    assert len(families) == 128 and len(reverse) == 56
    for row in reverse:
        for i in range(7):
            assert row[:i]+(-row[i],)+row[i+1:] not in reverse
    assert len(set(PLANES)) == 14
    for h in PLANES:
        assert sum(map(abs, coefficients([int(x in h) for x in CELLS]))) == 4
    print("128 sign patterns, 56 reverse inequalities and 14 planes passed")


def profiles(total, cap, length=8):
    if length == 1:
        if 0 <= total <= cap:
            yield (total,)
        return
    for x in range(max(0, total-(length-1)*cap), min(total, cap)+1):
        for rest in profiles(total-x, cap, length-1):
            yield (x,)+rest


def check_grid(n):
    tested = basic = outside = sharp = 0
    for p in profiles(n, n//4):
        tested += 1
        defect = 0
        worst = None
        for h in PLANES:
            mass = sum(p[x] for x in h)
            if 2*max(p[x] for x in h) > mass:
                break
            d = 2*mass-4*min(p[x] for x in h)-n
            if d > defect:
                defect = d
                worst = h
        else:
            basic += 1
            excess = sum(map(abs, coefficients(p)))-n
            assert max(0, excess) == 2*defect
            assert 5*defect <= n
            if not defect:
                continue
            outside += 1
            c = min(worst, key=p.__getitem__)
            # All units remain integer after quadrupling the denominator.
            q = [4*u for u in p]
            q[c] += defect
            left = defect
            for x in worst:
                if x != c:
                    t = min(left, q[x])
                    left -= t
                    q[x] -= t
            assert left == 0 and min(q) >= 0 and sum(q) == 4*n
            assert sum(abs(q[x]-4*p[x]) for x in CELLS) == 2*defect
            assert sum(map(abs, coefficients(q))) == 4*n
            if 5*defect == n:
                sharp += 1
                assert all(10*p[x] == (0 if x == c else 2*n if x in worst else n)
                           for x in CELLS)
    assert sharp == (56 if n % 10 == 0 else 0)
    print("denominator, capped, basic, outside, sharp", n, tested, basic, outside, sharp)


def check_witness():
    p = [F(x, 10) for x in (0, 2, 2, 2, 1, 1, 1, 1)]
    q = [F(x, 60) for x in (3, 11, 11, 11, 6, 6, 6, 6)]
    assert sum(p) == sum(q) == 1
    assert sum(map(abs, coefficients(p))) == F(7, 5)
    assert sum(abs(a-b) for a, b in zip(p, q))/2 == F(1, 20)
    assert sum(map(abs, coefficients(q))) == 1
    for n in (1, 2, 3, 10, 100):
        cell_size = 2**(3*n-3)
        cap = F(1, 5*cell_size)
        overlap = sum(min(x/cell_size, cap) * cell_size for x in p[:4])
        assert overlap == F(3, 5)
        assert 2**(2*n)*cap == F(8, 5*2**n)
    # One plane gets weight 1/5 and six planes receive 2/15 each.
    for x in CELLS:
        mass = F(int(x < 4), 20) + sum(F(int(CHI[a][x] == -1), 30)
                                      for a in NORMALS if a != 4)
        assert mass == q[x]
    print("Witness and seven-plane correction have TV 1/20")


if __name__ == "__main__":
    check_signs()
    check_witness()
    for denominator in (8, 10, 12, 16, 20):
        check_grid(denominator)
