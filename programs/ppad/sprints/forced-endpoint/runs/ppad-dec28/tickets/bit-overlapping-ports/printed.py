"""Build and decode an actual gate list for the small geometry control.

Only the synthetic labeller is implemented here. Compare it against paths
drawn one box at a time in geometry.py. Lists of bit wires are low first.
"""

from collections import defaultdict
from itertools import product
from random import Random

from geometry import (S, R, t, W, L, m, a, k, P, blocks, words, board, label,
                      image, tile, south, east, north, west)


def width(n):
    assert n > 0 and n & (n-1) == 0
    return n.bit_length()-1


X, Y = (2*W).bit_length(), W.bit_length()
I = X+Y
face = W+2*S+16, 16, 0


def bits(n, size):
    assert 0 <= n < (1 << size)
    return [(n >> j) & 1 for j in range(size)]


def field(n):
    return "1"*n.bit_length()+"0"+format(n, "b")


class Circuit:
    def __init__(self):
        self.gates = []
        self.positions = []

    def gate(self, table, x=0, y=0):
        out = I+2+len(self.gates)
        assert 0 <= x < out and 0 <= y < out
        self.gates.append((table, x, y))
        return out

    def const(self, z):
        return self.gate("1111" if z else "0000")

    def inv(self, x):
        return self.gate("1100", x)

    def xor(self, x, y):
        return self.gate("0110", x, y)

    def AND(self, *terms):
        if not terms:
            return 1
        z = terms[0]
        for y in terms[1:]:
            z = self.gate("0001", z, y)
        return z

    def OR(self, terms):
        z = 0
        for y in terms:
            z = self.gate("0111", z, y)
        return z

    def eq(self, xs, ys):
        assert len(xs) == len(ys)
        return self.AND(*(self.gate("1001", x, y) for x, y in zip(xs, ys)))

    def value(self, xs, n):
        return self.eq(xs, bits(n, len(xs)))

    def sub(self, xs, ys):
        assert len(xs) == len(ys)
        borrow, out = 0, []
        for x, y in zip(xs, ys):
            xy = self.xor(x, y)
            out.append(self.xor(xy, borrow))
            borrow = self.OR((self.gate("0100", x, y), self.gate("0100", xy, borrow)))
        return out, borrow

    def lt(self, xs, ys):
        return self.sub(xs, ys)[1]

    def divide(self, xs):
        rem, result = [0]*6, []
        for w in reversed(xs):
            tmp = [w]+rem
            diff, small = self.sub(tmp, bits(S, 7))
            result.append(self.inv(small))
            rem = [self.OR((self.AND(small, x), self.AND(result[-1], y)))
                   for x, y in zip(tmp[:6], diff[:6])]
        return result[::-1], rem

    def align(self):
        while (len(self.gates)+I+2) % m:
            self.const(0)

    def bank(self, addr):
        # Build all equality indicators with a binary prefix tree.
        prev = [1]
        for bit in addr:
            zero = self.inv(bit)
            prev = [self.AND(x, y) for y in (zero, bit) for x in prev]
        self.align()
        return [self.gate("0011", x) for x in prev]

    def membership(self, row, word, left, right):
        old = self.bank(row)
        for d in range(k):
            e = width(m)
            bank = self.bank(word[(k-d-1)*e:(k-d)*e])
            self.align()
            layer = []
            for band, z in product(range(a), range(m)):
                j = d*a+band
                x = old[band*m+left[j][z]]
                y = bank[right[j][z]]
                assert x % m == left[j][z] and y % m == right[j][z]
                self.positions.append(len(self.gates))
                layer.append(self.AND(x, y))
            old = layer
        return self.OR(old)

    def encode(self, hi, lo):
        g = len(self.gates)
        w = (I+g+1).bit_length()

        def token(r):
            return format(r, f"0{w}b")

        prefix = field(S)+field(t)+field(R)+"1"*I+"0"+"1"*g+"0"
        raw = prefix+"".join(tb+token(l)+token(r) for tb, l, r in self.gates)
        raw += token(hi)+token(lo)
        raw += format(face[0], f"0{X}b")+format(face[1], f"0{Y}b")+str(face[2])
        assert len(raw) == (2*sum(x.bit_length() for x in (S, t, R))+3
                            +I+g+2+g*(4+2*w)+2*w+I+1)
        return raw, [(len(prefix)+i*(4+2*w)+4+w-width(m), w) for i in self.positions]


