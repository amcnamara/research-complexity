"""Checks for the two marginal floors and for fixed-return decoding."""
from fractions import Fraction as R
from itertools import product

assert 5**550 > 2**1277
# ln(2) = 2 atanh(1/3). Bound terms starting at degree 7 geometrically.
upper = 2*sum(R(1, k*3**k) for k in (1, 3, 5)) + R(2, 7*3**7)*R(9, 8)
assert R(32, 7)*16*upper < 51 and R(18, 5)*16*upper < 40
count = 0
for t in range(1, 7):
    for dims in product(range(1, 5), repeat=t):
        columns = sum(2**d-1 for d in dims)
        if t == 1:
            cap = R(columns * 2**(4-dims[0]), 15)
            assert (cap == 1) if dims[0] == 4 else (cap <= R(14, 15))
        else:
            area = R(columns, 2**sum(dims))*R(5, 4)**t
            assert area*R(96, 75) <= 1
            assert area*R(128, 105) <= R(20, 21)
        count += 1
print('rectangle profiles:', count)

# Nontrivial cut in the full product: a complement test may depend only
# on a left guessed-one producer. Use two query modes, sampled at matches.
# In one mode the sender transmits a membership mask. In the other, a
# local test checks inclusion of the queried symbol using the supplied reply.
points = range(16)
planes = [sum(1 << x for x in points if (x & d).bit_count() % 2 == bit)
          for d in range(1, 16) for bit in range(2)]
tested = 0
for mode, p in product([0, 1], points):
    def send(row):
        return row if mode == 0 else 0

    def left(row):
        return mode == 0 or bool(row >> p & 1)

    def excluded(h):
        return not left(h) or bool(send(1 << p) & ~send(h))

    for h in planes:
        assert excluded(h) == (not h >> p & 1)
        tested += 1
    assert [x for x in points if all(excluded(h) for h in planes if not h >> x & 1)] == [p]
print('plane decisions:', tested)
