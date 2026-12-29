"""Finite audit of the joint gate list. Only widths p=1,2 and k=1."""
from dataclasses import dataclass
from functools import lru_cache, reduce
from itertools import combinations, product
from operator import or_

AND, OR, XOR, NOT, CUT = 1, 7, 6, 12, 2  # bits in 00,01,10,11 order
BITS = range(2)


def width(p):
    return (p + 2) * (p + 3) + 3


def guard(p, j):
    return (1 << (p + 1)) | (2 << j)


def probe(p, y, z):
    return (2 << (p + 1)) | (2 * y) | z


def singleton(p, t, block):
    return block << (t * (p + 3) + 3)


def special(i):
    return 4 + 2 * i


def invalid(p):
    data = [0] + [singleton(p, t, guard(p, j))
                  for t in range(p + 2) for j in range(p)]
    return [0] + [x + special(i) + b for x in data for i in BITS for b in BITS]


@dataclass
class Frame:
    n: int
    gates: list
    outputs: list
    select: list
    columns: list
    masked: list


def build(p, matrices, distributed=False):
    """S,P,verification. Every entry is a physical two-input truth table."""
    assert p in (1, 2)
    n = width(p)
    zero, one = n, n + 1
    gates = []

    def op(kind, left, right=zero):
        gates.append((kind, left, right))
        return n + 1 + len(gates)

    def join(kind, wires):
        return reduce(lambda x, y: op(kind, x, y), wires)

    def eq(bits, constant):
        return join(AND, [x if (constant >> j) & 1 else op(NOT, x)
                          for j, x in enumerate(reversed(bits))])

    x = list(range(n - 3))
    r, a, b = n - 3, n - 2, n - 1
    active, nonguard = [], []
    terms = [[[] for _ in BITS] for _ in range(p)]
    for start in range(0, n - 3, p + 3):
        block = x[start:start + p + 3]
        active.append(join(OR, block))
        guards = [eq(block, guard(p, j)) for j in range(p)]
        any_guard = join(OR, guards)
        nonguard.append(op(CUT, active[-1], any_guard))
        candidates = []
        for y, z in product(range(1 << p), BITS):
            pos = 2 * y + z
            reject = [one if ((matrices[i] >> pos) & 1) == 0 else zero for i in BITS]
            fails = op(OR, op(CUT, reject[0], a), op(AND, reject[1], a))
            candidates.append(op(AND, eq(block, probe(p, y, z)), fails))
        counter = join(OR, candidates)
        rest = op(CUT, nonguard[-1], counter)
        for j, v in product(range(p), BITS):
            yj = block[-2 - j]
            differs = op(NOT, yj) if v else yj
            terms[j][v].append(op(OR, op(OR, guards[j], rest), op(AND, counter, differs)))
    columns = [[join(OR, terms[j][v]) for v in BITS] for j in range(p)]
    vector = sum(columns, []) + [zero] * (len(x) - 2 * p)
    d = join(OR, nonguard + [op(AND, h, t) for h, t in combinations(active, 2)])

    def predecessor(low):
        nb = op(NOT, low)
        controls = [op(AND, op(CUT, r, a), nb), op(AND, op(AND, r, a), nb)]
        mask = []
        if distributed:
            mask = [op(CUT, u, d) for u in controls]
            m = op(OR, *mask)
        else:
            m = op(CUT, op(OR, *controls), d)
        q = op(CUT, nb, m)
        data = [op(OR, op(AND, q, val), op(CUT, raw, q))
                for raw, val in zip(x, vector)]
        return data + [r, a, m], controls, mask

    # The distributed version spends two additional gates on m.
    # Equalize the counts using two buffered copies in the original.
    copy_r = r if distributed else op(AND, r, op(AND, r, r))
    succ = x + [copy_r, a, op(NOT, b)]
    pred, select, masked = predecessor(b)
    ps, _, _ = predecessor(succ[-1])
    sp = pred[:-1] + [op(NOT, pred[-1])]

    def diff(vec):
        return join(OR, [op(XOR, w, v) for w, v in enumerate(vec)])

    nonzero = join(OR, [r, a, b] + x)
    valid = op(OR, diff(ps), op(AND, nonzero, diff(sp)))
    return Frame(n, gates, succ + pred + [valid], select, columns, masked)


