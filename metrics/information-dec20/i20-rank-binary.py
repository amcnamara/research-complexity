"""Exact finite controls for the singular-letter binary reduction."""
from fractions import Fraction as F
from functools import cache
from itertools import product

# Joint letter matrices, in column convention.
A = ((1, 2, 3), (3, 1, 1), (1, 2, 2))
B = ((1, 4, 3), (4, 1, 1), (0, 0, 0))
starts = ((F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(1, 3),)*3)


def apply(letter, x):
    return tuple(sum(a*b for a, b in zip(row, x))/10 for row in letter)


def word(bits):
    x = starts[2]
    for bit in bits:
        x = apply((A, B)[bit], x)
    return sum(x)


@cache
def renewal(bits, i=2):
    x = starts[i]
    for m, bit in enumerate(bits):
        if bit:
            out = apply(B, x)
            assert out[2] == 0
            return sum(out[j]*renewal(bits[m+1:], j) for j in range(2))
        x = apply(A, x)
    return sum(x)


def check():
    for x in starts:
        assert sum(apply(A, x)) + sum(apply(B, x)) == 1
    count = 0
    for n in range(11):
        for bits in product((0, 1), repeat=n):
            assert word(bits) == renewal(bits)
            count += 1

    # E has both diagonal entries 1 and upper off-diagonal -1.
    # U = diag(1, w), w = (3+4i)/5. At step n, (s,t) gives w^n.
    # G has diagonal 2 and upper off-diagonal -1/(1-w/2).
    c, b = F(3, 5), F(4, 5)
    u, v = F(-14, 13), F(-8, 13)
    assert 4 > u*u + v*v
    assert u == -1 + (c*u-b*v)/2
    assert v == (b*u+c*v)/2
    s, t = F(1), F(0)
    total = F(0)
    for n in range(101):
        assert s*s+t*t == 1
        mass = (2+u*s-v*t)/2**n
        assert total+mass == 2+u
        p = (1-s)/2**n
        assert 0 <= p <= mass
        total += p
        s, t = c*s-b*t, b*s+c*t
    print(f"{count} binary words and 101 phase exits with residual mass verified")


if __name__ == "__main__":
    check()
