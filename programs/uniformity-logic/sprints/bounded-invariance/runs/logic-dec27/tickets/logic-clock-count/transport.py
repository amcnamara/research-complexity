"""Controls for the path factors, exact slice packing and inclusive counts from other codes."""
from collections import Counter
from itertools import permutations
from math import factorial, isqrt

from returns import families, heads, strings, transcripts


def paths():
    totals = []
    for m in range(4):
        V = 2*(1+m)
        factor = factorial(V)//2**(m+1)
        patterns = Counter()
        outcomes = Counter()
        for order in permutations(range(V)):
            flags = "".join(str(int(x < y)) for x, y in zip(order[::2], order[1::2]))
            patterns[flags] += 1
            # Immediate acceptance of the empty word. Otherwise require a leading one.
            outcomes[flags[0] == "1" and not flags[1:].startswith("0")] += 1
        assert patterns == Counter({bits: factor for bits in strings(m+1)})
        raw = 2**(m-1) if m else 1
        assert outcomes[True] == factor*raw and sum(outcomes.values()) == factorial(V)
        if m <= 1:
            bits = list(outcomes.elements())
            assert sum(a != b for a in bits for b in bits) == 2*outcomes[True]*outcomes[False]
        totals.append((m, raw, factor, outcomes[True]))
    assert sum(x[1] for x in totals)*totals[-1][2] != sum(x[3] for x in totals)
    print("m, words, labellings per pattern, positives", totals)


def framed(s):
    return "1"*len(s)+"0"+s


def integer(n):
    return "1"*n+"0"


def describe(A, c):
    # Always six states here. Flags 00, 01, 10 mean live, accepting, rejecting.
    pieces = [framed(bin(c)[2:]), integer(6), integer(0)]
    for q in range(4):
        pieces.append("00")
        for a in "<01>":
            for b in "<01>":
                dest, i, j = A[q, a, b]
                pieces.append(integer(dest)+str(i)+str(j))
    return "".join(pieces)+"0110"


def encode(A, c, m):
    N = bin(m+1)[2:]
    bits = "1"+framed(describe(A, c))+framed(N)+"0"*(c*len(N))
    return int(bits, 2)-1


class Cursor:
    def __init__(self, s):
        self.s = s

    def take(self, n):
        if len(self.s) < n:
            raise ValueError
        ans, self.s = self.s[:n], self.s[n:]
        return ans

    def natural(self):
        n = self.s.index("0")
        self.take(n+1)
        return n

    def field(self):
        return self.take(self.natural())

    def number(self):
        bits = self.field()
        if not bits.startswith("1"):
            raise ValueError
        return int(bits, 2), len(bits)


def parse(n):
    # Exercise the grammar for the table convention used by the direct tests.
    inp = Cursor(bin(n+1)[3:])
    try:
        code = Cursor(inp.field())
        m1, v = inp.number()
        c, _ = code.number()
        if len(inp.s) != c*v or "1" in inp.s:
            return None
        if (code.natural(), code.natural()) != (6, 0):
            return None
        A = {}
        for q in range(4):
            if code.take(2) != "00":
                return None
            for x in "<01>":
                for y in "<01>":
                    dest = code.natural()
                    if dest >= 6:
                        return None
                    A[q, x, y] = (dest, int(code.take(1)), int(code.take(1)))
        if code.s != "0110":
            return None
        return A, c, m1-1
    except ValueError:
        return None


def sizes():
    samples = 0
    seen = {}
    for _, A in families():
        for c in (1, 2, 5):
            last = -1
            for m in range(8):
                n = encode(A, c, m)
                assert last < n and m <= n and parse(n) == (A, c, m)
                assert parse(2*(n+1)-1) is None and parse((n+1)//2-1) is None
                assert parse(n+1) is None
                j, v = (n+1).bit_length(), (m+1).bit_length()
                assert j == 3 + 2*len(describe(A, c)) + (2+c)*v
                assert c*v*v <= j*j
                seen.setdefault(n, (A, c, m))
                assert seen[n] == (A, c, m)
                table, scale, u = parse(n)
                for gap in (scale*isqrt(u), scale*(u+1).bit_length()**2):
                    w = [s for s in strings(m) if heads.direct(s, A, gap)]
                    count = sum(2**(u-len(p)) for p, _ in transcripts(table, u, gap))
                    assert count == len(w)
                    samples += 1
                last = n
    assert all(parse(n) is None for n in range(64))
    print("encoded size checks", samples//2, "word counts", samples)
    # One row of the universal count at another code can predate the intended slice.
    accepts_all = dict(families())["first halt"]
    loops = dict(families())["stall forever"]
    a = encode(accepts_all, 1, 0)
    m = 0
    while encode(loops, 1, m) <= a:
        m = 2*m+1
    assert heads.direct("", accepts_all, 0)
    assert [loops[q, "<", "<"] for q in (0, 1)] == [(1, 0, 0), (0, 0, 0)]
    print("earlier positive foreign code below a zero slice at m", m)


if __name__ == "__main__":
    assert __debug__
    paths()
    sizes()
