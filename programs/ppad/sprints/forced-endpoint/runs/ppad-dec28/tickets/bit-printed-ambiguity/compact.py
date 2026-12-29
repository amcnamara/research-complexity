"""Check complete small binary prints by enumerating every possible tail."""
from itertools import product
from random import Random


def parity(v):
    return v.bit_count() % 2


def record(width, a, b, table):
    assert a != b and 0 <= a < 2**width and 0 <= b < 2**width
    assert len(table) == 4 and set(table) <= {"0", "1"}
    return f"{a:0{width}b}{b:0{width}b}{table}"


def decode(text, m):
    w = (m-1).bit_length()
    stride = 2*w + 4
    assert len(text) == 2*m*stride
    rows = []
    for i in range(0, len(text), stride):
        a, b = int(text[i:i+w], 2), int(text[i+w:i+2*w], 2)
        assert 0 <= a < m and 0 <= b < m and a != b
        table = tuple(map(int, text[i+2*w:i+stride]))
        rows.append((a, b, table))

    def make(part):
        def apply(x):
            return tuple(t[2*x[a]+x[b]] for a, b, t in part)
        return apply

    return make(rows[:m]), make(rows[m:])


def compact(bits, words):
    # Use small widths as well, whenever all addresses fit.
    B = 1 << bits
    n = len(words[0])-1
    m = n + 4 + 2*B
    assert B <= n + 4 and all(len(s) == n+1 for s in words)
    w = (m-1).bit_length()
    coords = [i for i in range(m) if i < B or i >= 3*B]
    *digits, a, b, c = coords
    assert digits[0] == 0
    S, P = [None]*m, [None]*m

    def row(i, j, t):
        return record(w, i, j, t)

    S[a], S[b], S[c] = row(a, b, "1100"), row(a, b, "0011"), row(c, a, "0011")
    P[a], P[b], P[c] = row(b, a, "0011"), row(a, b, "0000"), row(c, a, "0011")
    for j in range(B):
        S[B+j] = row(a, c, "1000" if parity(j) else "0000")
        P[B+j] = row(b, c, "0010" if parity(j) else "0000")
        S[2*B+j] = row(a, c, "0100" if parity(j) else "0000")
        P[2*B+j] = row(b, c, "0001" if parity(j) else "0000")
    offsets = {}
    stride = 2*w+4
    for i, (k, (x, y, z)) in enumerate(zip(digits, zip(*words))):
        S[k] = row(B+x, 2*B+z, "0111")
        P[k] = row(2*B+y, 0, "0011")
        for role, end in enumerate((k*stride+w, (m+k)*stride+w, k*stride+2*w)):
            for index in range(bits):
                pos = end-1-index
                assert pos not in offsets
                offsets[pos] = role, i, index
    assert len(offsets) == 3*(n+1)*bits

    def vertex(tags, values=(), lookup=None):
        v = [0]*m
        v[a], v[b], v[c] = tags
        for k, word in zip(digits, values):
            v[k] = parity(word)
        if lookup is not None:
            for j in range(B):
                v[(lookup+1)*B+j] = parity(j)
        return tuple(v)

    s = (0,)*m
    h0 = vertex((1, 0, 0), lookup=0)
    h1 = vertex((1, 0, 1), lookup=1)
    A = vertex((0, 1, 0), words[0])
    B1 = vertex((0, 0, 1), words[1])
    C = vertex((0, 1, 1), words[2])
    assert len({s, A, B1, C, h0, h1}) == 6
    return "".join(S+P), offsets, ((s, h0, A), (B1, h1, C))


def check_edges(n):
    bits = 1
    total = 0
    colours = set()
    for flat in product(range(2), repeat=3*(n+1)):
        words = [flat[i:i+n+1] for i in range(0, len(flat), n+1)]
        text, _, ((s, h0, A), (B1, h1, C)) = compact(bits, words)
        S, P = decode(text, len(s))
        assert P(s) == s and S(s) == h0 and P(h0) == s
        edges = set()
        for v in product(range(2), repeat=len(s)):
            t = S(v)
            if P(t) == v:
                edges.add((v, t))
            total += 1
        assert edges == {(s, h0), (h0, A), (B1, h1), (h1, C)}
        colours.add((A[0], B1[0], C[0]))
    assert len(colours) == 8
    return total


def check_wiring(n, bits):
    rng = Random(10*n + bits)
    words = [[rng.randrange(2**bits) for _ in range(n+1)] for _ in range(3)]
    text, offsets, paths = compact(bits, words)
    s, h0, A = paths[0]
    B1, h1, C = paths[1]
    for pos, (role, digit, index) in offsets.items():
        words[role][digit] ^= 1 << index
        alt, layout, ((ss, hh, a), (b, kk, c)) = compact(bits, words)
        words[role][digit] ^= 1 << index
        assert (ss, hh, kk) == (s, h0, h1) and layout == offsets
        assert alt[:pos] == text[:pos] and alt[pos] != text[pos] and alt[pos+1:] == text[pos+1:]
        S, P = decode(alt, len(s))
        assert P(s) == s and S(s) == h0 and S(h0) == a and P(a) == h0
        assert P(h1) == b and S(b) == h1 and S(h1) == c and P(c) == h1
        assert [sum(x != y for x, y in zip(u, v))
                for u, v in ((A, a), (B1, b), (C, c))] == [int(i == role) for i in range(3)]
    return len(offsets)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Exhaustive small print and tail pairs", sum(check_edges(n) for n in range(3)))
    print("Address flips", sum(check_wiring(n, ell) for n, ell in ((5, 2), (16, 3), (64, 5))))
