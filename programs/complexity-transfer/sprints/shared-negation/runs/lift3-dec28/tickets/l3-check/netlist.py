"""Build first, then evaluate. Complementing a circuit wire needs an explicit gate."""
from collections import Counter


class Net:
    def __init__(self, inputs):
        self.n = inputs
        self.start = 2 + inputs  # wire 0, wire 1, then the common variables
        self.gates = []

    def put(self, op, *args):
        wire = self.start + len(self.gates)
        assert all(0 <= i < wire for i in args)
        assert (op, len(args)) in {("&", 2), ("|", 2), ("!", 1)}
        self.gates.append((op, args))
        return wire

    def evaluate(self):
        # Each bit of a Python integer represents one input to this fixed DAG.
        mask = (1 << (1 << self.n)) - 1
        val = [0, mask]
        for i in range(self.n):
            run = 1 << i
            val.append(mask // ((1 << run) + 1) << run)
        for op, args in self.gates:
            x = val[args[0]]
            if op == "!":
                val.append(mask ^ x)
            elif op == "&":
                val.append(x & val[args[1]])
            else:
                val.append(x | val[args[1]])
        return val


def constant(value, width):
    assert 0 <= value < (1 << width)
    return [(b, 1-b) for b in map(int, f"{value:0{width}b}")]


def adder(g, left, right, carry=0):
    def parity(a, b):
        return tuple(g.put("|", g.put("&", a[0], b[1-i]), g.put("&", a[1], b[i]))
                     for i in range(2))

    def majority(a, b, c):
        return g.put("|", g.put("|", g.put("&", a, b), g.put("&", b, c)),
                     g.put("&", c, a))

    out = []
    c = (carry, 1-carry)
    for a, b in zip(reversed(left), reversed(right), strict=True):
        out.append(parity(parity(a, b), c))
        c = tuple(majority(*lane) for lane in zip(a, b, c))
    return out[::-1]


def fold(g, pairs, tail):
    for a, b in reversed(pairs):
        tail = g.put("|", g.put("&", a, b), g.put("&", g.put("|", a, b), tail))
    return tail


def traverse(g, source, k, feed):
    original, output = source
    wires = list(range(g.start))
    count = 0
    for op, args in original.gates:
        if op == "!":
            wires.append(feed(count, wires[args[0]]))
            count += 1
        else:
            wires.append(g.put(op, *(wires[i] for i in args)))
    assert count <= k
    for i in range(count, k):
        feed(i, 0)
    return wires[output]


def query(g, left, right, k, threshold):
    def compare(head, w):
        pairs = []

        def supply(i, d):
            low = w[len(head)+i][1]
            pairs.append((d, low))
            return low

        traverse(g, right, k, supply)
        top = [(bit, w[j][1]) for j, bit in enumerate(head)]
        return fold(g, top + pairs, 1)

    rails = []

    def shift(i, c):
        suffix = [(1, 0)] + [(0, 1)] * (k-i-1)
        other = [(b, z) for z, b in rails]
        w = adder(g, [(0, 1)] + threshold, [(0, 1)] * 2 + other + suffix)
        b = compare([0, 1], w)
        rails.append((c, b))
        return b

    first = traverse(g, left, k, shift)
    answer = g.put("|", compare([0], threshold), fold(g, rails, 0))
    return answer, rails, first


def merge(g, left, right, k):
    total = []
    for i in range(k+1):
        threshold = total + [(1, 0)] + [(0, 1)] * (k-i)
        ans, _, _ = query(g, left, right, k, threshold)
        total.append((ans, g.put("!", ans)))
    last = adder(g, total, constant(1, k+1))
    _, p, first = query(g, left, right, k, last)
    q = adder(g, total, [(1, 0)] + [(b, c) for c, b in p], 1)[1:]
    second = traverse(g, right, k, lambda i, d: q[i][1])
    return (first, second), (p, q, total)


def original(source, k):
    g, out = source
    vals = g.evaluate()
    cuts = [vals[args[0]] for op, args in g.gates if op == "!"]
    return vals[out], cuts + [0] * (k-len(cuts)), len(g.gates)-len(cuts)


def check(label, left, right, k):
    n = left[0].n
    assert n == right[0].n
    x, p, u = original(left, k)
    y, q, v = original(right, k)
    g = Net(n)
    outputs, (a, b, total) = merge(g, left, right, k)
    costs = Counter(op for op, _ in g.gates)
    per_query = u + (k+1)*v + 22*k*(k+2) + 4*(k*(k+2) + k+1) + 4*k + 1
    assert costs["!"] == k+1
    assert len(g.gates) == (k+2)*per_query + v + 44*(k+1) + k+1
    assert len(g.gates) <= (k+2)*u + ((k+2)*(k+1)+1)*v + 100*(k+2)**3
    vals = g.evaluate()
    assert tuple(vals[i] for i in outputs) == (x, y)
    for got, expected in [(a, p), (b, q)]:
        for (hi, lo), want in zip(got, expected, strict=True):
            assert vals[hi] == want and vals[lo] == vals[1] ^ want

    # Independent truth tables of the integer sum and all threshold predicates.
    rows = 1 << n
    bins = [bytearray((rows+7)//8) for _ in range(2 << k)]
    for j in range(rows):
        s = sum((((c >> j) & 1) + ((d >> j) & 1)) << (k-i-1)
                for i, (c, d) in enumerate(zip(p, q)))
        bins[s][j//8] |= 1 << (j % 8)
    masks = [int.from_bytes(row, "little") for row in bins]
    for i, (hi, lo) in enumerate(total):
        want = sum(m for s, m in enumerate(masks) if s & (1 << (k-i)))
        assert vals[hi] == want and vals[lo] == vals[1] ^ want
    expected = 0
    for s in reversed(range(len(bins))):
        expected |= masks[s]
        single = Net(n)
        answer, _, _ = query(single, left, right, k, constant(s, k+1))
        assert all(op != "!" for op, _ in single.gates)
        assert len(single.gates) == per_query
        assert single.evaluate()[answer] == expected
    print(label, k, rows, rows*len(bins), u, v, costs["!"], len(g.gates))


def register(k, side):
    g = Net(2*k)
    out = side
    for i in range(k):
        out = g.put("!", 2 + side*k + i)
    return g, out


def adaptive(k, side):
    # Independent enables on every conjunction of earlier replacements.
    # Any monotone truth table per cut can be selected on each side.
    width = (1 << k)-1
    g = Net(2*width)
    controls = iter(range(2+side*width, 2+(side+1)*width))
    prev = []
    for i in range(k):
        bit = 0
        for subset in range(1 << i):
            term = next(controls)
            for j, wire in enumerate(prev):
                if subset & (1 << j):
                    term = g.put("&", term, wire)
            bit = g.put("|", bit, term)
        prev.append(g.put("!", bit))
    out = prev[0]
    for wire in prev[1:]:
        out = g.put("|" if side else "&", out, wire)
    return g, out


def overlap(long):
    # The identical prefix can be shared in the original pair. Count it twice.
    g = Net(4)
    h = g.put("&", 2, 3)
    z = g.put("!", h)
    if not long:
        return g, z
    r = g.put("!", z)
    s = g.put("!", g.put("|", g.put("&", z, 4), g.put("&", r, 5)))
    return g, g.put("|", g.put("&", h, s), g.put("&", z, 5))


if __name__ == "__main__":
    print("case k inputs threshold_cases u v NOT gates")
    for k in range(7):
        check("register", register(k, 0), register(k, 1), k)
    check("adaptive", adaptive(3, 0), adaptive(3, 1), 3)
    for side in [True, False]:
        check("overlap", overlap(side), overlap(not side), 5)
