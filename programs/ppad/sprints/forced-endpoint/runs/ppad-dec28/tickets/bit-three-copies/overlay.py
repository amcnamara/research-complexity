"""Print and exercise the records that contain literals and change reads.
The fixed ordinary circuit is represented at this interface by its slot
outputs. This checks the overlay, not a build of all ordinary slots.
"""
from collections import Counter
from itertools import product

from banks_check import EMPTY, GATES, S, addresses, circuit, dup, prefixes

K = 3
W = 11
assert S == 1 << K
BANKS = range(3)
TAPS = list(product(GATES, range(2)))
TIMES = range(-2, 4)


def label(b, i):
    return 1-i if b == 0 else i


def index(d, key):
    if key not in d:
        d[key] = len(d)
    return d[key]


def layout(names, rows):
    # Record order is (direction, receiving position, two names, table).
    # Bit 2*x+y in an integer table gives the value on x,y.
    wires, records = {}, {}
    for b, i in product(BANKS, range(S)):
        assert index(wires, ("q", b, i)) == S*b+i

    def put(sign, dst, x, y, truth):
        key = sign, index(wires, dst)
        assert key not in records
        records[key] = (index(wires, x), index(wires, y), truth)

    for j, v in product(GATES, range(4)):
        name = ("truth", j, v)
        put(1, name, "pad0", "pad1", rows[j][v])
        put(-1, name, name, "tag", 4)
    for b in BANKS:
        fwd = -1 if b == 0 else 1
        for kind, positions in (("q", range(S)), ("mask", GATES)):
            for i in positions:
                key = (kind, b, i)
                for sign, t in [(fwd, -1), (-fwd, 0)]:
                    delta = ("difference", kind, b, i, label(b, t))
                    put(sign, key, key, delta, 6)
        for j, p in TAPS:
            slot = b, j, p
            r, l, h, nxt, prev, fix = [(k, slot) for k in range(6)]
            put(fwd, r, ("q", b, names[j][p]), ("mask", b, j), 8)
            put(fwd, l, r, nxt, 1)
            put(fwd, h, r, nxt, 4)
            put(-fwd, r, h, fix, 14)
            put(-fwd, l, r, prev, 1)
            put(-fwd, h, r, prev, 4)
            for dst, signal, start in [(nxt, "u", -1), (prev, "u", 1), (fix, "c", 0)]:
                for step in (-1, 1):
                    pair = [(signal, slot, label(b, t-step)) for t in (start, start+1)]
                    put(fwd*step, dst, *pair, 14)
    assert len(wires) <= 1 << W
    assert all((-sign, i) in records for sign, i in records)
    return wires, records


def printed(names, rows):
    wires, records = layout(names, rows)
    # Allocate the interface before looking at the supplied names.
    out = 0
    for key in sorted(records):
        a, b, truth = records[key]
        out = (out << (2*W+4)) | (a << (W+4)) | (b << 4) | truth
    return wires, out


def count_slots():
    names, rows = [[0, 0] for _ in range(S)], [[0]*4 for _ in range(S)]
    wires, base = printed(names, rows)
    seen = 0
    counts = Counter()
    # No ordering, path or promise restriction during the occurrence test.
    for j in GATES:
        for vector, positions, width, copies in [(names, 2, K, 3), (rows, 4, 1, 1)]:
            for p, bit in product(range(positions), range(width)):
                vector[j][p] = 1 << bit
                same, word = printed(names, rows)
                vector[j][p] = 0
                delta = word ^ base
                assert same == wires and delta.bit_count() == copies and not seen & delta
                seen |= delta
                counts[copies] += 1
    assert counts == {1: 24, 3: 36}
    print("input positions by number of printed copies", dict(counts),
          "literal slots", seen.bit_count())


def frame(wires, names, rows, first, last, time):
    host = [0]*len(wires)

    def assign(key, bit):
        if key in wires:
            host[wires[key]] = int(bit)

    for j, v in product(GATES, range(4)):
        assign(("truth", j, v), rows[j][v])
    for b in BANKS:
        t = label(b, time)  # involution from chronological to read index
        x, y = (last[b], first[b]) if b == 0 else (first[b], last[b])
        tape = x if t < 0 else y
        data = x if t <= 0 else y
        for i in range(S):
            assign(("q", b, i), tape[0][i])
            assign(("difference", "q", b, i, time), x[0][i] ^ y[0][i])
        for j in GATES:
            assign(("mask", b, j), j in tape[2])
            assign(("difference", "mask", b, j, time), (j in x[2]) != (j in y[2]))
        for j, p in TAPS:
            slot = b, j, p
            u = int((j in x[2]) != (j in y[2]))
            c = u & int(j in x[2]) & x[1][j][p]
            if time in TIMES:
                assign(("u", slot, time), u)
                assign(("c", slot, time), c)
            raw = data[0][names[j][p]] & int(j in data[2])
            mark = u and t in (0, 1)
            code = (raw, not raw and not mark, raw and not mark,
                    u and t in (-1, 0), u and t in (1, 2), c and t in (0, 1))
            for k, value in enumerate(code):
                assign((k, slot), value)
    return host


def examples(pref):
    fixed = [p[-1] for p in pref]
    for i in range(4):
        # Expand both forward banks and contract the backward one.
        for a, b in zip(pref[i], pref[i][1:]):
            yield (EMPTY, a, EMPTY), (EMPTY, b, EMPTY)
            yield (fixed[0], fixed[1], a), (fixed[0], fixed[1], b)
            yield (b, fixed[0], fixed[1]), (a, fixed[0], fixed[1])
    for a, b in product(fixed, repeat=2):
        seq = [(EMPTY, a, b), (dup(a), a, b), (a, dup(a), b),
               (a, EMPTY, b), (a, dup(b), b), (a, b, dup(b)), (a, b, EMPTY)]
        yield from zip(seq, seq[1:])


def test_overlay():
    steps = evaluations = 0
    for swap in [False, True]:
        names = addresses(swap)
        rows = circuit((1, 2, 3, 0), (0, 0, 1, 2), names)
        pref = [prefixes(x, names, rows) for x in range(4)]
        wires, records = layout(names, rows)
        for x, y in examples(pref):
            states = [frame(wires, names, rows, x, y, i) for i in range(-4, 6)]
            for a, b in zip(states, states[1:]):
                for (sign, j), (left, right, code) in records.items():
                    src, dst = (a, b) if sign == 1 else (b, a)
                    assert (code >> (2*src[left]+src[right])) & 1 == dst[j]
                steps += 1
                evaluations += len(records)
    print(steps, "paired steps", evaluations, "individual record outputs")


if __name__ == "__main__":
    count_slots()
    test_overlay()
