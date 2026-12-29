"""Finite gate-list and length checks for the two maps in maps.md.

The inputs below are small synthetic tables. All gates have fan-in two.
Truth-table entries are indexed by 2*a+b, with entry zero printed first.
"""

from itertools import product


def bits(k):
    return max(1, k.bit_length())


def number(k):
    return "1"*bits(k) + "0" + format(k, "b")


def width(i, g):
    return (i+g+1).bit_length()


def size(i, g, outputs):
    w = width(i, g)
    return i+g+2 + (4+2*w)*g + outputs*w


class ListOfGates:
    def __init__(self, inputs):
        self.i = inputs
        self.gates = []
        self.inputs = tuple(range(2, 2+inputs))

    def gate(self, word, a, b):
        here = self.i+2+len(self.gates)
        assert len(word) == 4 and 0 <= a < here and 0 <= b < here
        self.gates.append((word, a, b))
        return here

    def copy(self, source, inputs, outputs):
        assert len(inputs) == source.i
        refs = [0, 1] + list(inputs)
        for word, a, b in source.gates:
            refs.append(self.gate(word, refs[a], refs[b]))
        return [refs[o] for o in outputs]

    def equal(self, wires, k):
        assert 0 <= k < 1 << len(wires)
        equal = 1
        for j, x in enumerate(wires):
            equal = self.gate("0001" if k >> j & 1 else "0010", equal, x)
        return equal

    def less(self, wires, k):
        assert 0 <= k < 1 << len(wires)
        less = 0
        for j, x in enumerate(wires):
            less = self.gate("1011" if k >> j & 1 else "0010", less, x)
        return less

    def serial(self, outputs):
        g = len(self.gates)
        w = width(self.i, g)
        ref = lambda j: format(j, f"0{w}b")
        s = "1"*self.i+"0"+"1"*g+"0"
        s += "".join(word+ref(a)+ref(b) for word, a, b in self.gates)
        s += "".join(map(ref, outputs))
        assert len(s) == size(self.i, g, len(outputs))
        return s

    @staticmethod
    def read(s, arity):
        i = s.index("0")
        g = s.index("0", i+1)-i-1
        w = width(i, g)
        body = iter(s[i+g+2:])
        ref = lambda: int("".join(next(body) for _ in range(w)), 2)
        board = ListOfGates(i)
        for _ in range(g):
            word = "".join(next(body) for _ in range(4))
            board.gate(word, ref(), ref())
        outputs = [ref() for _ in range(arity)]
        assert list(body) == [] and board.serial(outputs) == s
        return board, outputs

    def evaluate(self, x, outputs):
        data = [0, 1] + [(x >> j) & 1 for j in range(self.i)]
        for word, a, b in self.gates:
            data.append(int(word[2*data[a]+data[b]]))
        return tuple(data[j] for j in outputs)


def table(values, signed=False):
    n = len(values).bit_length()-1
    assert len(values) == 1 << n
    circuit = ListOfGates(n)

    def column(symbols):
        z = 0
        for j, bit in enumerate(symbols):
            # Keep the same gate count even on the constant functions.
            hit = circuit.equal(circuit.inputs, j)
            z = circuit.gate("0111" if bit else "0011", z, hit)
        return z

    outputs = [column(v == 1 for v in values)]
    if signed:
        outputs.append(column(v != 0 for v in values))
    return ListOfGates.read(circuit.serial(outputs), len(outputs))


def geometry(source, outputs, t):
    """Input wires x then y, least significant first within each block."""
    m = 1 << source.i
    s = 36*m
    p, q = bits(2*t*s), bits(t*s)
    c = ListOfGates(p+q)
    x, y = c.inputs[:p], c.inputs[p:]
    i = y[2:]
    z, *active = c.copy(source, i[:source.i], outputs)
    seam = c.equal(x, t*s)
    data = c.less(i, 3*m)
    slot = c.less(i, 3*m+1)
    if active:
        slot = c.gate("0001", slot, c.gate("1101", data, active[0]))
    high = c.gate("1110", c.gate("0001", seam, y[1]), slot)
    low = c.gate("0110", c.gate("0001", data, z), y[0])
    g = len(source.gates)+p+2*q+2*len(active)
    assert len(c.gates) == g
    code = c.serial([high, low])
    prefix = number(s)+number(t)+number(0)
    length = sum(2*bits(x)+1 for x in (s, t, 0)) + size(p+q, g, 2)
    assert len(prefix+code) == length
    return ListOfGates.read(code, 2)


