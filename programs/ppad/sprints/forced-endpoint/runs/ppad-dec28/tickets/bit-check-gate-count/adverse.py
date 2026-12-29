"""Independent finite adverse controls for the unrestricted gate count.

Only test fixed local truth tables, signed parity chains and integer layouts.
The circuit and all-width arguments are in review.md.
"""

from itertools import product


def unary(f, x):
    return (f >> x) & 1


def table(c, x, y):
    return (c >> (2*x+y)) & 1


def meetings():
    # Fixed meeting table c. For each control setting the paths before
    # and after the meeting can be arbitrary unary functions a, b and d.
    # The first gate of y transmits a signed y only when h(x) permits it.
    pairs = tuple(product(range(2), repeat=2))
    parity = tuple(x ^ y for x, y in pairs)
    products = {tuple(y & (x ^ e) for x, y in pairs) for e in (0, 1)}
    xor, easy, hard = set(), set(), set()
    trials = 0
    for c, a, b, d, h, sign in product(range(16), *(range(4),)*4, range(2)):
        out = tuple(unary(d, table(c, unary(a, x),
                                   unary(b, (y ^ sign) & unary(h, x))))
                    for x, y in pairs)
        if out == parity:
            assert h == 3
            xor.add(c)
        if out in products:
            easy.add(c)
            # The third test requires dependence on y for some third-bit
            # choice at each x. A later first gate cannot affect h.
            if all(any((x ^ z) and unary(h, x) for z in (0, 1))
                   for x in (0, 1)):
                hard.add(c)
        trials += 1
    assert xor == {6, 9}
    # Absent the third test, even the second-port projections (10 and 5)
    # can pass a product already formed in the later first gate.
    assert easy == {1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14}
    assert hard == {1, 2, 4, 7, 8, 11, 13, 14}
    assert not (hard & xor)
    # Negative control: if h can read z, parity at the meeting is compatible
    # with the triple. A constant on the first port suffices for that test.
    for x, y, z in product(range(2), repeat=3):
        assert table(6, 0, y & (x ^ z)) == (y & (x ^ z))
    print("Unary path settings", trials, "parity", sorted(xor),
          "product without blocking", sorted(hard))


def parity_chains():
    # Encode a signal by its four truth bits on u,v. Include reconvergence,
    # signed or repeated wires, and constants. A second use of x is retained.
    signals = (0, 15, 12, 3, 10, 5, 6, 9)
    trials = 0
    for q in range(1, 5):
        for sides in product(signals, repeat=q):
            h = sides[0]
            for wire in sides[1:]:
                h ^= wire
            for target in (0, 15):
                x = h ^ target
                value = x
                for wire in sides:
                    value ^= wire
                assert value == target
                # The first branching XOR feeds a second direct use of x
                # and another consumer, with reconvergence at a later AND.
                old = (x ^ value) & (value ^ sides[-1])
                new = (x ^ target) & (target ^ sides[-1])
                assert old == new
                # A second path may also join at an AND-type gate.
                assert ((value ^ target) & (x ^ sides[0])) == 0
                trials += 1
    print("Signed chain substitutions", trials)


def widths():
    tested = 0
    for k in range(16, 1025):
        for m in (2**k-1, 2**k, 2**k+1):
            ell = m.bit_length()
            penalty = 2*(ell-1).bit_length()
            r = ell - penalty
            D = 1 << r
            assert D >= 31 and 12*D-1 <= m
            assert D*ell**2 <= 2*m
            blocks = range(1, 12)
            for j in blocks:
                assert j*D >> r == ((j+1)*D-1) >> r == j
                assert (j+1)*D-1 <= m
            n = 2*r*(m-30-11*D)
            N = 2*m*(6+2*ell)
            assert N-2*n == 4*m*(3+penalty)+4*r*(30+11*D)
            assert 0 < 5*n-4*r-2 < 5*N//2
            tested += 1
    print("One-based widths near powers of two", tested)


if __name__ == "__main__":
    meetings()
    parity_chains()
    widths()
