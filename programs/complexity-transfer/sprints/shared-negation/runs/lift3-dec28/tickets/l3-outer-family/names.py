"""Exhaustive small tests of the name and auxiliary-space assertions."""

from itertools import product
from math import isqrt

from family import parity, space


def units(n):
    return [1 << i for i in range(n)]


def act(rows, x):
    return sum(parity(row, x) << i for i, row in enumerate(rows))


def pooled():
    # Two auxiliary lists can supply arbitrary independent bits at
    # coordinates three and four in the base name space. The two free
    # data coordinates are restricted to any one of three hyperplanes.
    cases = missed = high = 0
    widths = (3, 4)
    for rows in product(range(1, 16), repeat=4):
        if len(space(rows)) != 16:
            continue
        images = [act(rows, x) for x in range(16)]
        # Here X is exactly the subspace of normals on the first two
        # coordinates carried by the initial three rows.
        normals = [z for z in range(1, 4) if z in space(rows[:3])]
        assert len(normals) in (1, 3)
        for z in normals:
            killed = [x for x in range(16) if not parity(z, x)]
            for r in widths:
                mask = (1 << r) - 1
                full_pool = {images[x] & mask for x in killed}
                absent = [x for x in units(4) if images[x] & mask not in full_pool]
                assert absent == [x for x in units(4) if parity(z, x)]
                missed += len(absent)
                for keep in (3, 7, 11):
                    smaller_pool = {images[x & keep] & mask for x in killed}
                    assert not any(images[x] & mask in smaller_pool for x in absent)
            cases += 1
        # Two globally missing dimensions, even with the full domain.
        possible = {images[x] & 7 for x in (0, 1)}
        assert sum((images[x] & 7) not in possible for x in units(4)) >= 2
        high += 1
    # An ineligible shorter projection can still have all names.
    assert {x & 3 for x in range(16) if not parity(4, x)} == set(range(4))
    assert 4 not in {x & 7 for x in range(16) if not parity(4, x)}
    return cases, missed, high


def adaptive():
    # Lose two directions on the first two base coordinates. Include
    # every basis change whose initial three rows retain both. Try every
    # single auxiliary column, even after seeing the mask.
    cases = restored = 0
    for rows in product(range(1, 16), repeat=4):
        if len(space(rows)) != 16 or not {1, 2} <= space(rows[:3]):
            continue
        images = [act(rows[:3], x) for x in range(16)]
        for aux in range(16):
            possible = {images[x] for x in space([4, 8, aux])}
            assert any(images[x] not in possible for x in units(4))
            cases += 1
        assert {images[x] for x in space([4, 8, 1, 2])} == set(range(8))
        restored += 1
    return cases, restored


def margins():
    # Large powers and neighbors to test floors, version constants and
    # the unrounded failure exponent. No sampling of circuits.
    c = 1 << 64
    checks = eligible = 0
    for exponent in (256, 511, 768, 1024, 1501, 2048, 4096):
        for n in ((1 << exponent)-512, 1 << exponent, (1 << exponent)+512):
            s = 1 << (((n-1).bit_length()+1)//2)
            assert s*s >= n and (s//2)**2 < n
            u = (n+1).bit_length()
            p = c*s
            H = p.bit_length()-1
            B = s*s//(256*p*(H+1))
            assert B >= 1 and H+1 <= 2*u
            assert s <= 1024*c*u*B
            assert 8*B*(n.bit_length()-1)*256*c >= s
            F = (16*n*512*c+s-1)//s
            F += (F+1) % 2
            old = (16*n+B-1)//B
            assert F % 2 and F*s >= 16*n*512*c and old > F
            f = 2*(1+isqrt(48*u-1))
            g = (n//32).bit_length()-1
            d = n//2048
            for lists in (1, 16*u+1):
                k = 1+lists*(2*f+6)
                lag = 0 if k <= g else k
                for small in (1, 1 << (exponent//4), 1 << (3*exponent//8)):
                    if small*(9*s+10*g+lag) < d//k:
                        eligible += 1
                    J = p*small
                    budget = small*(2*s+9*g)+J*(10*g+k-1)
                    if budget <= d//8:
                        R = d//(8*J)
                        assert R >= 1 and 4*(budget+J*R) <= d
                        checks += 1
    return checks, eligible


if __name__ == "__main__":
    print("normal cases, missed names over two ranks, global deficits", pooled())
    print("one auxiliary, two auxiliaries restoring coverage", adaptive())
    print("version and adaptive budget checks", margins())
