"""Finite checks on tape traces. No timing or common work origin in a record.

The small deterministic machine below tests the geometry of substitutions.
It computes a final bit of its own. It is not a verifier for the language.
"""

from itertools import product
from collections import defaultdict
from typing import NamedTuple


class Step(NamedTuple):
    pos: int
    i: int
    state: tuple
    work: int
    pair: int
    new_work: int
    next_pos: int
    advance: int
    new_state: tuple


def run(word, start=0):
    # A blank work tape holds single bits. Phase 0 begins a symbol.
    pos = start
    i = 0
    state = (0, 0)
    ones = set()
    steps = []
    while state[0] != 6:
        phase, flag = state
        b = int(pos in ones)
        a = word[i] if i < len(word) else 4
        bit, label = divmod(a, 2)
        advance, move, write = 0, 0, b
        if a == 4:
            # Three postprocessing moves, then a stationary decision.
            nxt = {0: 3, 3: 4, 4: 5, 5: 6}[phase]
            move = {0: 1, 3: -1, 4: 1, 5: 0}[phase]
            flag ^= b
        elif phase == 0 and label:
            # An extra stay depending on the label.
            nxt = 1
        elif phase in (0, 1):
            nxt = 2
            write ^= label
            move = 1-2*bit
            flag ^= b
        else:
            assert phase == 2
            nxt = 0
            advance = 1
            move = 1-2*label
            write ^= bit
            flag ^= b ^ label
        after = (nxt, flag)
        steps.append(Step(pos, i, state, b, a, write, pos+move, advance, after))
        if write:
            ones.add(pos)
        else:
            ones.discard(pos)
        pos += move
        i += advance
        state = after
    return tuple(steps)


class Trace(NamedTuple):
    word: tuple
    visits: tuple
    tail: tuple
    colors: tuple
    shift: int


def group(word, path, edge, width, k):
    """Width zero is the complete one-boundary record, positive is a strip."""
    def region(z):
        if z < edge:
            return -1
        return 1 if z >= edge+width else 0

    def aligned(t):
        return t._replace(pos=t.pos-edge, next_pos=t.next_pos-edge)

    log, parts, colors = [], [[]], []
    inside = set()
    last = len(path)
    for j, t in enumerate(path):
        part, new = region(t.pos), region(t.next_pos)
        parts[-1].append(aligned(t))
        if t.advance:
            colors.append(part)
        if part == 0:
            if t.new_work:
                inside.add(t.pos-edge)
            else:
                inside.discard(t.pos-edge)
        cursor = t.i+t.advance
        if part != new:
            held = word[cursor] if cursor < len(word) else 4
            log.append((part, new, t.new_state, cursor, held))
            parts.append([])
        if width and cursor == k:
            last = j+1
            break

    extra = None
    if width:
        assert len(colors) == k
        head = (t.next_pos-edge, t.new_state) if new == 0 else None
        exterior = tuple(x for x, side in zip(word, colors) if side)
        extra = (frozenset(inside), head, exterior)
    rec = (width, region(0), tuple(log), extra)
    visits = tuple(tuple(piece) for piece in parts)
    tail = tuple(map(aligned, path[last:]))
    return rec, Trace(word, visits, tail, tuple(colors), -edge)


def mix(rec, a, b, k):
    width, first, logs, _ = rec
    assert a.colors == b.colors
    # Left half-line donor for a full run, inside donor for a strip.
    def source(side):
        return a if side == (0 if width else -1) else b

    if width:
        word = a.word[:k]+b.word[k:]
    else:
        word = tuple(source(side).word[i] for i, side in enumerate(a.colors))
    steps = []
    sides = [first]+[entry[1] for entry in logs]
    for i, side in enumerate(sides):
        steps.extend(source(side).visits[i])
    steps.extend(b.tail)
    # Compare every old and new work symbol, state, input symbol, and position.
    assert run(word, start=source(first).shift) == tuple(steps)
    return (
        word != a.word and word != b.word,
        a.shift != b.shift,
        any(len(u) != len(v) for u, v in zip(a.visits, b.visits)),
        any(t.pos != t.next_pos and not t.advance and t.pair != 4
            and (t.pos < 0) != (t.next_pos < 0) for t in steps),
        any(t.advance and (t.pos < 0) != (t.next_pos < 0) for t in steps),
        any(t.pair == 4 and (t.pos < 0) != (t.next_pos < 0) for t in steps),
    )


def records():
    n, k = 5, 3
    groups = defaultdict(list)
    for word in product(range(4), repeat=n):
        path = run(word)
        for edge in range(-4, 6):
            for width in (0, 1, 3):
                rec, trace = group(word, path, edge, width, k)
                groups[rec].append(trace)

    totals = [[0]*7 for _ in range(2)]
    for rec, traces in groups.items():
        if len(traces) == 1:
            continue
        stats = totals[int(bool(rec[0]))]
        for i, a in enumerate(traces):
            b = traces[(i+1) % len(traces)]
            for j, bit in enumerate((1, *mix(rec, a, b, k))):
                stats[j] += bit
    print("Replays, new words, translated, unequal visits, paused, advancing, EOF crossings")
    for kind, stats in zip(("boundary", "strip"), totals):
        print(kind, *stats)
        assert all(stats)


def claims(x):
    return tuple(sum(x[i - (1 << j)] for j in range(i.bit_length())) % 2
                 for i in range(len(x)))


def good(x, a):
    return all(sum(x[j] for j in range(i) if (i-j).bit_count() == 1) % 2 == a[i]
               for i in range(len(x)))


def labels():
    isolated = coordinated = 0
    for n in range(1, 12):
        k = 1 << (n.bit_length()-2) if n >= 2 else 0
        by_suffix = {}
        for x in product(range(2), repeat=n):
            a = claims(x)
            assert good(x, a)
            # Agreement on this full suffix determines the first k data bits.
            key = (x[k:], a[k:])
            assert by_suffix.setdefault(key, x[:k]) == x[:k]
            for i in range(n):
                bad = a[:i]+(a[i]^1,)+a[i+1:]
                assert not good(x, bad)
                isolated += 1
                y = x[:i]+(x[i]^1,)+x[i+1:]
                b = claims(y)
                assert all((a[j] ^ b[j]) == (j > i and (j-i).bit_count() == 1)
                           for j in range(n))
                assert good(y, b)
                assert good(y, a) == (i+1 == n)
                coordinated += 1
    print(isolated, "isolated errors and", coordinated, "coordinated changes passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    labels()
    records()
