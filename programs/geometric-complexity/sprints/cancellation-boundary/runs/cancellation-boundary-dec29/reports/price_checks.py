"""Small exact checks of the exposed ties and counting estimate. No optimizer."""
from fractions import Fraction
from itertools import combinations, product
from math import comb


def exposed_masks():
    count = 0
    for k in range(2, 8):
        for tail in product((0, 1), repeat=k-1):
            v = (1, *tail)
            p = [Fraction(1, sum(v))-2 if b else Fraction(-5, 2) for b in v]
            assert all(-3 < w < 0 for w in p)
            for x in (0, 1):
                flags = tuple(int(2*x+w > 0) for w in p)
                assert all(2*x+w != 0 for w in p)
                assert flags == tuple(x*b for b in v)
                assert sum((2*x+w)*b for w, b in zip(p, flags)) == x
            count += 1
    print("Block masks checked", count)


def zero_sets():
    # Check the zero-pattern bound directly on small arrangements.
    # Each row of a matrix multiplies the vector of block scales.
    rows = tuple(product((-1, 0, 1), repeat=2))
    grids = tuple(product((-3, -2, -1, 1, 2, 3), repeat=2))
    cases = 0
    for forms in combinations(rows, 6):
        patterns = {tuple(a*x+b*y == 0 for a, b in forms) for x, y in grids}
        assert len(patterns) <= sum(comb(6, j) for j in range(3))
        cases += 1
    print("Small arrangements checked", cases)


def midpoint():
    for g in range(1, 6):
        for x, y in combinations(product((-1, 1), repeat=g), 2):
            gap2 = sum(max(0, a)+max(0, b)-max(0, a+b) for a, b in zip(x, y))
            assert gap2 == sum(a != b for a, b in zip(x, y)) > 0
    print("Strict midpoint gaps checked through five blocks")


if __name__ == "__main__":
    exposed_masks()
    zero_sets()
    midpoint()
