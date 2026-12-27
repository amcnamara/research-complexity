"""A column-first reader. Only the harness and preparation see array indices."""

from collections import Counter
from copy import copy
from itertools import product
from pathlib import Path
import sys

tickets = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(tickets / "sb-live-copy"))
from motion import Cell, Head, Reject, counter, decrement
sys.path.insert(0, str(tickets / "sb-closure"))
from padded import circuit, hot, padded, spec
from profiles import column, histogram


def layout(a, c, active):
    m = 1 << a
    n = 5*m + 4*c
    columns = [*range(a+1), *range(a+1+active, c), *range(a+1, a+1+active)]
    indices = [m+j for j in columns] + list(reversed(range(m)))
    order = [i for j in indices for t in (2*j, 2*j+1) for i in (t, n-1-t)]
    order.extend(range(2*(m+c), 2*(m+c)+m))
    assert sorted(order) == list(range(n))
    return order


def prepare(table, a, high, active):
    m, c = 1 << a, len(table[0])
    tape = counter(a+1, m)
    start = len(tape)
    tape.append(Cell("front"))
    patterns = []
    for j in range(a):
        patterns.append([int(i == a-1-j) or 2 for i in range(a)])
    patterns.append(None)  # The constant zero
    for pad in range(c-a-1-active):
        patterns.append([2]*(a-high) + [(pad >> i) & 1 for i in range(high)])
    for pattern in patterns:
        tape.append(Cell("name", bit=int(pattern is None)))
        if pattern is not None:
            tape.extend(Cell("test", b) for b in pattern)  # 2 is a wildcard
    tape.extend(Cell("stub") for _ in range(active))
    tape.extend(counter(a, m-1))
    limit = len(tape)
    tape.append(Cell("remote"))
    for j in range(a+1, a+1+active):
        tape.append(Cell("vector"))
        tape.extend(Cell("data", row[j]) for row in reversed(table))
    tape.append(Cell("end"))
    return tape, start, limit


# Fixed control. All seeks are by unit moves to marked cells.
def seek(h, direction, kind):
    while h.cell.kind != kind:
        h.step(direction)


def bit(h):
    b = next(h.stream, None)
    if b is None:
        raise Reject
    return b


def pair(h, previous):
    hit = None
    for sign in (0, 1):
        b = bit(h)
        if b != bit(h) or b and (hit is not None or previous is not None):
            raise Reject
        if b:
            hit = sign
    return hit


def local_value(h):
    # At the row hit the descending counter holds the binary address.
    seek(h, -1, "name")
    while not h.cell.used:
        h.step(-1)
        seek(h, -1, "name")
    if h.cell.bit:
        seek(h, 1, "base")
        return 0
    match = 1
    while True:
        seek(h, 1, "base")
        h.step(1)
        while h.cell.kind == "bit" and h.cell.used:
            h.step(1)
        if h.cell.kind == "remote":
            seek(h, -1, "base")
            return match
        b = h.cell.bit
        h.cell.used = True
        seek(h, -1, "name")
        while not h.cell.used:
            h.step(-1)
            seek(h, -1, "name")
        h.step(1)
        while h.cell.used:
            h.step(1)
        assert h.cell.kind == "test"
        if h.cell.bit != 2 and b != h.cell.bit:
            match = 0
        h.cell.used = True


def run(h):
    beta = alpha = None
    h.step(1)
    while h.cell.kind == "name":
        b = pair(h, beta)
        if b is not None:
            beta = b
            h.cell.used = True
        h.step(1)
        while h.cell.kind == "test":
            h.step(1)
    if beta is not None:
        while h.cell.kind == "stub":
            pair(h, beta)  # rejects every further hit
            h.step(1)
        while True:
            b = pair(h, alpha)
            if b is not None:
                alpha = b
                entry = local_value(h)
            if h.cell.top:
                break
            decrement(h)
    else:
        seek(h, 1, "remote")
        h.step(1)
        while h.cell.kind == "vector":
            b = pair(h, beta)
            if b is not None:
                beta = b
                h.cell.used = True
            h.step(1)
            while h.cell.kind == "data":
                h.step(1)
        if beta is None:
            raise Reject
        while not (h.cell.kind == "vector" and h.cell.used):
            h.step(-1)
        h.step(1)
        while h.cell.kind == "data":
            b = pair(h, alpha)
            if b is not None:
                alpha, entry = b, h.cell.bit
            h.step(1)
    if alpha is None:
        raise Reject
    seek(h, -1, "front")
    seek(h, -1, "base")
    parity = 0
    while not h.cell.top:
        parity ^= bit(h)
        decrement(h)
    return h.end() and parity == (entry ^ alpha ^ beta)


# External harness. The movement monitor is inherited from sb-live-copy.
def verify(table):
    a, high, active = 7, 2, 3
    m, c = len(table), len(table[0])
    n = 5*m + 4*c
    order = layout(a, c, active)
    tape, start, limit = prepare(table, a, high, active)
    local_radius = max(start, limit-start)
    counts, maxima, samples, batch = Counter(), Counter(), {}, []

    def check(raw, expected, kind=None):
        h = Head([copy(cell) for cell in tape], start, raw)
        try:
            result = run(h)
        except Reject:
            result = False
        assert result == expected
        counts["calls"] += 1
        radius = max(start-h.low, h.high-start)
        if expected and kind:
            counts[kind] += 1
            maxima[kind] = max(maxima[kind], h.moves)
            assert (radius > local_radius) == (kind == "active")
            samples.setdefault(kind, raw)

    def logical(word, kind=None):
        batch.append(word)
        raw = tuple(word[i] for i in order)
        expected = spec(word, table)
        check(raw, expected, kind)
        return expected

    for i, j in product(range(2*m), range(2*c)):
        head = hot(2*m, i) + hot(2*c, j)
        tail = tuple((i+j+q) % 2 for q in range(m-1))
        kind = "active" if a+1 <= j//2 < a+1+active else "local"
        assert sum(logical(head+(b,)+tail+head[::-1], kind) for b in (0, 1)) == 1
    for raw in samples.values():
        for j in range(n):
            check(raw[:j], False)
            check(raw[:j]+(1-raw[j],)+raw[j+1:], False)
        for suffix in ((0,), (1,), raw):
            check(raw+suffix, False)
    for bad in (2*m, 2*c):
        for invalid in ((0,)*bad, (1, 1)+(0,)*(bad-2), (1,)+(0,)*(bad-2)+(1,)):
            front = invalid + hot(2*c, 0) if bad == 2*m else hot(2*m, 0)+invalid
            assert not logical(front+(0,)*m+front[::-1])
    gates = circuit(a, a-high, table, batch, active)
    print("calls and positive tests", dict(counts), "max positive moves", dict(maxima))
    print("local radius, cells, circuit tests, gates", local_radius, len(tape), len(batch), gates)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    tables = [padded(4, pattern, active=3) for pattern in ((0,)*4, (0, 1, 1, 0))]
    assert tables[0] != tables[1]
    profiles = set()
    for table in tables:
        m, c = len(table), len(table[0])
        cols = tuple(column(m, lambda x: table[x][j]) for j in range(c))
        signed = tuple(v | ((v ^ ((1 << m)-1)) << m) for v in cols)
        profiles.add((tuple(histogram(cols, m, 3)), tuple(histogram(signed, 2*m, 3))))
        verify(table)
    assert len(profiles) == 1
    print("matched patterns per version", len(next(iter(profiles))[0]))
