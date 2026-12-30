"""Small exact checks of simultaneous translations, rank and balanced restrictions."""

from fractions import Fraction
from itertools import product, combinations, permutations
from math import factorial


def val(x, i):
    return (x >> i) & 1


def parity(x):
    return x.bit_count() & 1


def bitset(xs):
    return sum(1 << i for i in xs)


def square(x, m):
    return [[val(x, r*m+j) for j in range(m)] for r in range(m)]


def binary_rank_3(x):
    rows = [(x >> (3*i)) & 7 for i in range(3)]
    values = {0}
    for row in rows:
        values |= {u ^ row for u in values}
    return len(values).bit_length()-1


def det(mat):
    if not mat:
        return 1
    return sum((-1)**j * v * det([row[:j]+row[j+1:] for row in mat[1:]])
               for j, v in enumerate(mat[0]) if v)


def translation():
    count = 0
    for check in range(1, 64):
        # Total parity and a second parity. The indicated two columns
        # generate their image; every other coordinate is free.
        sig = lambda x: (parity(x), parity(x & check))
        pivots = [0, 256, check & -check, 256 | (check & -check)]
        flip = {sig(x): x for x in pivots}
        assert len(flip) == 4
        for e in range(1, 512):
            if sig(e) != (0, 0) or e & pivots[-1]:
                continue
            t = binary_rank_3(e)
            p = None
            for rows in combinations(range(3), t):
                for cols in permutations(range(3), t):
                    cells = bitset(i*3+j for i, j in zip(rows, cols))
                    if cells & e == cells:
                        p = cells
                        break
                if p:
                    break
            assert p and p.bit_count() == t
            g = p ^ flip[sig(p)]
            assert sig(g) == (0, 0) and g & e == p
            for b in (0, 79, 314, 511):
                a = b ^ e
                assert sig(a) == sig(b) == sig(a ^ g) == sig(b ^ g)
                out = [val(a, i)-val(b, i)-val(a ^ g, i)+val(b ^ g, i) for i in range(9)]
                assert [abs(x) for x in out] == [2*val(p, i) for i in range(9)]
                assert abs(det([[out[i*3+j] for j in cols] for i in rows])) == 2**t
                count += 1
    print(count, 'binary rank and common translation checks')


def canceled():
    # One repeated coordinate of the opposite contributions.
    count = 0
    for a, b in product(range(8), repeat=2):
        pieces = []
        for i, j in ((0, 1), (1, 0)):
            for orientation, extra in product((0, 1), repeat=2):
                r = int((val(a, i), val(a, j)) == (orientation, extra))
                c = int((val(b, i), val(b, j)) == (1-orientation, 1-extra))
                pieces.append((-1)**i * (1+val(a, 2)) * r * c)
        assert sum(pieces) == 0
        assert sum(pieces[:4]) == (1+val(a, 2))*int(a ^ b == 3 or a ^ b == 7)
        count += 1
    print(count, 'checks of cancellation between raw cells')


def thinning():
    total = 0
    for m in (2, 3, 4):
        for k in range(1, m+1):
            p = Fraction(k, m)
            single, double = [0]*(m*m), [[0]*(m*m) for _ in range(m*m)]
            choices = list(combinations(range(m), k))
            count = len(choices)**m
            for selected in product(choices, repeat=m):
                cells = [i*m+j for i in range(m) for j in selected[i]]
                assert len(cells) == m*k
                for i in cells:
                    single[i] += 1
                    for j in cells:
                        double[i][j] += 1
            assert all(x == p*count for x in single)
            assert all(x <= p*p*count for i, row in enumerate(double)
                       for j, x in enumerate(row) if i != j)
            total += count
    print(total, 'balanced cuts with all single and pair inclusion counts')


def matching():
    count = 0
    for m in (2, 4, 6, 8):
        flips = 0
        for perm in permutations(range(m)):
            h = bitset(i*m+j for i, j in enumerate(perm))
            assert parity(h) == 0 and parity(h & ((1 << m)-1)) == 1
            flips += 1
        assert flips == factorial(m)
        count += flips
    # Four copies, the two global parity groups, and two row tests per
    # parity are alternatives. Test the actual matrix products at m=2.
    for a, b in product(range(16), repeat=2):
        old = int(parity(a) == parity(b) and parity(a & 3) == parity(b & 3))
        odd = parity(a ^ b)
        split = int(not odd and parity((a ^ b) & 3))
        assert old+odd+split == 1
        x, y = square(a, 2), square(b, 2)
        for i, j in product(range(2), repeat=2):
            d = x[i][j]-y[i][j]
            c = 2*int(i == j)
            assert (odd+old)*d + split*((-y[i][j]-c)+(x[i][j]+c)) == d
    print(count, 'permutations and 256 ordered matching-control pairs')


if __name__ == '__main__':
    translation()
    canceled()
    thinning()
    matching()
