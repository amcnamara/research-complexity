"""Finite identity checks. No search for separators or address functions."""

from collections import Counter
from itertools import combinations, product

AND, OR, NOT = "and", "or", "not"


def bit(i, j):
    return (i >> j) & 1


def columns(k):
    """Packed truth tables for k inputs, one word per bit position."""
    size = 1 << k
    full = (1 << size) - 1
    return full, [full // ((1 << (1 << i)) + 1) << (1 << i) for i in range(k)]


class Net:
    def __init__(self, n):
        self.n = n
        self.ops = []

    def gate(self, op, x, y=None):
        self.ops.append((op, x, y))
        return self.n + len(self.ops) - 1

    def tree(self, op, leaves):
        level = list(leaves)
        assert level
        while len(level) > 1:
            level = [self.gate(op, a, b) for a, b in zip(level[::2], level[1::2])] + (
                level[-1:] if len(level) % 2 else []
            )
        return level[0]

    def conj(self, *items):
        return self.tree(AND, items)

    def disj(self, *items):
        return self.tree(OR, items)

    def evaluate(self, raw, full):
        values = list(raw)
        assert len(values) == self.n
        for op, a, b in self.ops:
            if op == AND:
                z = values[a] & values[b]
            elif op == OR:
                z = values[a] | values[b]
            else:
                assert op == NOT
                z = full ^ values[a]
            values.append(z)
        return values


def tree_layout(j):
    # W is the leftmost C_1. At the root's right OR use the left C_(j-1)
    # as padding, the right C_(j-1) for payload.
    js, ps = [], []
    length = 4
    while length < 4**j:
        js.extend(range(length, 2 * length))
        ps.extend(range(2 * length, (3 if length * 4 == 4**j else 4) * length))
        length *= 4
    start = 3 * length // 4
    # At every AND retain its left child. At every OR retain both.
    sparse = [start]
    for level in range(j - 2, -1, -1):
        sparse += [x + 4**level for x in sparse]
    assert set(range(length)) == set(js + ps + list(range(4)) + list(range(start, length)))
    return js, ps, start, sorted(sparse)


def block(code):
    y = (1 << bit(code, 0)) | (4 << bit(code, 1))
    x = y & (3 if bit(code, 2) else 12)
    return x, y


def book(c):
    # A small concrete table of ordered masks and column choices.
    return (*block((3 * c + 1) % 8), (9 * c + 3) % 16)


def build(direct):
    # Direct: 12 address bits, all pairwise check fields, 4 rows of 2.
    # Encoded: 2 index bits and a fixed 4-entry address book.
    j = 5 if direct else 4
    N = 4**j
    net = Net(N)
    ANDs, ORs = net.conj, net.disj
    level = list(range(N))
    while len(level) > 1:
        level = [ANDs(ORs(*level[t:t+2]), ORs(*level[t+2:t+4]))
                 for t in range(0, len(level), 4)]
        if len(level) == N // 4:
            W = level[0]
    G = level[0]
    assert len(net.ops) == N - 1
    js, ps, start, data = tree_layout(j)
    data = data[:8]
    left = iter(i for i in range(start, N) if i not in data)
    u, v = next(left), next(left)
    r = 12 if direct else 2
    pairs = list(combinations(range(r), 2)) if direct else []
    rails = [(next(left), next(left)) for _ in range(r + len(pairs))]
    extra = list(left)
    J = ORs(*js)
    P = ANDs(*ps)
    remainder = list(range(4)) + [i for i in range(start, N) if i not in (u, v)]
    R = ORs(*remainder)
    D = ANDs(*(ORs(*row) for row in rails))
    bad = [ANDs(*row) for row in rails]
    for t, (i, m) in enumerate(pairs, start=r):
        for a, b in product(range(2), repeat=2):
            bad.append(ANDs(rails[i][a], rails[m][b], rails[t][1 ^ a ^ b]))
    C = ORs(*bad)
    if direct:
        fields = rails[:12]
    else:
        flags = [ANDs(*(rails[i][bit(c, i)] for i in range(2))) for c in range(4)]
        fields = []
        for t in range(3):
            for i in range(4):
                out = []
                for b in range(2):
                    words = [flags[c] for c in range(4) if bit(book(c)[t], i) == b]
                    out.append(ORs(*words) if words else ANDs(*rails[0]))
                fields.append(out)
    L = ANDs(D, *(ORs(fields[i][0], i) for i in range(4)))
    U = ORs(C, *(ANDs(fields[i+4][0], i) for i in range(4)))
    z = [ORs(*(ANDs(fields[i+8][b], data[2*i+b]) for b in range(2))) for i in range(4)]

    def core(inputs):
        a, b, c, d = inputs
        t = ORs(a, b)
        r1, r2 = ANDs(t, c), ANDs(t, d)
        return [*inputs, t, r1, r2, ORs(r1, r2)]

    def outer(y):
        return ORs(J, ANDs(P, ORs(ANDs(u, y), ANDs(v, R))))

    a = core([ORs(U, ANDs(L, ANDs(W, t))) for t in z])
    b = core([ORs(U, ANDs(L, ORs(W, t))) for t in z])
    A, B = outer(a[-1]), outer(b[-1])
    pair = rails[8 if direct else 0]
    neg = net.gate(NOT, G)
    consumers = [ANDs(neg, i) for i in pair]
    f = ORs(A, ANDs(B, ORs(*consumers)))
    n_source = len(net.ops)
    plain = core(z)
    positive = outer(ORs(U, ANDs(L, plain[-1])))
    assert sum(op == NOT for op, _, _ in net.ops) == 1
    return locals()


def verify(spec, values, full):
    def at(name):
        return values[spec[name]]
    assert at("A") & at("B") == at("A")
    assert at("f") == at("positive")
    assert at("f") == at("A") | (at("B") & ~at("G"))
    assert at("A") | (at("B") & (values[spec["pair"][0]] | values[spec["pair"][1]])) == at("B")
    u, l, w = at("U"), at("L"), at("W")
    for g, h, plain in zip(spec["a"], spec["b"], spec["plain"]):
        z = values[plain]
        assert values[g] == u | (l & w & z)
        assert values[h] == u | (l & (w | z))
    for name in ("A", "B", "positive"):
        assert at(name) & ~full == 0


def projected(spec, raw, full):
    def at(name):
        return values[spec[name]]
    net = spec["net"]
    values = net.evaluate(raw, full)
    verify(spec, values, full)
    xp = [values[a[1]] for a in spec["fields"][:4]]
    yp = [values[a[1]] for a in spec["fields"][4:8]]
    xb = net.evaluate(xp + raw[4:], full)[spec["b"][-1]]
    if spec["direct"]:
        ya = net.evaluate(yp + raw[4:], full)[spec["a"][-1]]
        # W* is OR of ANDs on the zero rails.
        off = [values[a[0]] for a in spec["fields"][:4]]
        dual = (off[0] & off[1]) | (off[2] & off[3])
        core = ya | (dual & xb)
    else:
        core = xb
    result = at("J") | (at("P") & ((at("u") & (at("U") | (at("L") & core))) |
                                    (at("v") & at("R"))))
    assert result == at("f")
    return values


def base(spec):
    raw = [0] * spec["N"]
    for i in spec["ps"] + [spec["u"]]:
        raw[i] = 1
    return raw


def address(spec, raw, number):
    bits = [bit(number, i) for i in range(spec["r"])]
    bits += [bits[i] ^ bits[j] for i, j in spec["pairs"]]
    for b, rail in zip(bits, spec["rails"], strict=True):
        raw[rail[b]] = 1


def pack(raw, full):
    return [full if x else 0 for x in raw]


def all_words(spec):
    # Exhaustive independent mask, column and table choices in the
    # compressed case. Other inputs vary through the outer tests below.
    full, variables = columns(16)
    raw = pack(base(spec), full)
    varying = list(range(4)) + spec["data"] + [v for rail in spec["rails"] for v in rail]
    for i, t in zip(varying, variables, strict=True):
        raw[i] = t
    vals = projected(spec, raw, full)
    assert vals[spec["L"]] & ~vals[spec["U"]]
    print("encoded independent guard, table and address words", 1 << 16)


def direct_words(spec):
    full, variables = columns(12)
    small = base(spec)
    for c in range(1 << spec["r"]):
        raw = pack(small, full)
        bits = [bit(c, i) for i in range(spec["r"])]
        bits += [bits[i] ^ bits[j] for i, j in spec["pairs"]]
        for rail, b in zip(spec["rails"], bits, strict=True):
            raw[rail[b]] = full
        for i, t in zip([0,1,2,3] + spec["data"], variables, strict=True):
            raw[i] = t
        projected(spec, raw, full)
    print("direct valid address, guard and table words", 1 << 24)
    raw = base(spec)
    address(spec, raw, 0)
    failures = 0
    for pair in spec["rails"]:
        for state in ((0, 0), (1, 1), (0, 1)):
            alt = raw.copy()
            alt[pair[0]], alt[pair[1]] = state
            vals = projected(spec, alt, 1)
            assert vals[spec["C"]] or not vals[spec["D"]]
            failures += 1
    print("single-pair errors", failures)


def traces(spec):
    net = spec["net"]
    seen = [False, False]
    keys = product(range(8), range(16)) if spec["direct"] else ((i, 0) for i in range(4))
    count = 0
    for c, num in keys:
        if spec["direct"]:
            xmask, ymask = block(c)
            cols = num
            key = xmask | (ymask << 4) | (cols << 8)
        else:
            key = c
            xmask, ymask, cols = book(c)
        raw = base(spec)
        address(spec, raw, key)
        for x in range(16):
            for i in range(4):
                raw[spec["data"][2*i+bit(cols, i)]] = bit(x, i)
            ans = int(bool(x & 3) and bool(x & 12))
            for endpoint, mask in enumerate((xmask, ymask)):
                raw[:4] = [bit(mask, i) for i in range(4)]
                values = net.evaluate(raw, 1)
                verify(spec, values, 1)
                assert tuple(values[spec[k]] for k in ("G","A","B","f")) == (
                    (1, ans, 1, ans) if endpoint else (0, 0, ans, ans))
                if ans and not endpoint:
                    active = [values[i] for i in spec["consumers"]]
                    assert sum(active) == 1
                    seen[active.index(1)] = True
                count += 1
    assert all(seen)
    print("ordered test endpoints", count, "decisive consumers", sum(seen))


def essential(spec):
    def test(raw, i):
        raw[i] = 0
        a = projected(spec, raw, 1)[spec["f"]]
        raw[i] = 1
        b = projected(spec, raw, 1)[spec["f"]]
        assert (a, b) == (0, 1)
        found.add(i)

    found = set()
    for i in spec["js"]:
        test([0]*spec["N"], i)
    for i in spec["remainder"]:
        raw = base(spec)
        raw[spec["u"]], raw[spec["v"]] = 0, 1
        test(raw, i)
    raw = base(spec)
    raw[0] = 1
    raw[spec["u"]] = 0
    test(raw.copy(), spec["v"])
    raw[spec["v"]] = 1
    for i in spec["ps"]:
        test(raw.copy(), i)
    raw = base(spec)
    for i in spec["rails"][0]:
        raw[i] = 1
    test(raw, spec["u"])
    assert len(found) == spec["N"]
    print("essential output bits", len(found))


if __name__ == "__main__":
    for direct in (False, True):
        instance = build(direct)
        counts = Counter(op for op, _, _ in instance["net"].ops[:instance["n_source"]])
        print("direct" if direct else "encoded", "source", dict(counts),
              "total", sum(counts.values()))
        (direct_words if direct else all_words)(instance)
        traces(instance)
        essential(instance)
