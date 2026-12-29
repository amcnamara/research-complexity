"""Three-bit unate classifiers in every orientation, plus order valuations."""

from itertools import combinations, product
from fractions import Fraction

from controls import tables


def checks():
    m = 3
    cube = range(1 << m)
    ops = list(tables(m))
    tested = 0
    values = 0
    for x, y in product(cube, repeat=2):
        # Singleton laws. Every projection is monotone in the uncomplemented slots.
        t = max(int(x in f)-int(y in f) for f in ops)
        for bits in cube:
            costs = t*bits.bit_count() + (y & bits).bit_count() - (x & bits).bit_count()
            for f in ops:
                a, b = int((x ^ bits) in f), int((y ^ bits) in f)
                assert costs >= a-b-t
                tested += 1
                if y != 0:
                    continue
                r = (x & bits).bit_count()
                height = 0
                for j in range(1, bits.bit_count()+2):
                    lifted = x & ~bits
                    for i in range(m):
                        edge = 1 << i
                        if edge & bits and (x & bits & ~edge).bit_count() >= j-1:
                            lifted |= edge
                    cut = r >= j or (r == j-1 and lifted in f)
                    assert cut == (r+a >= j)
                    height += cut
                    values += 1
                assert height == r+a
    print("prices", tested, "height cuts", values)


def mixtures():
    m = 3
    cube = range(1 << m)
    ops = list(tables(m))
    count = 0
    for u, v in product(combinations(cube, 2), repeat=2):
        def gap(f):
            return Fraction(sum(i in f for i in u)-sum(i in f for i in v), 2)
        t = max(map(gap, ops))
        for i, j in combinations(range(len(ops)), 2):
            a, b = ops[i], ops[j]
            if a and len(a) < len(cube):
                support = [i for i in range(m)
                           if any(x not in a and (x | (1 << i)) in a for x in cube)]
                assert t-gap(a) <= sum(t-gap({x for x in cube if x >> i & 1}) for i in support)
            assert gap(a)+gap(b) == gap(a & b)+gap(a | b)
            assert t >= gap(a & b)
            count += 1
    print("mixture conservation", count)


if __name__ == "__main__":
    checks()
    mixtures()
