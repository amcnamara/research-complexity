"""Bounded genuine blank-start preparations after the fixed guess.

Exercise the literal padded work tape, the competing windows and the framing.
No graph search. The exponentially long unary conversion is not simulated.
"""

from dataclasses import dataclass


def unary(i):
    return "1" * i + "0"


def frame(bits):
    return unary(len(bits)) + bits


def read_field(data, start):
    delimiter = data.index("0", start)
    return delimiter - start, delimiter + 1


def read_frame(data, start):
    size, offset = read_field(data, start)
    assert offset + size <= len(data)
    return data[offset:offset+size], offset+size


def make_numeral(q, r):
    e = "".join(map(unary, (q, 1, 3, 0)))
    x = ("0" * (2*r) + "1") * r
    return "1" + frame(e) + frame(x)


def parse(numeral):
    assert numeral[0] == "1"
    table, j = read_frame(numeral, 1)
    x, end = read_frame(numeral, j)
    assert end == len(numeral)
    fields, j = [], 0
    for _ in range(4):
        t, j = read_field(table, j)
        fields.append(t)
    assert j == len(table) and fields[1:] == [1, 3, 0]
    assert fields[0] in (1, 2)
    return fields[0], x


@dataclass
class ReturnStats:
    writes: int = 0
    reads: int = 0
    changes: int = 0


# Fixed byte tracks. Origin, end delimiter and unallocated blank are distinct.
ORIGIN, END, EMPTY = 32, 33, 34
HEADER, FIELD, LAST, TAPE = 2, 4, 8, 16


def scan(numeral, r, multiples):
    q, x = parse(numeral)
    width = len(numeral)  # ell + 1
    stride = 1 + width
    slots = width - 1 + 1 + 2
    assert len(x) == r*(2*r+1)
    stats = ReturnStats()
    work = bytearray([ORIGIN])

    def write(letter):
        stats.changes += int(letter != work[-1])
        work.append(letter)
        stats.writes += 1

    for t in range(slots):
        write(HEADER + (TAPE if t == 0 else 0) + int(t == 0))
        symbol = 1 + int(x[t]) if t < len(x) else 0
        for i in range(width):
            write(int(i < symbol) | (FIELD if i == 0 else 0)
                  | (LAST if i == width-1 else 0))
    write(END)
    # At any partial write the edge into the blank suffix adds at most one.
    assert 1 + stats.changes <= 8*slots + 3
    assert stats.writes == len(work) - 1
    assert EMPTY not in work
    block = 2*r//3
    pos_zero = 1 + (block*(2*r+1)+r)*stride + 2
    pos_one = 1 + (block*(2*r+1)+2*r)*stride + 2
    assert (work[pos_zero], work[pos_one]) == (0, 1)
    p = multiples * width
    assert p < r*stride
    assert work[pos_zero-p:pos_zero] == work[pos_one-p:pos_one]
    assert work[pos_zero+1:pos_zero+p+1] == work[pos_one+1:pos_one+p+1]
    witnessed = set()
    counts = []
    # The return sweep starts on the right delimiter. Each tick reads the
    # letter before the unit move. The earlier forward write is at this
    # same physical address in the comparison computation.
    for head in range(len(work)-1, 0, -1):
        scanned = work[head]
        stats.reads += 1
        if head in (pos_zero, pos_one):
            assert scanned == int(head == pos_one)
            witnessed.add(head)
        if head in (pos_zero+p+1, pos_one+p+1):
            stack = work[:head][::-1]
            u = stack[:p]
            assert stack[p] == int(head == pos_one+p+1)
            # Count a subset of occurrences with overlaps. Equality at p
            # gives agreement of the corresponding shorter flanks too.
            matching = [0, 0]
            for b in range(1, block-1):
                for expected, off in enumerate((r, 2*r)):
                    cell = 1 + (b*(2*r+1)+off)*stride + 2
                    start = head - 1 - cell - p
                    assert 0 <= start and stack[start:start+p] == u
                    assert stack[start+p] == expected
                    matching[expected] += 1
            assert min(matching) >= block-2
            counts.append(min(matching))
    assert stats.reads == stats.writes
    assert len(counts) == 2 and witnessed == {pos_zero, pos_one}
    return q == 1, len(numeral)-1, stats, p, min(counts)


if __name__ == "__main__":
    for size in (12, 16, 20, 24):
        for states in (1, 2):
            num = make_numeral(states, size)
            ok, ell, info, p_max, common = scan(num, size, size//2)
            assert ok == (states == 1)
            print("r", size, "q", states, "ell", ell, info,
                  "flank", p_max, "each at least", common, "accept", ok)
