"""Nearest signed neighbors in Hamming distance, integer loss and mixture weight."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from controls import block_pairs, field_size


def cross(a, b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))


def boundary():
    width = field_size(5)
    cap = (1 << width)-1
    tie = (15, 18, 10)
    step = (-225, -54, 110)
    first = (7, 12, 9)
    target = block_pairs(Fraction(3, 2))
    assert block_pairs(2*Fraction(1)) == tuple(Fraction(x, 150) for x in tie)
    assert all(3600*v == 24*a+b for v, a, b in zip(target, tie, step))
    assert all(60*c == 43*a+b for c, a, b in zip(first, tie, step))
    assert gcd(*tie) == gcd(*cross(tie, first)) == 1
    n = (cap-12)//18
    x, y, z = values = tuple(a+n*b for a, b in zip(first, tie))
    assert max(values) == y and cap-y == 15
    assert all((v+15)-15 == v and (v+15).bit_length() <= width for v in values)
    # No larger quotient n/m fits if m >= 2.
    assert 12+18*(n+1) > cap and 36*n > cap
    assert 120*x-150*y+90*z == -150
    assert 2*(10*x+50*y+45*z) == 50*(43+60*n)
    assert (43+60*n).bit_length() > width
    return width, cap-y


def units():
    fields = {e: (2+(15, 18, 10)[sum(i >= 5 for i in e)], 2)
              for e in combinations(range(15), 2)}
    def reading(name):
        return sum((a-b)*(12, -3, 2)[sum(i >= 5 for i in e)]
                   for e, (a, b) in name.items())
    assert reading(fields) == 0
    for i, j in product((-1, 0, 1), repeat=2):
        name = fields.copy()
        for e, sign in (((0, 5), i), ((5, 6), j)):
            a, b = name[e]
            name[e] = (a+int(sign > 0), b+int(sign < 0))
        assert reading(name) == -3*i+2*j
        assert sum((a ^ b).bit_count() for e in fields
                   for a, b in zip(fields[e], name[e])) == abs(i)+abs(j)
    assert reading({e: (x, x) for e, (x, _) in fields.items()}) == 0
    return 9


if __name__ == "__main__":
    print("width, cancellation room, signed unit trials", *boundary(), units())
