"""Build binary gate lists for both pointers and their common label.

Only local graph evaluation is implemented. The finite replay compares
serialized gates to copies.py before the separate labelled trace conversion.
"""

from functools import reduce
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

from copies import ROOT, S, board, pointers, rim, sign


support = run_path(str(Path(__file__).resolve().parents[1]/"bit-succinct-seam"/"replay.py"))
Gates = support["ListOfGates"]


def vec(value, width):
    """Little-endian constants. Wires 0 and 1 are reserved."""
    return tuple((value >> j) & 1 for j in range(width))


def pad(word, width):
    return word[:width]+(0,)*max(0, width-len(word))


class Net(Gates):
    def both(self, *pins):
        return reduce(lambda a, b: self.gate("0001", a, b), pins)

    def either(self, *pins):
        return reduce(lambda a, b: self.gate("0111", a, b), pins)

    def flip(self, bit):
        return self.gate("1100", bit, 0)

    def xor(self, a, b):
        return self.gate("0110", a, b)

    def mux(self, bit, yes, no):
        assert len(yes) == len(no)
        neg = self.flip(bit)
        return tuple(self.either(self.both(bit, a), self.both(neg, b)) for a, b in zip(yes, no))

    def eq(self, u, v):
        assert len(u) == len(v)
        return self.both(*(self.gate("1001", a, b) for a, b in zip(u, v)))

    def add(self, u, v, carry=0):
        out = []
        for a, b in zip(u, pad(v, len(u))):
            d = self.xor(a, b)
            out.append(self.xor(d, carry))
            carry = self.either(self.both(a, b), self.both(d, carry))
        return tuple(out), carry

    def plus(self, u, value):
        return self.add(u, vec(value, len(u)))[0]

    def minus(self, value, u):
        return self.add(vec(value, len(u)), tuple(map(self.flip, u)), 1)[0]

    def lt(self, u, v):
        assert len(u) == len(v)
        return self.flip(self.add(u, tuple(map(self.flip, v)), 1)[1])

    def below(self, u, value):
        return 1 if value >= 1 << len(u) else self.less(u, value)

    def times(self, u, value, width):
        out = vec(0, width)
        for j in range(value.bit_length()):
            if value >> j & 1:
                out = self.add(out, (0,)*j+u)[0]
        return out


def widths(t, s):
    h = (s-1).bit_length()
    return 2, (2*t-1).bit_length(), (t-1).bit_length(), 1, h+2, h+2, 2*h+1


