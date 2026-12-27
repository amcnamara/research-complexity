"""Replay both padded readers and the subset OR circuit on matching tables.

The single work head, markers, address checks, rank halving and specification
come from sb-marginals/reader.py at f430184e6. The simulator alone sees positions.
"""

from itertools import product
from pathlib import Path
import sys

from profiles import padded

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "sb-marginals"))
from reader import Cell, Head, Reject, check_copy, hot, save_pair, seek, spec, thin_region
sys.path.pop(0)


def prepare(table, g, z, ell, active, repeated):
    high = g + z
    start_pad = high + ell + 1 + active
    local = 1 << ell
    tape = [Cell("left")]

    def append_record(x):
        tape.append(Cell("record", flag=repeated))
        tape.extend(Cell("middle", bit) for bit in table[x][high:start_pad])

    for r in range(1 << g):
        tape.append(Cell("region"))
        for j in range(1 << z):
            base = ((r << z) + j) * local
            tape.append(Cell("block"))
            tape.extend(Cell("high", bit) for bit in table[base][:high])
            tape.append(Cell("divider"))
            tape.extend(Cell("pad", bit) for bit in table[base][start_pad:])
            for x in range(base, base + local):
                tape.append(Cell("row"))
                if not repeated:
                    append_record(x)
        if repeated:
            for x in range(local):
                append_record(x)
        tape.append(Cell("end"))
    return tape + [Cell("right")]


# Each loop below scans one cell at a time. The choice of reader is static.
def save_run(h, kind, beta, entry):
    while h.cell.kind == kind:
        beta = save_pair(h, beta)
        if h.cell.saved != (0, 0):
            entry = h.cell.bit
        h.move(1)
    return beta, entry


def reverse_run(h, kind):
    h.move(-1)
    while h.cell.kind == kind:
        check_copy(h)
        h.move(-1)


def control(h, repeated):
    alpha = None
    while h.cell.kind != "right":
        if h.cell.kind == "row":
            alpha = save_pair(h, alpha)
        h.move(1)
    if alpha is None:
        raise Reject
    while h.cell.kind != "row" or h.cell.saved == (0, 0):
        h.move(-1)
    if repeated:
        h.move(-1)
        while h.cell.kind == "row":
            h.cell.flag = True
            h.move(-1)
    else:
        h.move(1)
        h.cell.flag = True
    seek(h, -1, "block")
    h.cell.flag = True
    if repeated:
        thin_region(h)
        seek(h, -1, "block", True)

    h.move(1)
    beta, entry = save_run(h, "high", None, 0)
    seek(h, 1, "record", True)
    h.move(1)
    beta, entry = save_run(h, "middle", beta, entry)
    seek(h, -1, "block", True)
    seek(h, 1, "divider")
    h.move(1)
    beta, entry = save_run(h, "pad", beta, entry)
    if beta is None:
        raise Reject

    seek(h, -1, "left")
    parity = 0
    while h.cell.kind != "right":
        if h.cell.kind == "row":
            parity ^= h.read()
        h.move(1)

    seek(h, -1, "block", True)
    seek(h, 1, "row")
    reverse_run(h, "pad")
    seek(h, 1, "record", True)
    h.move(1)
    while h.cell.kind == "middle":
        h.move(1)
    reverse_run(h, "middle")
    seek(h, -1, "block", True)
    seek(h, 1, "divider")
    reverse_run(h, "high")
    seek(h, 1, "right")
    while h.cell.kind != "left":
        if h.cell.kind == "row":
            check_copy(h)
        h.move(-1)
    return h.at_end() and parity == (alpha ^ beta ^ entry)
# End of finite controls.