def extension(frame, i, y, extra=False, distributed=False):
    last = (frame.masked if distributed else frame.select)[i]
    out = []

    def step(wire):
        nonlocal last
        out.append((CUT, last, wire))
        last = frame.n + 1 + len(frame.gates) + len(out)

    for j, pair in enumerate(frame.columns):
        step(pair[(y >> j) & 1])
    if extra:
        step(frame.outputs[-1])
    return out, last


def execute(initial, gates, ones):
    values = list(initial)
    for code, a, b in gates:
        x, y = values[a], values[b]
        if code == AND:
            w = x & y
        elif code == OR:
            w = x | y
        elif code == XOR:
            w = x ^ y
        elif code == NOT:
            w = ones ^ x
        else:
            assert code == CUT
            w = x & ~y
        values.append(w)
    return values


def integer(a):
    payload = f"{a + 1:b}"
    return "1" * len(payload) + "0" + payload


def readout(frame, extra, output, names):
    """Two optional printed tests with one shared evaluation per word."""
    n, g = frame.n, len(frame.gates)
    offset = n + 2 + g + len(extra)
    more, lookup = [], []
    for word in [1] + names:
        refs = [n + ((word >> j) & 1) for j in reversed(range(n))] + [n, n + 1]
        for code, x, y in frame.gates + extra:
            more.append((code, refs[x], refs[y]))
            refs.append(offset + len(more) - 1)
        lookup.append(refs[output])

    def put(code, x, y):
        more.append((code, x, y))
        return offset + len(more) - 1

    delta = {w: put(XOR, ref, lookup[0]) for w, ref in zip(names, lookup[1:])}
    tests = []
    for i in BITS:
        v = delta[special(i)]
        for w in names:
            if w != special(i):
                v = put(CUT, v, delta[w])
        tests.append(put(XOR, v, lookup[0]))
    return more, tests


def roundtrip(frame, extra, output, names=None):
    """Serialize the precise fixed-width records in (3) or (4) and parse again."""
    n, g, s = frame.n, len(frame.gates), len(extra)
    fields = [n, g, s]
    more, tests = [], []
    if names is not None:
        fields.append(len(names))
        more, tests = readout(frame, extra, output, names)
        assert len(more) == (len(names) + 1) * (g + s) + 3 * len(names)
    total = g + s + len(more)
    bits = (n + 1 + total).bit_length()

    def ref(wire):
        return f"{wire:0{bits}b}"

    def code(gs):
        return "".join(f"{op:04b}" + ref(x) + ref(y) for op, x, y in gs)

    data = ("".join(map(integer, fields)) + code(frame.gates)
            + "".join(map(ref, frame.outputs)) + code(extra) + ref(output)
            + code(more) + "".join(map(ref, tests)))
    expected = (sum(1 + 2 * (v + 1).bit_length() for v in fields)
                + total * (4 + 2 * bits) + (2 * n + 2 + len(tests)) * bits)
    assert len(data) == expected
    pos = 0

    def get(length):
        nonlocal pos
        pos += length
        return int(data[pos - length:pos], 2)

    for v in fields:
        count = data.index("0", pos) - pos
        pos += count + 1
        assert get(count) == v + 1
    prev = n + 2
    parsed = []
    for gates, outputs in [(frame.gates, frame.outputs), (extra, [output]), (more, tests)]:
        for expected_gate in gates:
            op, x, y = get(4), get(bits), get(bits)
            assert max(x, y) < prev and (op, x, y) == expected_gate
            prev += 1
            parsed.append((op, x, y))
        assert all(get(bits) == w and w < prev for w in outputs)
    assert pos == expected
    if tests:
        state = execute([0] * (n + 1) + [1], parsed, 1)
        assert [state[t] for t in tests] == [int(i == 0) for i in BITS]
    return expected

@lru_cache(None)
def sample(p):
    if p == 1:
        words = list(range(1 << width(p)))
    else:
        # Every designated comparison, across both sides, low-bit settings,
        # guard positions, rows and universal bits. Also retain 0 and e.
        data = [singleton(p, t, probe(p, y, z)) for t in range(p + 2)
                for y in range(1 << p) for z in BITS]
        words = sorted(set(invalid(p) + [1] + [x + special(i) + b
                                               for x in data for i in BITS for b in BITS]))
    positions = {x: j for j, x in enumerate(words)}
    ones = (1 << len(words)) - 1
    inputs = [int("".join(str((w >> j) & 1) for w in reversed(words)), 2)
              for j in reversed(range(width(p)))]
    good = ones ^ sum(1 << positions[w] for w in invalid(p))
    return positions, ones, inputs + [0, ones], good