def build(t, s, source, outputs):
    w = t*s
    a, b = (2*w).bit_length(), w.bit_length()
    assert source.i == a+b and len(outputs) == 2
    fields = widths(t, s)
    _, u, v, _, length, _, span = fields
    h = length-2
    n = sum(fields)
    c = Net(n)
    wires = iter(c.inputs)
    kind, i, j, (double,), p, q, site = (tuple(next(wires) for _ in range(z)) for z in fields)
    zero = vec(0, n)
    triangle, boundary = vec(1, 2), vec(2, 2)
    tri = c.equal(kind, 1)
    prefix = i+j+(double,)+p+q
    gx, gy = c.times(i, s, a), c.times(j, s, b)
    calls = 0

    def read(pt):
        nonlocal calls
        calls += 1
        x = c.add(gx, pt[:length])[0]
        y = c.add(gy, pt[length:])[0]
        hi, lo = c.copy(source, x+y, outputs)
        bottom = c.equal(y, 0)
        edge = c.either(bottom, c.equal(x, 0), c.equal(x, 2*w), c.equal(y, w))
        interior = c.both(c.flip(edge), c.flip(hi))
        return (c.either(c.both(bottom, c.equal(x, w-1)), c.both(interior, c.flip(lo))),
                c.either(c.both(bottom, c.equal(x, w)), c.both(interior, lo)))

    def signs(l, r):
        return c.both(l[0], r[1]), c.both(l[1], r[0])

    def wall(k):
        """First and second point, incident triangle and opposite-box singleton."""
        def z(value):
            return vec(value, length)

        low, high = z(0), z(s)
        east, north, west = c.plus(k, -s), c.minus(3*s, k), c.minus(4*s, k)
        first = (k+low, high+east, north+high, low+west)
        last = (c.plus(k, 1)+low, high+c.plus(east, 1),
                c.plus(north, -1)+high, low+c.plus(west, -1))
        pos = (k[:h]+vec(0, h)+(0,), vec(s-1, h)+east[:h]+(0,),
               c.plus(north, -1)[:h]+vec(s-1, h)+(1,), vec(0, h)+c.plus(west, -1)[:h]+(1,))
        boxes = (i+c.plus(j, -1), c.plus(i, 1)+j, i+c.plus(j, 1), c.plus(i, -1)+j)
        limits = [c.below(k, t0*s) for t0 in range(1, 4)]

        def choose(parts):
            x0, x1, x2, x3 = parts
            return c.mux(limits[0], x0, c.mux(limits[1], x1, c.mux(limits[2], x2, x3)))

        cols = (c.minus(3*s-1, k), c.minus(5*s-1, k))
        other = choose(cols+cols)
        mate = boundary+choose(boxes)+(0,)+other+low+pad(other, span)
        return choose(first), choose(last), choose(pos), mate

    def test(k):
        first, last, _, _ = wall(k)
        entering, leaving = signs(read(first), read(last))
        return c.both(c.below(k, 4*s), c.either(entering, leaving)), leaving

    genuine, outgoing = test(p)
    second, _ = test(q)
    tagged = c.both(genuine, c.either(c.both(double, second, c.lt(p, q)),
                                      c.both(c.flip(double), c.equal(q, 0))))
    x, y, up = site[:h], site[h:2*h], site[-1]
    k = site[:length]
    first, last, inside, across = wall(k)
    xx, yy = pad(x, length), pad(y, length)
    xp, yp = c.plus(xx, 1), c.plus(yy, 1)
    l0 = read(c.mux(tri, xx+yy, first))
    l1 = read(c.mux(tri, xp+c.mux(up, yp, yy), last))
    l2 = read(c.mux(up, xx+yp, xp+yp))
    assert calls == 7
    gate_in, gate_out = signs(l0, l1)
    supported = c.either(
        c.both(tri, c.below(x, s), c.below(y, s)),
        c.both(c.equal(kind, 2), c.below(k, 4*s), c.equal(site[length:], 0),
               c.either(gate_in, gate_out)))
    valid = c.both(c.below(i, 2*t), c.below(j, t), tagged, supported)

    # Join at a boundary site, directing the core edge from an incoming port.
    at_inlet = c.both(c.equal(i, t-1), c.equal(j, 0), c.equal(k, s-1))
    outside = c.mux(at_inlet, zero, across)
    at_p, before = c.eq(p, k), c.lt(p, k)
    pair = (1,)+c.mux(before, p+k, k+p)
    singleton = (0,)+c.mux(at_p, q, p)+vec(0, length)
    toggle = boundary+i+j+c.mux(double, singleton, pair)+site
    mate = c.mux(c.both(at_p, c.flip(double)), outside, toggle)
    inner = triangle+prefix+inside
    port_pred, port_succ = c.mux(gate_in, mate, inner), c.mux(gate_in, inner, mate)

    # Three neighbors in counterclockwise triangle order.
    def adj(on_wall, idx, newx, newy):
        return c.mux(on_wall, boundary+prefix+pad(idx, span),
                     triangle+prefix+newx+newy+(c.flip(up),))

    south = adj(c.equal(y, 0), xx, x, c.plus(y, -1))
    east = adj(c.equal(x, s-1), c.plus(yy, s), c.plus(x, 1), y)
    north = adj(c.equal(y, s-1), c.minus(3*s-1, xx), x, c.plus(y, 1))
    west = adj(c.equal(x, 0), c.minus(4*s-1, yy), c.plus(x, -1), y)
    diag = triangle+prefix+x+y+(c.flip(up),)
    tris = [c.mux(up, diag, south), c.mux(up, north, east), c.mux(up, west, diag)]
    prev = nxt = c.inputs
    for (enters, exits), neighbor in zip(
            [(gate_in, gate_out), signs(l1, l2), signs(l2, l0)], tris):
        prev = c.mux(enters, neighbor, prev)
        nxt = c.mux(exits, neighbor, nxt)
    pred = c.mux(tri, prev, port_pred)
    succ = c.mux(tri, nxt, port_succ)
    root = c.equal(c.inputs, 0)
    start = boundary+vec(t-1, u)+vec(0, v)+(0,)+vec(s-1, length)+vec(0, length)+vec(s-1, span)
    p_out = c.mux(valid, c.mux(double, succ, pred), c.inputs)
    s_out = c.mux(root, start, c.mux(valid, c.mux(double, pred, succ), c.inputs))
    bit = c.both(valid, c.xor(c.flip(c.below(i, t)), outgoing))
    return c, p_out+s_out+(bit,)


def encode(node, t, s):
    if node == ROOT:
        return 0
    (i, j), tag, site = node
    sizes = widths(t, s)
    h = sizes[4]-2
    if isinstance(site, int):
        loc, kind = site, 2
    else:
        x, y, up = site
        loc, kind = x+(y << h)+(up << (h+h)), 1
    values = (kind, i, j, len(tag)-1, tag[0], tag[-1] if len(tag) == 2 else 0, loc)
    result = 0
    for v, size in reversed(tuple(zip(values, sizes))):
        assert 0 <= v < 1 << size
        result = (result << size) + v
    return result


