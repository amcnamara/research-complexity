"""Small arithmetic checks of the variable truth-table entries in print.md."""

from itertools import combinations, product
from math import comb


def field(size):
    # Polynomial basis with X^2+X+1 or X^3+X+1.
    assert size in (4, 8)
    table = {}
    for x, y in product(range(size), repeat=2):
        a, b, z = x, y, 0
        while b:
            if b & 1:
                z ^= a
            b >>= 1
            a *= 2
            if a >= size:
                a ^= size+3
        table[x, y] = z
    assert all(len({table[x, y] for x in range(size)}) == size for y in range(1, size))
    return table


def evaluate(mul, coeff, x):
    y = 0
    for c in reversed(coeff):
        y = mul[x, y] ^ c
    return y


def conv(mul, l, r):
    values = [0]*(len(l)+len(r)-1)
    for i, a in enumerate(l):
        for j, b in enumerate(r):
            if b:
                values[i+j] ^= mul[a, b]
    return tuple(values)


def interpolate(mul, table, start=0):
    size = len(table)
    if size == 1:
        return (start, 1), table
    n = size//2
    f, a = interpolate(mul, table[:n], start)
    g, b = interpolate(mul, table[n:], start+n)
    block = conv(mul, f, g)
    assert all(not c or not j & (j-1) for j, c in enumerate(block))
    merged = tuple(x ^ y for x, y in zip(conv(mul, a, g), conv(mul, b, f)))
    return block, merged


def verify(v):
    mul = field(v)
    half = v//2
    tested = 0
    upper = list(product(range(v), repeat=half))
    if v == 8:
        upper = upper[::997]
    for high in upper:
        responses = []
        for low in product(range(v), repeat=half):
            words = tuple(evaluate(mul, low+high, x) for x in range(v))
            if v == 4 or len(responses) < 50:
                whole, coeff = interpolate(mul, words)
                assert whole == (0, 1)+(0,)*(v-2)+(1,) and coeff == low+high
                tested += 1
            responses.append(words)
        for positions in combinations(range(v), half):
            assert len({tuple(w[i] for i in positions) for w in responses}) == v**half
    return tested, len(upper)*comb(v, half)


def widths():
    for j in range(10, 81):
        n = 1 << j
        R, Q = 1 << (j*j), 4*n
        K = 32*Q**2
        D = 64*K
        r = R//(2*D)
        assert R == 2*D*r and r**2 >= 8*Q*(2*Q+1)**2
        assert (2*D)**2*16*Q*(2*Q+1)**2 <= (1 << 45)*n**7
        s = 2*j*j+5
        d = (256*n*(j+1)-1).bit_length()
        assert d*(1 << (d-1)) >= 2*Q*s+2*j*j+2
        assert (1 << s) >= max(4*K, 4*r**2, 2*Q)
        assert n-1-j*j > 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    widths()
    a, b = verify(4)
    c, d = verify(8)
    print(a+c, "interpolations,", b+d, "uniform projections, 71 width checks")
