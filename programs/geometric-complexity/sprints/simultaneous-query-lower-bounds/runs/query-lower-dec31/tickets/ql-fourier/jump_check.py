"""Exact unshifted scalar instance of the pencil (17) and a dense basis change."""
from fractions import Fraction
from checks import rank
from normal_check import coefficient, first, second


def char(word, mask):
    return (-1)**((word & mask).bit_count())


def inspect(cube, columns):
    # Representatives with first sign +1 suffice for the odd extensions.
    # Subtract just the singleton projection, using a common integer scaling.
    n = len(cube)
    coeff = [[sum(a*b for a, b in zip(col, x)) for x in zip(*cube)]
             for col in columns]
    residual = [[n*v-sum(a*b for a, b in zip(m, x)) for x, v in zip(cube, col)]
                for col, m in zip(columns, coeff)]
    a, p, r = rank(columns), rank(coeff), rank(residual)
    return coeff, (a, p, r, a-r)


def pencil():
    m, q, scale, denominator = 4, 4, 17, 10**40
    rows, words = 1 << (m-1), 1 << q
    points = [(s, y) for s in range(rows) for y in range(words)]
    cube = [[1]+[char(s, 1 << i) for i in range(m-1)]+[char(y, 1 << i) for i in range(q)]
            for s, y in points]
    masks = [i for i in range(words) if i.bit_count() >= 2]
    # Distinct characters give the required direct sum on the *whole* extra cube.
    # This small test does not check translated restrictions on subsets.
    assert len(masks) >= 2*(q+1)
    reference = {}
    for step in (0, -1, 1):
        columns = []
        for j in range(q+1):
            extra = (1 << j) >> 1
            difference = first if j else second
            for t in range(rows):
                col = []
                for s, y in points:
                    base = int(t == s)*char(y, extra)
                    b = coefficient(difference(s), t)*char(y, masks[j])
                    e = int(t == s)*char(y, masks[q+1+j])
                    col.append(denominator*(base+scale*b)+step*e)
                columns.append(col)
        totals = list(map(sum, zip(*columns)))
        dense = [[a+b for a, b in zip(col, totals)] for col in columns]
        for name, current in (("original", columns), ("I+J", dense)):
            coeff, ranks = inspect(cube, current)
            assert ranks == (40, 8, 40 if step else 32, 0 if step else 8)
            pattern = [[v != 0 for v in col] for col in current]
            if step == 0:
                reference[name] = coeff, pattern
            assert coeff == reference[name][0]
            if name == "original":
                assert pattern == reference[name][1]
            mean = Fraction(sum(map(sum, pattern)), len(points))
            print("step", step, name, "ranks A, P1 A, R, Delta", ranks, "mean", mean)


if __name__ == "__main__":
    pencil()