def circuit(a, ell, table, words, active):
    """One bit per word on each wire. The gate primitives and field checks
    follow sb-distances/reader.py at 7bc7b7b47. All wires use physical slots.
    """
    m, c = len(table), len(table[0])
    n = 5*m + 4*c
    assert all(len(w) == n for w in words)
    mask = (1 << len(words)) - 1
    raw = [sum(x << k for k, x in enumerate(bits)) for bits in zip(*words)]
    gates = 1  # shared zero

    def gate(x, y=None, *, disjunction=False):
        nonlocal gates
        gates += 1
        if y is None:
            return mask ^ x
        return (x | y) if disjunction else (x & y)

    def xor(x, y):
        return gate(gate(x, y, disjunction=True), gate(gate(x, y)))

    def any_bit(xs):
        v = 0
        for x in xs:
            v = gate(v, x, disjunction=True)
        return v

    def field_bits(xs):
        once = twice = 0
        for x in xs:
            twice = gate(twice, gate(once, x), disjunction=True)
            once = gate(once, x, disjunction=True)
        return (gate(once, gate(twice)), any_bit(xs[1::2]),
                [gate(x, y, disjunction=True) for x, y in zip(xs[::2], xs[1::2])])

    good, sign, rows = field_bits(raw[:2*m])
    valid, other, cols = field_bits(raw[2*m:2*m+2*c])
    good = gate(good, valid)
    for i in range(2*m+2*c):
        good = gate(good, gate(xor(raw[i], raw[n-1-i])))
    parity = xor(sign, other)
    for x in raw[2*m+2*c:3*m+2*c]:
        parity = xor(parity, x)

    level = rows
    blocks = None
    digits = []
    while len(level) > 1:
        if len(digits) == ell:
            blocks = level
        digits.append(any_bit(level[1::2]))
        level = [gate(x, y, disjunction=True) for x, y in zip(level[::2], level[1::2])]
    checks = any_bit(gate(x, y) for x, y in zip(reversed(digits), cols[:a]))
    assert blocks is not None
    padding = cols[a+1+active:]
    assert len(padding) <= len(blocks)
    pads = any_bit(gate(sel, flag) for sel, flag in zip(padding, blocks))
    checks = gate(checks, pads, disjunction=True)
    selectors = cols[a+1:a+1+active]
    groups = []
    for start in range(0, len(selectors), a):
        group = [0]
        for sel in selectors[start:start+a]:
            group += [gate(x, sel, disjunction=True) for x in group]
        groups.append(group)

    def row_bit(row):
        data = row[a+1:a+1+active]
        return any_bit(group[sum(b << i for i, b in enumerate(data[j*a:(j+1)*a]))]
                       for j, group in enumerate(groups))

    bit = any_bit(gate(sel, row_bit(row)) for sel, row in zip(rows, table))
    entry = gate(checks, bit, disjunction=True)
    answer = gate(good, gate(xor(parity, entry)))
    assert [(answer >> i) & 1 for i in range(len(words))] == [spec(w, table) for w in words]
    return gates


def test(repeated):
    # Two regions, two blocks in each. The 8 active selectors split 6+2.
    g, z, ell, active = 1, 1, 4, 8
    a = g + z + ell
    table = padded(3, (0, 0, 0, 0) if repeated else (0, 1, 1, 0))
    m, c = len(table), len(table[0])
    tape = prepare(table, g, z, ell, active, repeated)
    region = (len(tape) - 2) // (1 << g)
    calls = maximum = 0
    batch = []

    def run(word):
        nonlocal calls, maximum
        h = Head(tape, word)
        try:
            actual = control(h, repeated)
        except Reject:
            actual = False
        assert actual == spec(word, table), word
        assert h.moves <= 14 * len(tape) + (2 * ell * region if repeated else 0)
        if len(word) == 5*m + 4*c:
            batch.append(word)
        calls += 1
        maximum = max(maximum, h.moves)
        return actual

    for r, s in product(range(2 * m), range(2 * c)):
        prefix = hot(2 * m, r) + hot(2 * c, s)
        tail = tuple((r + s + v) % 2 for v in range(m - 1))
        pair = [prefix + (p,) + tail + prefix[::-1] for p in range(2)]
        assert sum(map(run, pair)) == 1

    good = next(word for word in pair if spec(word, table))
    for i in range(len(good)):
        assert not run(good[:i])
        assert not run(good[:i] + (1 - good[i],) + good[i+1:])
    for extra in ((0,), (1,), good):
        assert not run(good + extra)
    # Corrupt the addresses together with their copies.
    for length, before, after in ((2*m, (), prefix[2*m:]), (2*c, prefix[:2*m], ())):
        for invalid in ((0,) * length, (1, 1) + (0,) * (length - 2),
                        (1,) + (0,) * (length - 2) + (1,)):
            bad = before + invalid + after
            assert not run(bad + (0,) * m + bad[::-1])
    gates = circuit(a, ell, table, batch, active)
    print(f"repeated={repeated} m={m} c={c}: {calls} reader tests, "
          f"{len(tape)} cells, max {maximum} moves, {len(batch)} circuit tests, {gates} gates")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    test(True)
    test(False)