def build(b, u, z, left, right):
    c = Circuit()
    side = c.const(b)
    back = c.inv(side)
    horizontal = [c.const(x) for x in bits(u, width(P))]
    other = [c.const(x) for x in bits(z, width(P))]
    v = [c.xor(x, y) for x, y in zip(horizontal, other)]
    x, col = c.divide(list(range(2, X+2)))
    y, row = c.divide(list(range(X+2, I+2)))
    left_end = c.sub(bits(t-4, X), horizontal+[0]*(X-len(horizontal)))[0]
    minus_u = c.sub([0]*X, horizontal+[0]*(X-len(horizontal)))[0]
    right_end = c.sub(bits(t+4, X), minus_u)[0]
    top = c.sub(v+[0]*(Y-len(v)), bits(2**Y-2, Y))[0]
    border = c.value(x, t-1)
    before = c.lt(x, bits(t-1, X))
    start, end = c.eq(x, left_end), c.eq(x, right_end)
    neg = c.AND(c.lt(left_end, x), before)
    pos = c.AND(c.inv(before), c.inv(border), c.lt(x, right_end))
    # All shape tests are disjoint. Combine masks of equal states.
    active = defaultdict(list)
    def put(condition, state):
        active[state].append(condition)

    floor = c.value(y, 0)
    put(c.AND(floor, border), "in0")
    put(c.AND(floor, c.value(x, t)), "in1")
    put(c.AND(floor, c.value(x, t+2)), "pair")
    level = c.eq(y, top)
    put(c.AND(border, c.inv(floor), c.lt(y, top)), tile.sides(south, north))
    for cond, out, inside, final in ((side, east, pos, end), (back, west, neg, start)):
        other_end = (out+2) % 4
        put(c.AND(cond, level, border), tile.sides(south, out))
        put(c.AND(cond, level, inside), tile.sides(other_end, out))
        put(c.AND(cond, level, final), tile.sides(other_end, None))

    local = y[:width(2*R*L)]
    shift = width(8*L*P)
    region = c.value(local[shift:], (R//4) >> shift)
    w = [c.xor(x0, y0) for x0, y0 in zip(local[3:3+width(P)], v)]
    match = c.membership(local[3+width(P):shift], w, left, right)
    lo = c.AND(region, match, c.value(local[:3], 0))
    hi = c.AND(region, match, c.value(local[:3], 1))
    for ybit, xbit, enter, leave in (
            (lo, start, None, east), (lo, neg, west, east), (lo, border, west, north),
            (hi, border, south, east), (hi, pos, west, east), (hi, end, west, None)):
        put(c.AND(ybit, xbit, side), tile.sides(enter, leave))
        put(c.AND(ybit, xbit, back), tile.sides(leave, enter))

    pixels = {(i, j): c.AND(c.value(col, i), c.value(row, j))
              for i, j in product(range(S), repeat=2)}
    outputs = [[], []]
    for state, terms in active.items():
        enabled = c.OR(terms)
        patch = image(state)
        for value in (0, 1):
            indicator = c.OR(wire for p, wire in pixels.items() if patch[p] == value)
            outputs[value].append(c.AND(enabled, indicator))
    zero, one = map(c.OR, outputs)
    return c.encode(c.inv(c.OR((zero, one))), one)


def compare(raw, cells, points):
    cursor = 0
    def take(n):
        nonlocal cursor
        cursor += n
        return raw[cursor-n:cursor]

    def unary():
        return len(take(raw.index("0", cursor)-cursor+1))-1

    assert [int(take(unary()), 2) for _ in range(3)] == [S, t, R]
    i, g = unary(), unary()
    assert i == I
    w = (i+g+1).bit_length()
    ones = (1 << len(points))-1

    def packed(j, k):
        return sum(((pair[j] >> k) & 1) << r for r, pair in enumerate(points))

    values = [0, ones]+[packed(j, k) for j, size in enumerate((X, Y)) for k in range(size)]
    for _ in range(g):
        tt = take(4)
        x, y = (values[int(take(w), 2)] for _ in range(2))
        z = 0
        for bit, mask in zip(tt, (~x & ~y, ~x & y, x & ~y, x & y)):
            if bit == "1":
                z |= mask
        values.append(z & ones)
    hi, lo = (values[int(take(w), 2)] for _ in range(2))
    assert (int(take(X), 2), int(take(Y), 2), int(take(1))) == face
    assert cursor == len(raw)
    for r, (x, y) in enumerate(points):
        value = 2 if ((hi >> r) & 1) else ((lo >> r) & 1)
        if x in (0, 2*W) or y in (0, W):
            value = {(W-1, 0): 0, (W, 0): 1}.get((x, y), 2)
        assert value == label(cells, x, y), (r, x, y, value, label(cells, x, y))
    return g, w


def samples(cells, rng):
    points = {(W-1, 0), (W, 0), (2*W, W), face[:2]}
    for x, y in cells:
        for i, j in product((0, 1, 16, 17, 18, 19, 35, 36), repeat=2):
            points.add((W+S*x+i, S*y+j))
        for _ in range(12):
            points.add((W+S*x+rng.randrange(S), S*y+rng.randrange(S)))
    for _ in range(200):
        points.add((rng.randrange(2*W+1), rng.randrange(W+1)))
        points.add((W+rng.randrange(-9*S, 10*S), rng.randrange(W)))
    return sorted(points)


def main():
    rng = Random(23456)
    lengths, total = set(), 0
    for b, u in product(range(2), range(P)):
        z = (3*u+b) % P
        left, right = blocks[(u+b) % 4], blocks[(2*u+b) % 4]
        cells = board(b, u, z, words(left, right))
        raw, entries = build(b, u, z, left, right)
        points = samples(cells, rng)
        g, w = compare(raw, cells, points)
        lengths.add((len(raw), g, w))
        total += len(points)
        assert len(entries) == k*L
        for j, (at, width0) in enumerate(entries):
            assert w == width0
            for block, pos in ((left, at), (right, at+w)):
                assert int(raw[pos:pos+width(m)], 2) == block[j//m][j % m]
    assert len(lengths) == 1
    print("8 small prints (N, gates, index width)", lengths.pop(), "vertices", total)
    base, entries = build(0, 0, 0, blocks[0], blocks[0])
    for owner in range(2):
        changed = set()
        choices = [blocks[0], blocks[0]]
        for v in blocks:
            choices[owner] = v
            raw, same = build(0, 0, 0, *choices)
            assert same == entries and len(raw) == len(base)
            changed.update(i for i, (x, y) in enumerate(zip(base, raw)) if x != y)
        assert changed == {at+owner*w for at, w in entries}


if __name__ == "__main__":
    main()