def evaluate_batch(c, outputs, rows):
    """An integer bit per finite test row. Check every printed output bit."""
    n = c.i
    mask = (1 << len(rows))-1

    def column(pos, shift):
        return sum(((r[pos] >> shift) & 1) << k for k, r in enumerate(rows))

    data = [0, mask]+[column(0, j) for j in range(n)]
    for word, u, v in c.gates:
        a, b = data[u], data[v]
        result = 0
        for bit, block in zip(word, (~a & ~b, ~a & b, a & ~b, a & b)):
            if bit == "1":
                result |= block
        data.append(result & mask)
    for k, out in enumerate(outputs):
        assert data[out] == column(1+k//n, k % n), k


def replay(t, s, source, outputs, cases):
    c, pins = build(t, s, source, outputs)
    serialized = c.serial(pins)
    got, pins = Gates.read(serialized, len(pins))
    cases = list(cases)
    for k in range(0, len(cases), 4096):
        evaluate_batch(got, pins, cases[k:k+4096])
    return len(cases), c.i, len(source.gates), len(c.gates), len(serialized)


def literal(t, labels):
    """A small rectangle description used only on the finite boards."""
    w = t*S
    a, b = (2*w).bit_length(), w.bit_length()
    c = Net(a+b)
    x, y = c.inputs[:a], c.inputs[a:]
    seen = [0, 0]
    for j in range(1, w):
        i = 1
        while i < 2*w:
            v = labels.get((i, j), 2)
            k = i+1
            while k < 2*w and labels.get((k, j), 2) == v:
                k += 1
            if v != 2:
                box = c.both(c.equal(y, j), c.flip(c.less(x, i)), c.less(x, k))
                seen[v] = c.either(seen[v], box)
            i = k
    return Gates.read(c.serial([c.flip(c.either(*seen)), seen[1]]), 2)


def controls(t, labels):
    key = lambda node: encode(node, t, S)

    def row(node):
        pred, succ, label, _ = pointers(node, t, labels)
        return key(node), key(pred), key(succ), label

    yield row(ROOT)
    for i, j in product(range(2*t), range(t)):
        def read(k):
            x, y = rim(k % (4*S))
            return labels.get((i*S+x, j*S+y), 2)

        ports = [k for k in range(4*S) if sign(read(k), read(k+1))]
        assert len(ports) <= 2
        for z in (1, 2):
            for tag in combinations(ports, z):
                for loc in product(range(S), range(S), range(2)):
                    yield row(((i, j), tag, loc))
                for p in range(4*S):
                    yield row(((i, j), tag, p))
        for p in ports:
            for q in range(4*S):
                yield row(((i, j), (p, q), p))
            good = key(((i, j), (p,), p))
            offset = sum(widths(t, S)[:5])
            for bad in (good | 1, good ^ 2, good | (1 << offset),
                        good | (1 << (sum(widths(t, S))-1)),
                        key(((i, j), (p,), (S, 0, 0))),
                        key(((2*t, j), (p,), p)), key(((i, t), (p,), p)),
                        key(((i, j), (4*S,), p))):
                yield bad, bad, bad, 0


def hidden(n, position):
    """One-or-two-port inlet box, with a short gate list even for a long seam."""
    s = 36 << n
    w = 2*s
    a, b = (2*w).bit_length(), w.bit_length()
    c = Net(a+b)
    x, y = c.inputs[:a], c.inputs[a:]
    present = int(position is not None)
    index = 0 if position is None else position
    active = c.both(present, c.equal(y[2:2+n], index))
    slot = c.both(c.equal(x, w), c.equal(y[2+n:], 0), y[1], active)
    return Gates.read(c.serial([c.flip(slot), y[0]]), 2)


def hidden_checks(n, position):
    s = 36 << n
    h = 4*(position or 0)+2
    p, q, r = s-1, s+h, 4*s-1-h
    left, right = (1, 0), (2, 0)
    entry = left, (p,), p
    face = left, (p,), (s-1, 0, 0)
    word = lambda node: encode(node, 2, s)
    yield 0, 0, word(entry), 0
    yield word(entry), 0, word(face), 0
    yield word(face), word(entry), word(face), 0
    a, b = (left, (q,), q), (right, (r,), r)
    x, y = (left, (q,), (s-1, h, 0)), (right, (r,), (0, h, 1))
    copies = left, (p, q), p
    extra = left, (q,), p
    if position is None:
        for node in (a, b, x, y, copies, extra):
            yield word(node), word(node), word(node), 0
    else:
        for node, pred, succ in (
            (a, b, x), (b, y, a), (x, a, x), (y, y, b),
            (copies, (left, (p, q), (s-1, 0, 0)), extra),
            (extra, copies, (left, (q,), (s-1, 0, 0)))):
            yield word(node), word(pred), word(succ), 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    print("rows, address width, label gates, combined gates, printed list bits")
    for traverse, patches in ((False, [(6, 0)]), (True, [(2*S+6, 1), (2*S+10, 1)])):
        values = board(3, traverse, patches, [(3, 1)] if traverse else [(2, 0)])
        print(replay(3, S, *literal(3, values), controls(3, values)))
    for n in (0, 1, 3, 8, 31):
        trials = [None, 0] if n == 0 else [None, 0, (1 << n)-1]
        results = [replay(2, 36 << n, *hidden(n, j), hidden_checks(n, j)) for j in trials]
        assert len(set(results)) == 1
        print(n, "index bits,", len(trials), "instances each", results[0])
