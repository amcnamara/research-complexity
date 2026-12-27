"""Two explicit translators. Integer wire IDs identify physical gates.

The tuple of direct dependencies is computed from paths in the allocated DAG
including both inputs to a constant-masked AND/OR. No Boolean simplification.
"""

from itertools import product
from random import Random


class Circuit:
    def __init__(self, n):
        self.n = n
        self.ops = []
        self.inv = []
        self.sources = []

    def sources_of(self, a):
        return self.sources[a - self.n - 2] if a >= self.n + 2 else frozenset()

    def put(self, op, a, b=None):
        j = self.n + 2 + len(self.ops)
        assert 0 <= a < j
        if op == "~":
            assert b is None
            src = frozenset({len(self.inv)})
            self.inv.append(j)
        else:
            assert op in ("&", "|") and 0 <= b < j
            src = self.sources_of(a) | self.sources_of(b)
        self.ops.append((op, a, b))
        self.sources.append(src)
        return j

    def ids(self):
        return enumerate(self.ops, self.n + 2)

    def edges(self):
        return [self.sources_of(a) for op, a, _ in self.ops if op == "~"]

    def binary(self):
        return len(self.ops) - len(self.inv)

    def eval(self, inputs, mask):
        assert len(inputs) == self.n
        wires = [0, mask] + list(inputs)
        for op, a, b in self.ops:
            if op == "~":
                wires.append(mask ^ wires[a])
            elif op == "&":
                wires.append(wires[a] & wires[b])
            else:
                wires.append(wires[a] | wires[b])
        return wires


def flatten(c):
    """Return the parallel circuit and the image of every old wire."""
    if not all(src <= {i - 1} for i, src in enumerate(c.edges())):
        raise ValueError("path bypasses the preceding NOT")
    d = Circuit(c.n)
    old = list(range(c.n + 2))
    ends = [(j, j) for j in old]
    pos = neg = None
    for j, (op, a, b) in c.ids():
        if op == "~":
            lo, hi = ends[a]
            if pos is None:
                assert lo == hi
                neg = lo
                pos = d.put("~", lo)
            else:
                x = d.put("~", lo)
                y = d.put("~", hi)
                pos, neg = (d.put("&", x, d.put("|", y, neg)),
                            d.put("|", lo, d.put("&", hi, pos)))
            old.append(pos)
            ends.append((0, 1))
        else:
            wire = d.put(op, old[a], old[b])
            old.append(wire)
            if c.sources_of(j):
                if len(c.sources_of(j)) == 1:
                    ends.append(tuple(d.put(op, ends[a][t], ends[b][t]) for t in range(2)))
                else:
                    # No continuation with two exposed NOT outputs can feed a producer.
                    ends.append(None)
            else:
                ends.append((wire, wire))
    k = len(c.inv)
    assert len(d.inv) == max(0, 2 * k - 1)
    assert not any(d.edges())
    assert d.binary() <= 3 * c.binary() + 4 * max(0, k - 1)
    return d, old


RANKS = (7, 5, 8, 2, 6, 1, 4, 3)


def ordered_groups(m):
    """Sort each octet, then pair its lower four with the next upper four."""
    groups = [sorted(range(i, min(i + 8, m)), key=lambda j: RANKS[j % 8])
              for i in range(0, m, 8)]
    yield from groups
    for g, h in zip(groups, groups[1:]):
        yield [j for j in g if RANKS[j % 8] <= 4] + [j for j in h if RANKS[j % 8] > 4]


