"""Frame widths, prefix arithmetic and locations only. No acceptance search."""
from fractions import Fraction as F

from payload import digits, table
from records import pack, unpack


def framed(n):
    z = format(n, 'b')
    return '1'*len(z)+'0'+z


def split(bits, count):
    fields = []
    for _ in range(count):
        w = bits.index('0')
        fields.append(int(bits[w+1:2*w+1], 2))
        bits = bits[2*w+1:]
    return fields, bits


def address(k, a, s, h, meta, code, u, i):
    return ("".join(map(framed, (k, a, s, h, *meta, len(code))))+
            code+digits(u, s)+digits(i, h))


def recover(data, length):
    fields, tail = split(data, 10)
    k, a, s, h, *others = fields
    *meta, width = others
    assert len(tail) == width+s+h
    source = unpack(meta, tail[:width])
    u = int(tail[width:width+s] or '0', 2)
    i = int(tail[width+s:], 2)
    Q = 1 << s
    return k, a, Q*(length//(4*Q))+u, 1 << h, i, source


def checks():
    # Rational exponent choices. Bracket lambda by integer comparisons.
    assert 2**923*52709829**1000 < 10**8000 < 2**924*52709828**1000
    lo, hi = F(923, 1000), F(924, 1000)
    eta, gamma = F(1, 2), F(3, 5)
    beta, eps = F(401, 1000), F(1, 32)
    assert 1-gamma < beta < 1 and 2*eps < 1 and 3*eps < eta
    assert beta+(1+hi)*eps < eta*lo
    assert 1-gamma+2*eps > eta*hi
    print("exponent test", eta, gamma, beta, eps)

    tested = 0
    for Z in range(1, 257):
        for a in range(Z+1):
            if 8*a <= Z:
                assert 3*(Z+2*a) <= 4*Z
            if 8*a >= 7*Z:
                assert 3*(Z+2*a) >= 8*Z
            tested += 1
    print("prefix sizes and active counts", tested)
    # No claim of asymptotic table fit at these test sizes.
    rows = [(0, 1, ((0, 2, 1),)), (1, 2, ((2, 1, 0),))]
    k = len(table(3, 1, 3, rows))
    meta, body = pack(3, 1, 3, rows)
    reduced = unpack(meta, body)
    tests = 0
    for n in (22, 31, 32, 33, 55, 99, 100, 101, 8192):
        N = 1 << n
        s = (401*n)//1000
        Q = 1 << s
        assert 2*Q <= N
        if n == 8192:
            # Three times the shell error scale, rounded upward.
            assert 6*2**((2*(n+2)+4)//5) < Q
        for r in (N, N+1, N+Q-1, N+Q, 2*N-Q, 2*N-1):
            R = r+1
            h = ((R-1).bit_length()+31)//32+2
            q, M = 2**h, 2*2**(2*h)
            assert (q//8)**32 < R <= (q//4)**32 and M <= N
            u = r % Q
            for i in (1, q//2, q-1):
                for a in (0, (pow(R, 33).bit_length()-1)//32):
                    packed = address(k, a, s, h, meta, body, u, i)
                    for t in (0, 1, Q-1):
                        L = 4*(r-u)+t
                        assert 4*N <= L < 8*N and 2*r+M+1 <= L
                        assert recover(packed, L) == (k, a, r, q, i, reduced)
                        tests += 1
    print("framed copies and recovered fields", tests)


if __name__ == "__main__":
    checks()
