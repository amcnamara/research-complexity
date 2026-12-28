"""Microstep diagnostics for the packed read and for routing the remaining payload.
Static labels are prepared before the cut. This tests physical transfers, not MCSP.
"""

from collections import Counter
from dataclasses import dataclass
from itertools import product
from random import Random


@dataclass
class Cell:
    role: str
    first: bool = False
    final: bool = False
    end: bool = False
    last: bool = False
    advance: bool = False
    bits: object = None
    stop: bool = False
    used: bool = False
    record: object = None
    tail: object = None


def prepare(m, h, large):
    cells = []

    def put(role, length):
        cells.extend(Cell(role) for _ in range(length))
        cells[-length].first = True
        cells[-1].end = True

    put('initial', m)
    put('guard', m)
    for _ in range(large):
        for j in range(h):
            put('data', m)
            cells[-1].last = j == h-1
            put('guard', m)
            put('small', m)
            put('guard', m)
        put('wide', m*h)
        put('guard', m*h)
    put('sentinel', 1)
    for a, b in zip(cells, cells[1:]):
        a.advance = b.role in ('data', 'sentinel')
    next(c for c in reversed(cells) if c.role == 'data').last = 'array'
    for role in ('small', 'wide'):
        next(c for c in reversed(cells) if c.role == role).final = True
    return cells


def read(cells, head, word, p):
    """Hold the current bit until a local flag permits an advance."""
    moves = 0
    carry = ()
    seen = False
    for b in word:
        cell = cells[head]
        if cell.role == 'sentinel':
            return 'overrun', moves, head, carry
        assert cell.role == 'data' and cell.bits is None
        seen |= bool(b)
        carry += (b,)
        if len(carry) < p:
            continue
        if not seen and cell.last == 'array':
            # The final zero is still on the input. Prepare the next prediction.
            return 'double', moves, head, carry
        cell.bits = carry
        carry = ()
        while True:
            advance = cells[head].advance
            head += 1
            moves += 1
            if advance:
                break
    result = 'full' if cells[head].role == 'sentinel' else 'early'
    return result, moves, head, carry


def check_read():
    log = Counter()
    for p in (1, 2, 4, 8):
        for length in range(10):
            for w in product((0, 1), repeat=length):
                m = 8//p
                cells = prepare(m, 1, 1)
                outcome, moves, head, carry = read(cells, 2*m, w, p)
                log[outcome] += 1
                data = tuple(v for c in cells if c.bits is not None for v in c.bits)
                assert data + carry == w[:8]
                if len(w) < 8:
                    assert outcome == 'early' and len(carry) == length % p
                elif any(w[:8]):
                    assert outcome == ('full' if length == 8 else 'overrun')
                    assert moves == 6*m and cells[head].role == 'sentinel'
                    assert sum(c.bits is not None for c in cells) == m
                else:
                    assert outcome == 'double' and cells[head].last == 'array'
    return dict(log)


def transfer(cells, head, switch, m, log):
    # Only the local roles, tags, contents and end flags direct these shuttles.
    # The harness selects the first small-batch failure. Local computing at
    # the destination is abstracted by relabelling its record track.
    data = {i: c.bits for i, c in enumerate(cells) if c.role == 'data'}
    lo = -1
    edits = []
    output = []
    batch = 0
    mode = 'small'

    def move(d):
        nonlocal head
        assert abs(d) == 1
        head += d
        assert len(cells) > head >= max(lo, 0)
        log['unit steps'] += 1

    def seek(d, yes):
        while not yes(cells[head]):
            move(d)

    def write_scratch(key, value):
        cell = cells[head]
        assert cell.role in ('initial', 'small', 'wide')
        assert all(abs(head-x) >= m for x in data)
        setattr(cell, key, value)

    seek(-1, lambda c: c.role == 'initial' and c.end)
    # The source of a transfer starts at its right endpoint. Its record and,
    # at the width switch, the just-failed raw batch are carried on tracks.
    while True:
        src = cells[head].role
        assert cells[head].end and src in ('initial', 'small', 'wide')
        write_scratch('stop', True)
        # Payload is a finite token with one status bit and a packed field.
        # 'sent' and 'received' below are observer logs, never used for routing.
        sent = []
        received = []
        while True:
            letter = (cells[head].record is not None, cells[head].tail)
            sent.append(letter)
            write_scratch('used', True)
            seek(1, lambda c: c.stop)
            move(1)
            seek(1, lambda c: c.role == mode and c.record is None)
            write_scratch('record', letter)
            received.append((head, cells[head].record))
            move(-1)
            seek(-1, lambda c: c.role == src and c.used)
            write_scratch('used', False)
            if cells[head].first:
                break
            move(-1)
        assert [v for _, v in received] == sent
        assert all(j+1 == y for (j, _), (y, _) in zip(received, received[1:]))
        # Return to the right endpoint of this source.
        seek(1, lambda c: c.stop)
        moved = False
        while True:
            # Turn at the most recent retirement, or the source stop
            # before the first retirement. Never search to its left.
            move(1)
            seek(1, lambda c: c.role in ('data', mode))
            if cells[head].role == mode:
                assert mode == 'wide' and not moved
                log['empty tails'] += 1
                break
            c = cells[head]
            assert c.bits is not None and c.bits != 'retired'
            last = c.end if mode == 'small' else bool(c.last)
            word = c.bits
            c.bits = 'retired'
            assert head > lo
            lo = head
            edits.append(head)
            move(1)
            moved = True
            seek(1, lambda c: c.role == mode and c.tail is None)
            write_scratch('tail', word)
            output.append(word)
            if last:
                break
            move(-1)
            seek(-1, lambda c: c.stop or c.bits == 'retired')
            assert head == lo
            log['turns at retired field'] += 1
        seek(1, lambda c: c.end)
        if mode == 'small' and batch == switch:
            mode = 'wide'
        batch += 1
        if cells[head].final and cells[head].role == mode:
            break

    assert list(data) == edits and output == list(data.values())
    assert all(cells[i].bits == 'retired' for i in data)
    log['retirements'] += len(edits)
    log['schedules'] += 1


def routes():
    rng = Random(719)
    log = Counter()
    for m, h, large, p in product((1, 2, 4), (1, 2, 4), (1, 2, 4), (1, 2, 4)):
        b = m*h*large*p
        for switch in range(-1, large*h):
            cells = prepare(m, h, large)
            word = [rng.getrandbits(1) for _ in range(b-1)] + [1]
            outcome, distance, head, carry = read(cells, 2*m, word, p)
            assert outcome == 'full' and not carry and distance*p == 6*b
            transfer(cells, head, switch, m, log)
    return dict(log)


if __name__ == '__main__':
    print(check_read())
    print(routes())
