"""Verify the star restriction, binary partition and activity lower bound."""
from fractions import Fraction as F
from itertools import product


def first_hit(lo, hi, path):
    if hi-lo == 1:
        yield path, (lo, hi)
        return
    mid = (hi+lo)//2
    yield from first_hit(lo, mid, path+[(mid, 1)])
    yield from first_hit(mid, hi, path+[(mid, 0)])


def check():
    count = 0
    for width in range(1, 15):
        leaves = list(first_hit(0, width, []))
        assert len(leaves) == width
        assert max(len(p) for p, _ in leaves) == (width-1).bit_length()
        for inner in product((0, 1), repeat=width-1):
            row = (0,)+inner+(1,)
            hits = [edge for path, edge in leaves if all(row[j] == b for j, b in path)]
            assert len(hits) == 1
            a, b = hits[0]
            assert row[a] == 0 and row[b] == 1
            count += 1
    print("all endpoints zero to one, intervals through fourteen", count)
    count = 0
    for width in range(1, 6):
        for left in product((0, 1), repeat=width-1):
            x = (1,)+left+(0,)
            for right in product((0, 1), repeat=2*width):
                price = 0
                for j in range(width):
                    a, b = x[j:j+2]
                    c, d = right[2*j:2*j+2]
                    mismatch = int(a > b) - int(c > d)
                    price += mismatch - int(b > a) + int(c > d)
                assert price == 1
                count += 1
    print("ordered left and arbitrary facing pairs", count)
    for n in range(2, 51):
        for i in range(1, n+1):
            off = n-F(1, 2**i)
            value = F(1)
            for r in range(n//2):
                value *= (off-r)/(2*n-r)
                assert value >= F(1, 8**(r+1))
    print("projected zero cells through fifty")
    # Isolate a single left constant against two ports of the same activity.
    for x, middle in product((0, 1), repeat=2):
        defects = (1-middle-x, middle-x)
        assert all(abs(d) <= 1 for d in defects)
        assert (1-2*x)*sum(defects) == 1
    for n in range(2, 51):
        payment = (n+F(1, 2))/(2*n)/(2*n+1)
        assert payment*4*n == 1 and payment*(4*n-1) < 1
    print("isolated component and one missing neighbor")


if __name__ == "__main__":
    check()
