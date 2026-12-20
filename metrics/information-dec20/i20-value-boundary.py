"""Exact mask comparisons for one encoder versus a one-bit trigger."""
from fractions import Fraction as F
from itertools import product
from math import comb, ceil


def local(a, b, exclusion):
    # Two sites. G blanks both, E only the first. Fix one message.
    # Coarse report 1 is arbitrary. Fine report 2 is any function of
    # the revealed pair. Its second letter can always be valid.
    ok = lambda x, z: x != z if exclusion else x == z
    count = 0
    for coarse in product(range(a), repeat=2):
        for revealed_pair in product(range(a), range(b)):
            i2, j2 = revealed_pair
            for fine in range(b):
                hit = sum(ok(i1, coarse[0]) and ok(i2, coarse[1])
                          and ok(j1, fine)
                          for i1, j1 in product(range(a), range(b)))
                # Holding i2 fixed can bias coarse validity. Check only
                # the product numerator on the still hidden symbols.
                left = sum(ok(i1, coarse[0]) for i1 in range(a))
                right = sum(ok(j1, fine) for j1 in range(b))
                assert hit == left * right * ok(i2, coarse[1])
                count += 1
    return count


def reflection():
    checks = 0
    for n in range(1, 150):
        for e in range(n//2):
            g = n-e-1
            assert g > e
            assert n*comb(n, e) <= (n-1)*comb(n, g)
            checks += 1
    return checks


def boundary(n, a, b, nominal, gate, tail, failure):
    # M includes the same polynomial overhead on both sides of the comparison.
    M = 1 << (ceil(n*n*nominal)-1).bit_length()
    # The hidden encoder would have to satisfy (3a), whereas the
    # one-size contribution to failure from (1) already exceeds it.
    upper = 2*n*M/a * ((a+b)/2)**n
    lower = F(comb(n, tail), 2**n) * (1-M*(a**tail+b**tail))
    assert lower > upper > 0
    # On masks up to the gate both decoders agree with the ideal pair
    # with probability at least 1-1/n². Use just the outermost atom.
    assert M*(a*b)**gate >= n*n
    assert M*(a*b)**(gate+1) < n*n
    rare = F(comb(n, gate), 2**n)
    # Mixed orientations with weights 1/2 each give both literal floors.
    assert rare*(1-F(2, n*n)) > failure
    # The best separately designed pair service easily beats both
    # individual failure upper bounds even with a hidden mask.
    assert rare*(1-F(1, n*n)) > failure
    return M.bit_length()-1


if __name__ == "__main__":
    cells = local(2, 2, False)+local(2, 3, False)+local(3, 2, False)+local(3, 3, True)
    print("crossed local counts", cells)
    print("reflections", reflection())
    n = 6600
    for a in (F(1, 2), F(2, 3)):
        nominal = (1/a)**(7*n//10)
        failure = ((1+1/a)/2)**n / nominal
        bits = boundary(n, a, a, nominal, 7*n//20, 18*n//25, failure)
        print("equal", a, "forward bits", bits)
    # For a_i >= 1/64 use min(1,t) <= t^(1/6) on the race failure.
    failure = F(3, 2)**n / 2**(2*n//3)
    bits = boundary(n, F(1, 32), F(1, 64), 2**(4*n), 4*n//11, 5*n//6, failure)
    print("unequal 5,6 forward bits", bits)