def paired(source, outputs, w):
    """Circuit for one padded row and one coin, with both endpoint overrides."""
    p, q = bits(2*w), bits(w)
    c = ListOfGates(q+1)
    y, coin = c.inputs[:-1], c.inputs[-1]
    yp, carry = [], 1
    for j, v in enumerate(y):
        yp.append(c.gate("0110", v, carry))
        if j+1 < q:
            carry = c.gate("0001", v, carry)
    x = [(w >> j) & 1 for j in range(p)]
    u, a = c.copy(source, x+list(y), outputs)
    v, b = c.copy(source, x+yp, outputs)
    live = c.less(y, w)
    bottom, top = c.equal(y, 0), c.equal(y, w-1)
    u = c.gate("0010", u, bottom)
    a = c.gate("0111", a, bottom)
    v = c.gate("0111", v, top)
    enabled = c.gate("0010", c.gate("0010", live, u), v)
    moved = c.gate("0001", enabled, c.gate("0110", a, b))
    selected = c.gate("0111", c.gate("0001", a, moved), c.gate("0010", coin, moved))
    assert len(c.gates) == 2*len(source.gates)+5*q+9
    return ListOfGates.read(c.serial([selected]), 1)


def check_pair(c, outputs, w, seam):
    q = bits(w)
    back, result = paired(c, outputs, w)
    d = 0
    total = 0
    for j in range(1 << q):
        pair = tuple(back.evaluate(j+(u << q), result)[0] for u in (0, 1))
        edge = tuple(seam[j:j+2])
        weight = int(edge == (1, 0))-int(edge == (0, 1))
        assert pair == ((1, 1) if weight == 1 else (0, 0) if weight == -1 else (0, 1))
        d += weight
        total += sum(pair)
    assert total == (1 << q)+d
    return d


def controls():
    """Boundary overrides, including raw 11, padded indices and actual d=0,1."""
    values = set()
    for w in (72, 108, 144):
        p, q = bits(2*w), bits(w)
        c = ListOfGates(p+q)
        y = c.inputs[p:]
        for outputs in product([0, 1, y[0], y[1], y[-1]], repeat=2):
            seam = [1]
            for j in range(1, w):
                h, l = c.evaluate(w+(j << p), outputs)
                seam.append(2 if h else l)
            seam.append(2)
            values.add(check_pair(c, outputs, w, seam))
    assert {0, 1} <= values
    return values


def sign(a, b, c):
    if a == b or a == c or b == c:
        return 0
    return 1 if (b-a) % 3 == 1 else -1


def audit(values, t, signed):
    m = len(values)
    s = 36*m
    w = s*t
    p = bits(2*w)
    c, outputs = geometry(*table(values, signed), t)
    expected = {(w-1, 0, 0): 1}
    seam = [1]+[2]*w
    for i, v in enumerate(values*3+(-1,)):
        if v:
            j = 4*i+2
            seam[j:j+2] = [int(v > 0), int(v < 0)]
            expected[w-1, j, 0] = -v
            expected[w, j, 1] = v
    d = check_pair(c, outputs, w, seam)
    assert d == 3*sum(values)-1 and (d > 0) == (sum(values) > 0)
    assert d not in (0, 1)
    found = {}
    boxes = {}
    prev = [2]*(2*w+1)
    prev[w-1:w+1] = [0, 1]
    for j in range(1, w+1):
        row = [2]
        for x in range(1, 2*w):
            h, l = c.evaluate(x+(j << p), outputs)
            value = 2 if h or j == w else l
            assert value == (seam[j] if x == w else 2)
            row.append(value)
        row.append(2)
        for x in range(2*w):
            a, b, e, f = prev[x], prev[x+1], row[x+1], row[x]
            for side, v in enumerate((sign(a, b, e), sign(a, e, f))):
                if v:
                    found[x, j-1, side] = v
                    box = (x//s, (j-1)//s)
                    boxes[box] = boxes.get(box, 0)+v
        prev = row
    assert found == expected
    assert boxes == {(t-1, 0): 1-d, (t, 0): d}
    if not signed:
        assert len(found) == 6*m+3
    return len(found), int(sum(values) == 0)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    print("75 reverse controls, signed sums", sorted(controls()), flush=True)
    for signed, alphabet, lengths in [(False, (-1, 1), (1, 2, 4)),
                                      (True, (-1, 0, 1), (1, 2))]:
        cases = triangles = ties = 0
        for m in lengths:
            for values in product(alphabet, repeat=m):
                for t in ((2, 3) if m == 1 else (2,)):
                    count, tie = audit(values, t, signed)
                    cases += 1
                    triangles += count
                    ties += tie
        print("signed" if signed else "Boolean", cases, "boards,", triangles,
              "full faces,", ties, "ties", flush=True)
