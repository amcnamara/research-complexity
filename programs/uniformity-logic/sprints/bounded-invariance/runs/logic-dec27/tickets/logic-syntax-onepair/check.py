"""Check onepair.md on finite widths. Run with python3 -B check.py."""

from functools import cache
from itertools import accumulate, product
from typing import NamedTuple


class Scan(NamedTuple):
    # The fields are bounded independently of the row and input lengths.
    mode: str
    repeat: int = 0
    extra: bool = False
    edit: str = ""
    c: int = 0
    skip: int = 2
    delayed: tuple = ()
    passed: bool = True
    prev: int = 1
    turns: int = 0
    first_minus: int = 0
    following: int = 0


ENTRY = Scan("entry", 64)
DONE = Scan("done")
GROW = Scan("grow")
EOF = -1


def substitute(edit, bit):
    if edit in ("wait2", "wait1", "third"):
        assert bit == 1
        return {"wait2": ("wait1", 1), "wait1": ("third", 1), "third": ("", 0)}[edit]
    if edit in ("shift", "erase") and bit == 0:
        return ("second" if edit == "shift" else ""), 1
    if edit == "second":
        assert bit == 1
        return "", 0
    return edit, bit


def finish_scan(s):
    assert not s.edit
    if s.mode == "entry":
        if s.repeat > 1:
            return Scan("entry", s.repeat - 1)
        return Scan("down", edit="wait2") if s.passed else DONE
    if s.mode == "done":
        if s.turns == 1:
            return GROW
        sibling = s.first_minus == 1 and (s.turns != 5 or s.following == 3)
        return Scan("across", edit="shift") if sibling else Scan("up", edit="erase")
    return DONE if s.mode == "up" else ENTRY


@cache
def instruction(s, front, leader, same):
    """One microstep. None is rejection without movement."""
    if s.extra:
        return s._replace(extra=False), (0, 1, 0)
    if s == GROW:
        return (ENTRY, (0, 0, 1)) if leader == 1 else None
    edit, step = substitute(s.edit, front)
    if leader != 1 - step:
        return None
    if step:
        c, middle, extra = min(3, s.c + 1), 1, s.c == 3
    elif same:
        assert s.c > 0
        c, middle, extra = s.c - 1, 1, False
    else:
        assert s.c == 3
        c, middle, extra = 3, 0, False

    passed, delayed = s.passed, s.delayed
    if not s.skip:
        if len(delayed) == 3:
            passed = passed and delayed[0]
            delayed = delayed[1:]
        delayed += (c == 3,)
    turns = min(6, s.turns + (s.prev != front))
    n = Scan(s.mode, s.repeat, extra, edit, c, max(s.skip - 1, 0), delayed,
             passed, front, turns, min(2, s.first_minus + (turns == 1)),
             min(3, s.following + (turns == 2)))
    return (n if c else finish_scan(n)), (1, middle, 1)


def sums(bits):
    return list(accumulate(2 * bit - 1 for bit in bits))


def classify(row):
    a, b = sums(row), sums(reversed(row))
    strict = min(a + b) > 0
    return strict, strict and min(a[2:] + b[2:]) >= 3


def tree(d):
    # External reference. Enumerate all bit strings, identify parents by
    # erasing the leftmost zero, and recover the tree without the controller.
    good, strict = set(), set()
    for bits in product([0, 1], repeat=d):
        row = bytes(bits)
        valid, guard = classify(row)
        if valid:
            strict.add(row)
        if guard:
            good.add(row)
    root = bytes([1]) * d
    children = {x: [] for x in good}
    for x in strict - {root}:
        parent = x.replace(b"\x00", b"\x01", 1)
        if parent in good:
            children[parent].append(x)
    for row in good:
        children[row].sort()
        r = row.find(b"\x00")
        assert len(children[row]) == (d - 4 if r == -1 else r - 2)
    assert 128 * (d - 5) * len(good) >= 2**d
    return root, strict, children


def expected(row, children, visited):
    assert row not in visited
    visited.add(row)
    for count in range(64, 0, -1):
        yield Scan("entry", count), row
    for i, child in enumerate(children.get(row, [])):
        yield (Scan("down", edit="wait2") if i == 0 else Scan("across", edit="shift")), child
        yield from expected(child, children, visited)
    if children.get(row):
        yield Scan("up", edit="erase"), row
    yield DONE, row


def run(maximum=17):
    assert __debug__, "Run with assertions enabled"
    # Positions count consumed bits, after the common move off the marker.
    t = p = 64
    l = 70
    tape = bytearray([1]) * l
    state = ENTRY
    extra_moves = 0
    tr = bytes.maketrans(b"\x00\x01", b"\x01\x00")
    print("width strict guarded visits bits")
    for d in range(6, maximum + 1):
        root, strict, children = tree(d)
        visited = set()
        start = l
        assert tape[t:l] == root
        for control, target in expected(root, children, visited):
            assert state == control
            assert p == t and l - t == d
            # This explicit word is provided by the reference, never by
            # the tested machine. Only the current symbols are observable.
            tape.extend(target.translate(tr))
            tape.extend(target)
            stop = l + 2 * d
            for tick in range(2 * d):
                front, leader, same = tape[t], tape[l], t == p
                assert instruction(state, front, EOF, same) is None
                assert instruction(state, front, 1 - leader, same) is None
                state, (a, b, c) = instruction(state, front, leader, same)
                assert (a, c) == (1, 1)
                t, p, l = t + a, p + b, l + c
                assert t <= p <= l and l - t == d <= (l + 1).bit_length()
                if state.extra:
                    # The fresh bit could instead be EOF on this arrival.
                    advance = instruction(state, tape[t], EOF, t == p)
                    assert advance == instruction(state, tape[t], 0, t == p)
                    assert advance == instruction(state, tape[t], 1, t == p)
                    state, move = advance
                    assert move == (0, 1, 0) and p < l
                    p += 1
                    extra_moves += 1
                assert (state.c == 0) == (tick == 2 * d - 1)
            assert l == stop and p == t and tape[t:l] == target
        assert state == GROW and children.keys() <= visited <= strict
        assert l - start >= 2**d
        print(d, len(strict), len(children), len(visited), l - start, flush=True)
        assert instruction(state, tape[t], EOF, True) is None
        assert instruction(state, tape[t], 0, True) is None  # Clock-only machine
        state, move = instruction(state, tape[t], 1, True)
        assert move == (0, 0, 1)
        tape.append(1)
        l += 1
        assert l - t == d + 1 <= (l + 1).bit_length()
    print("post-initialization leader bits", l - 70, "extra moves", extra_moves)


if __name__ == "__main__":
    run()