def invert(c, values):
    """Invert arbitrary positive wires. Decoder outputs never feed a NOT."""
    if not values:
        return []
    w = list(values)
    if len(w) % 2 == 0:
        w.append(0)
    m = len(w)
    log = []
    for group in ordered_groups(m):
        for stop in range(1, len(group)):
            for j in reversed(range(stop)):
                u, v = group[j], group[j + 1]
                a, b = w[u], w[v]
                log.append((u, v, a, b))
                w[u], w[v] = c.put("&", a, b), c.put("|", a, b)
    assert len(log) <= 7 * m
    z = c.put("~", w[0])
    inv = [z]
    p = 0
    for i in range(1, (m + 1) // 2):
        lo, hi = 2 * i - 1, 2 * i
        if i >= 2:
            p = lo - 2 + int(i % 4 in (0, 1))
        z = c.put("~", c.put("|", w[lo], c.put("&", w[hi], z)))
        inv.extend([c.put("|", z, inv[p]), c.put("&", z, inv[p])])
    for u, v, a, b in reversed(log):
        l, h = inv[u], inv[v]
        inv[u], inv[v] = (c.put("|", h, c.put("&", b, l)),
                          c.put("|", h, c.put("&", a, l)))
    return inv[:len(values)]


def serialize(c):
    """Return the serial circuit and the image of every parallel circuit wire."""
    if any(c.edges()):
        raise ValueError("input layer already contains a chain")
    d = Circuit(c.n)
    old = list(range(c.n + 2)) + [None] * len(c.ops)
    for j, (op, a, b) in c.ids():
        if op != "~" and not c.sources_of(j):
            old[j] = d.put(op, old[a], old[b])
    results = invert(d, [old[a] for op, a, b in c.ops if op == "~"])
    for j, inv in zip(c.inv, results):
        old[j] = inv
    for j, (op, a, b) in c.ids():
        if old[j] is None:
            old[j] = d.put(op, old[a], old[b])
    m = len(c.inv)
    k = (m + 2) // 2 if m else 0
    assert len(d.inv) == k
    assert d.edges() == ([set()] + [{i} for i in range(k - 1)] if k else [])
    assert d.binary() <= c.binary() + (42 * (2 * k - 1) + 4 * (k - 1) if k else 0)
    return d, old


def truth(n):
    """All assignments packed across the bits of each wire."""
    length = 1 << n
    mask = (1 << length) - 1
    columns = []
    for j in range(n):
        span = 1 << j
        columns.append(mask // ((1 << span) + 1) << span)
    return columns, mask


def compare(c, d, old, inputs, mask):
    before = c.eval(inputs, mask)
    after = d.eval(inputs, mask)
    assert len(old) == len(before)
    assert all(before[j] == after[i] for j, i in enumerate(old))


def corners(n):
    # Any tuple of output bits of the first sorting pass occurs as an input.
    groups = [sorted(range(i, min(i + 8, n)), key=lambda j: RANKS[j % 8])
              for i in range(0, n, 8)]
    for counts in product(*(range(len(group) + 1) for group in groups)):
        raw = [0] * n
        for group, cut in zip(groups, counts):
            for j in group[cut:]:
                raw[j] = 1
        yield raw


def tests():
    count = 0
    for m in range(21):
        a = Circuit(m)
        for j in range(m):
            a.put("~", 2 + j)
        b, old = serialize(a)
        compare(a, b, old, *truth(m))
        count += 1 << m
        if m <= 12:
            back, table = flatten(b)
            compare(b, back, table, *truth(m))
    print("Full cubes through 20 producer bits:", count)
    corners_tested = 0
    for m in range(17, 33, 2):
        a = Circuit(m)
        for j in range(m):
            a.put("~", 2 + j)
        b, old = serialize(a)
        inputs = [0] * m
        for j, bits in enumerate(corners(m)):
            for i, bit in enumerate(bits):
                inputs[i] |= bit << j
        compare(a, b, old, inputs, (1 << (j + 1)) - 1)
        corners_tested += j + 1
    print("Sorted partial groups with two or more boundaries:", corners_tested)
    rng = Random(8717)
    n = 8
    for length in (1, 2, 7, 33, 256, 4096):
        c = Circuit(n)
        shared = c.put("|", 2, 3)
        z = c.put("~", shared)
        out = z
        for i in range(1, length):
            # The raw shared wire and a partial producer both feed the final computation.
            t = c.put("&", z, shared)
            u = c.put("|", t, 2 + rng.randrange(n))
            z = c.put("~", u)
            out = c.put("|", c.put("&", out, z), t)
        d, old = flatten(c)
        compare(c, d, old, *truth(n))
        if length == 4096:
            # On x0=1, x1..x7=0 an OR with x0 would stop alternation.
            # A separate chain below alternates without interruption.
            print("Shared serial gates (binary, unary) before and after:",
                  (c.binary(), len(c.inv)), (d.binary(), len(d.inv)))
    long = Circuit(2)
    shared = long.put("|", 2, 3)
    z = 2
    for _ in range(4096):
        z = long.put("~", long.put("&", shared, z))
    par, old = flatten(long)
    compare(long, par, old, *truth(2))
    run = long.eval([1, 0], 1)
    assert [run[j] for j in long.inv] == [0, 1] * 2048
    # Non-independent positive producers with complement and input reuse.
    c = Circuit(n)
    p = c.put("&", 2, 3)
    z = c.put("~", p)
    for i in range(50):
        u = c.put("|", p, 2 + i % n)
        w = c.put("~", u)
        z = c.put("&", c.put("|", z, u), w)
    serial, old = serialize(c)
    compare(c, serial, old, *truth(n))
    bad = Circuit(1)
    first = bad.put("~", 2)
    second = bad.put("~", first)
    bad.put("~", bad.put("&", 0, bad.put("|", first, second)))
    try:
        flatten(bad)
    except ValueError:
        print("Bypass rejected even behind a zero mask")
    else:
        raise AssertionError("syntactic bypass lost")


if __name__ == "__main__":
    tests()
