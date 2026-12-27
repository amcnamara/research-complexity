"""Small exact checks of the structural counting identities, outside the window."""
from collections import Counter
from functools import reduce
from itertools import product
from operator import xor


def raw(x, y):
    return reduce(xor, (x << j for j in range(y.bit_length()) if y >> j & 1), 0)


def divide(p, f):
    q = 0
    while p.bit_length() >= f.bit_length():
        j = p.bit_length() - f.bit_length()
        q ^= 1 << j
        p ^= f << j
    return q, p


def reverse(x, width):
    return int(f"{x:0{width}b}"[::-1], 2)


def reversal():
    # Compare both parts of the identity, including non-normalized dividends.
    for f in range(16, 32):
        inv, = (v for v in F if raw(reverse(f, 5), v) & 15 == 1)
        for w in E:
            q = reverse(raw(reverse(w, 8) & 15, inv) & 15, 4)
            u = (w ^ raw(q, f & 15)) & 15
            assert (q, u) == divide(w, f)
    print("reversed quotient and remainder, 4096 checks")


F, E = range(16), range(256)
# F has modulus T^4 + T + 1, E = F[z]/(z^2 + z + t), z coded by 16.
B = [[divide(raw(i, j), 0x13)[1] for j in F] for i in F]
assert all(set(B[x]) == set(F) for x in F if x)
t = min(set(F) - {B[x][x] ^ x for x in F})


def ext(x, y):
    a, b, c, d = x & 15, x >> 4, y & 15, y >> 4
    return (B[a][c] ^ B[t][B[b][d]]) | ((B[a][d] ^ B[b][c] ^ B[b][d]) << 4)


mul = [[ext(x, y) for y in E] for x in E]
assert all(set(mul[x]) == set(E) for x in E if x)


def value(coeff, z):
    y = 0
    for v in reversed(coeff):
        y = mul[z][y] ^ v
    return y


def poly_mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] ^= mul[x][y]
    return tuple(c)


def factors(points):
    return reduce(poly_mul, ((x, 1) for x in points), (1,))


def register(nodes, coeff, z):
    d, tval = 1, 0
    for a in nodes:
        d, tval = mul[z ^ a][d], mul[z ^ a][tval] ^ mul[value(coeff, a)][d]
    return tval


def edges():
    # Linearity in the coefficients extends the monomial checks to all blocks.
    scale = reduce(lambda x, y: mul[x][y], (1, 2, 3))
    for start, j, z in product(range(0, 16, 4), range(4), E):
        monomial = (0,) * j + (1,)
        left = register(range(start, start+4), monomial, z)
        assert left == mul[scale][value(monomial, z)]
    diff = factors((16, 17)), factors((0, 1, 2))
    assert all(x in F for p in diff for x in p)
    a, b = ({z for z in E if value(p, z) == 0} for p in diff)
    assert a == {16, 17} and b == {0, 1, 2}
    both = sum(z in a and w in b for z, w in product(E, repeat=2))
    switched = sum((z in a or w in a) and (z in b or w in b)
                   for z, w in product(E, repeat=2))
    assert both == 6 and not a & b and switched == 12
    print("4096 register checks, 6 independent hits, 0 shared-point hits, 12 with edge choices")


def redraw():
    # All 16^4 coefficient vectors. Sample points include a conjugate pair.
    points = 0, 16, 17, 18
    patterns = {(0,): 1, (1,): 2, (1, 1): 2, (1, 2): 2, (0, 1): 3, (1, 3): 4}
    counts = {idx: Counter() for idx in patterns}
    for p in product(F, repeat=4):
        vals = [value(p, x) for x in points]
        for idx in counts:
            counts[idx][tuple(vals[i] for i in idx)] += 1
    for idx, rank in patterns.items():
        assert len(counts[idx]) == 16**rank
        assert set(counts[idx].values()) == {16**(4-rank)}
    print("65536 polynomials, all fibers checked for ranks 1 through 4")


def common():
    # Two eight-row blocks, two schedules, first rows pinned, zero reference.
    zeros = {0, 8, 16, 17, 18, 19}
    p = factors(zeros)
    assert len(p) == 7 and all(c in F for c in p)
    choices = [tuple(mul[c][a] for c in p) for a in F]
    words = set()
    for left, right in product(choices, repeat=2):
        bits = tuple(value(left if i < 8 else right, i) for i in F)
        assert bits[0] == bits[8] == 0
        words.add(bits)
        for point in (16, 18):
            assert register(range(8), left, point) == register(range(8, 16), right, point) == 0
        fresh = {z for z in E if value(left, z) == value(right, z)}
        assert fresh == (set(E) if left == right else zeros)
    assert len(words) == 256
    print("256 common splices, each of 240 unequal pairs passes exactly 6 of 256 fresh points")


if __name__ == "__main__":
    reversal()
    edges()
    redraw()
    common()