def finite_comparisons(p, wires, i, positions, ones):
    # Inspect the numerical values of EVERY wire. The sets distinguishing
    # low and the p selected guard words must be pairwise disjoint, which
    # is checked here without using the graph builder's signal labels.
    # A cover of size p+1 then has exactly one mask from each set.
    start = special(i)
    center = positions[start]
    masks = {v ^ (ones if (v >> center) & 1 else 0) for v in wires}
    target = ones ^ (1 << center)
    required = [start + 1] + [start + singleton(p, j, guard(p, j)) for j in range(p)]
    groups = [{mask for mask in masks if (mask >> positions[x]) & 1} for x in required]
    assert all(groups) and all(a.isdisjoint(b) for a, b in combinations(groups, 2))
    return any(reduce(or_, group) == target for group in product(*groups))


def explicit_endpoints(frame, prefix):
    """Independent composition from the two actual output vectors for p=1."""
    n = frame.n
    size = 1 << n
    assert n == 15
    bit_rows = [prefix[j].to_bytes(size // 8, "little") for j in frame.outputs]

    def decode(rows, index):
        v = 0
        for row in rows:
            v = v * 2 + ((row[index // 8] >> (index % 8)) & 1)
        return v

    succ = [decode(bit_rows[:n], i) for i in range(size)]
    pred = [decode(bit_rows[n:2*n], i) for i in range(size)]
    assert pred[0] == 0 and succ[0] == 1
    bad = {x for x in range(size) if pred[succ[x]] == x and (x == 0 or succ[pred[x]] == x)}
    assert bad == set(invalid(1))


def check_width(p):
    positions, ones, inputs, valid = sample(p)
    matrices = range(1 << (2 << p))
    pairs = product(matrices, repeat=2) if p == 1 else ((m, 255 - m) for m in matrices)
    goals, disjoint, total, successes = 0, 0, 0, 0
    for pair in pairs:
        f = build(p, pair)
        values = execute(inputs, f.gates, ones)
        assert values[f.outputs[-1]] == valid
        if p == 1 and pair in [(0, 0), (12, 3), (7, 11), (15, 15)]:
            explicit_endpoints(f, values)
        alt = build(p, pair, distributed=True)
        assert len(f.gates) == len(alt.gates)
        new = execute(inputs, alt.gates, ones)
        assert [new[j] for j in alt.outputs] == [values[j] for j in f.outputs]
        active = []
        for i in BITS:
            target = 1 << positions[special(i)]
            passed = False
            for y in range(1 << p):
                extra, out = extension(f, i, y)
                actual = execute(values, extra, ones)[out]
                row = (pair[i] >> (2 * y)) & 3 == 3
                assert row == (actual == target)
                assert (actual & (ones ^ valid)) == target
                assert len(extra) == p
                if row:
                    passed = True
                    successes += 1
                # Extra gate, or changed graph print with same functions.
                ext, o = extension(f, i, y, extra=True)
                assert len(ext) == p + 1 and execute(values, ext, ones)[o] == target
                ext, o = extension(alt, i, y, distributed=True)
                assert len(ext) == p and execute(new, ext, ones)[o] == target
            assert finite_comparisons(p, values, i, positions, ones) == passed
            goals += 1
            active.append(passed)
        disjoint += not all(active)
        total += 1
    print("p", p, "names per print", len(positions), "matrix pairs", total,
          "disjoint", disjoint, "tap comparisons", goals, "passing rows", successes)


def lengths(p):
    f = build(p, (0, 0))
    suffix, ref = extension(f, 0, 0)
    longer, ref2 = extension(f, 0, 0, extra=True)
    plain = roundtrip(f, suffix, ref)
    large = roundtrip(f, longer, ref2)
    printed = roundtrip(f, longer, ref2, invalid(p))
    assert plain < large < printed
    print("width", f.n, "prefix gates", len(f.gates), "bits for p and p+1", plain, large,
          "including p+1 readout", printed)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for bound in (1, 2):
        lengths(bound)
        check_width(bound)
