"""A single three-tape rejecting table and prescribed parity streams.

Run from this checkout. This uses CLOCK's actual framing and row conventions.
"""
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

clock = Path(__file__).resolve().parents[1]/"l2-clock"
assert sha256((clock/"controls.py").read_bytes()).hexdigest() == (
    "aeb535fd418d9474e88a4add61566c684915578e7a85ec9ebd9c67746d272d8c")
sys.path.insert(0, str(clock))
from controls import fields, pack, parse, check_trace

START, FIRST, WRITE, BACK, READ, HALT = range(6)
BLANK, ZERO, ONE, STOP = range(4)
LEFT, STAY, RIGHT = range(3)
empty = (BLANK,)*3
delims = (STOP,)*3


def put(bits):
    """Bits are zero, one, or None for an omitted colour."""
    return tuple((BLANK, BLANK, STAY) if b is None else (BLANK, ZERO+b, RIGHT)
                 for b in bits)


def consume(old, use):
    return tuple((v, BLANK, RIGHT) if a else (v, v, STAY)
                 for v, a in zip(old, use))


def rows(parity=1):
    yield START, FIRST, ((BLANK, STOP, RIGHT),)*3
    for bits in product((0, 1), (0, 1, None), (0, 1, None)):
        for src in (FIRST, WRITE):
            if sum(b for b in bits if b is not None) % 2 == (parity if src == FIRST else 0):
                for dest in (WRITE, BACK):
                    yield src, dest, put(bits)
    for scanned in product(range(4), repeat=3):
        if scanned == delims:
            yield BACK, READ, ((STOP, STOP, RIGHT),)*3
        else:
            yield BACK, BACK, tuple((v, v, STAY if v == STOP else LEFT)
                                    for v in scanned)
    for scanned in product((ZERO, ONE), (BLANK, ZERO, ONE), (BLANK, ZERO, ONE)):
        for use in product((True,), (False, True), (False, True)):
            chosen = [v for v, a in zip(scanned, use) if a]
            if BLANK not in chosen and chosen.count(ONE) % 2 == 0:
                yield READ, READ, consume(scanned, use)
    yield READ, HALT, ((BLANK, BLANK, STAY),)*3


def encode(parity=1):
    table = list(rows(parity))
    return fields(6, 3, 4, len(table)) + "".join(
        fields(src, dest, *(v for op in ops for v in op)) for src, dest, ops in table)


def edges(q):
    for u in range(q*q):
        yield u, u, 0
        if u % q != q-1:
            yield u, u+1, 1
        if u+q < q*q:
            yield u, u+q, 2


def slots(q, width):
    out = []
    for side in (0, 1):
        stars = [[None]*3 for _ in range(q*q)]
        for label, e in enumerate(edges(q)):
            stars[e[side]][e[2]] = label
        stream = []
        for star in stars:
            stream.append(tuple(star))
            stream.extend([tuple(-1 if z is not None else None for z in star)]*(width-1))
        out.append(stream)
    return out


def prescribed(q, width, assignment):
    """Produce the intended transitions. Allow parity failures in this list."""
    write, read = slots(q, width)
    n = len(write)
    left = [[], [], []]
    yield START, FIRST, ((BLANK, STOP, RIGHT),)*3
    for i, codes in enumerate(write):
        bits = tuple(None if z is None else 0 if z == -1 else (assignment >> z) & 1
                     for z in codes)
        for tape, bit in zip(left, bits):
            if bit is not None:
                tape.append(ZERO+bit)
        yield FIRST if not i else WRITE, BACK if i == n-1 else WRITE, put(bits)
    heads = [len(tape)+1 for tape in left]
    tapes = [[STOP]+tape+[BLANK] for tape in left]
    for _ in range(n+1):
        scanned = [t[h] for t, h in zip(tapes, heads)]
        yield BACK, BACK, tuple((v, v, STAY if v == STOP else LEFT) for v in scanned)
        heads = [max(0, h-1) for h in heads]
    assert not any(heads)
    yield BACK, READ, ((STOP, STOP, RIGHT),)*3
    heads = [1]*3
    for codes in read:
        scanned = [t[h] for t, h in zip(tapes, heads)]
        use = [z is not None for z in codes]
        yield READ, READ, consume(scanned, use)
        for tape_index, z in enumerate(codes):
            if z is not None:
                bit = 0 if z == -1 else (assignment >> z) & 1
                assert scanned[tape_index] == ZERO+bit
                tapes[tape_index][heads[tape_index]] = BLANK
                heads[tape_index] += 1
    assert all(t[h] == BLANK and not any(t[1:]) for t, h in zip(tapes, heads))
    yield READ, HALT, ((BLANK, BLANK, STAY),)*3


def check():
    table = list(rows())
    encoded = encode()
    machine, word, a = parse(pack(encoded, "", 8))
    assert machine == (6, 3, [(u, v, list(x)) for u, v, x in table]) and not word and a == 8
    assert len(table) == len(set(table))
    print("rows", len(table), "description bits", len(encoded),
          "frame length before suffix", 2*len(encoded)+2)
    # Apply all indexed moves of the even-first control in the real parser.
    good = list(rows(0))
    trace = list(prescribed(3, 5, 0))
    assert check_trace(pack(encode(0), "", 8), [good.index(row) for row in trace])
    assert check_trace(pack(fields(1, 1, 3, 0), "", 0), [])
    assert not check_trace(pack(fields(2, 1, 3, 0), "", 0), [])
    # Transitions not present in the actual table must coincide exactly with
    # the violated equations, never with a boundary, blank, or padding step.
    allowed = set(table)
    count = 0
    for q, width in ((1, 1), (2, 1), (2, 4), (2, 7)):
        es = list(edges(q))
        n = q*q*width
        write, read = slots(q, width)
        for tape in range(3):
            seq = [[z[tape] for z in side if z[tape] is not None] for side in (write, read)]
            assert seq[0] == seq[1]
            assert all((z == -1) == (i % width != 0) for i, z in enumerate(seq[0]))
        for assignment in range(1 << len(es)):
            path = list(prescribed(q, width, assignment))
            assert len(path) == 3*n+4
            bad = [i for i, row in enumerate(path) if row not in allowed]
            expect = []
            for side, start in ((0, 1), (1, 2*n+3)):
                for u in range(q*q):
                    parity = sum((assignment >> i) & 1 for i, e in enumerate(es)
                                 if e[side] == u) % 2
                    if parity != int(side == u == 0):
                        expect.append(start+width*u)
            assert bad == expect and len(bad) % 2 == 1
            count += 1
    print("prescribed traces", count, "even-first and initial controls passed")


if __name__ == "__main__":
    check()
