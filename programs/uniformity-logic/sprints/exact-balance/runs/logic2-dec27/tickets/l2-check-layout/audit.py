"""Finite controls for CHECK. Only the pinned, inspected fixture code is loaded.
No graph computation, branch search or general machine simulation.
Run from the repository root with python3 -B.
"""

from hashlib import sha256
from itertools import product
from pathlib import Path
from runpy import run_path
from subprocess import check_output
from tempfile import TemporaryDirectory


REV = "bab9e693be0929557b1865c31e2ba1d4125ccc46"
SOURCE = "programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/controls.py"


def fixtures():
    raw = check_output(["git", "show", REV + ":" + SOURCE])
    assert sha256(raw).hexdigest() == "aeb535fd418d9474e88a4add61566c684915578e7a85ec9ebd9c67746d272d8c"
    with TemporaryDirectory() as directory:
        file = Path(directory, "fixtures.py")
        file.write_bytes(raw)
        return run_path(str(file))


def ints(*xs):
    return "".join("1" * i + "0" for i in xs)


def word(e, w="", a=0):
    return ints(len(e)) + e + ints(len(w)) + w + "1" * a


def syntax(f):
    # Four unary counts and no rows use q+k+r+4 bits. With one row,
    # the minimum is 11+5 and forces every field of that row to zero.
    allowed = {ints(q, k, r, 0) for q in range(1, 17) for k in range(1, 17)
               for r in range(3, 17) if q+k+r+4 <= 16}
    assert len(allowed) == 120
    left = ints(2, 1, 3, 1, 0, 0, 0, 0, 0)
    allowed.add(left)
    assert len(left) == 16
    seen = set()
    total = 0
    for length in range(17):
        for seq in product("01", repeat=length):
            total += 1
            e = "".join(seq)
            wrapped = word(e, "00", 0)
            ok = not f["rejects_parse"](wrapped)
            assert ok == (e in allowed)
            if ok:
                seen.add(e)
                assert f["parse"](wrapped)[1:] == ("00", 0)
                assert f["rejects_parse"](wrapped + "1110")
    assert seen == allowed
    # q=1 would accept at time zero if validation were skipped.
    halt = ints(1, 1, 3, 0)
    assert f["check_trace"](word(halt), [])
    bad = [
        word(halt + "0"),                        # trailing integer
        word(halt[:-1]),                          # incomplete header
        word(ints(1, 1, 3, 1)),                  # omitted row
        word(ints(1, 1, 3, 1, 0, 0, 0, 0, 1)),  # outgoing from halt
        ints(len(halt)) + halt,                   # no word field
        ints(len(halt)) + halt + "1101",          # short word
        word(halt, "", 2) + "0",                  # illegal budget
        word(ints(2, 1, 3, 1, 0, 1, 0, 0, 3)),  # invalid move
    ]
    assert all(f["rejects_parse"](y) for y in bad)
    return total, len(seen), len(bad)


def supplied_paths(f):
    # Two literal copies of the same first row. The second move must see
    # the next input symbol and the value written earlier on tape two.
    first = ints(0, 1, 1, 2, 2, 0, 1, 1)
    last = ints(1, 2, 2, 1, 0, 1, 0, 1)
    exit_left = ints(0, 2, 1, 2, 2, 0, 0, 0)
    table = ints(3, 2, 3, 4) + first + first + last + exit_left
    cases = 0
    for w, a, initial in product(("01", "00", "1", "", "010"), range(3), (0, 1)):
        y = word(table, w, a)
        for rows, answer in [
            ([initial, 2], w.startswith("01") and a >= 1),
            ([initial], False), ([3], False), ([initial, 2, 2], False)
        ]:
            assert f["check_trace"](y, rows) == answer
            cases += 1
    # The only supplied accepting path has three transitions, one too
    # many for a=1. Explicitly test the empty word at a=0 as well.
    longer = ints(4, 2, 3, 3) + first + last + ints(2, 3, 2, 2, 1, 0, 0, 1)
    for a in (0, 1, 2):
        assert f["check_trace"](word(longer, "01", a), [0, 1, 2]) == (a == 2)
    blank = ints(2, 1, 3, 1, 0, 1, 0, 0, 1)
    assert f["check_trace"](word(blank), [0])
    assert not f["check_trace"](word(blank, "0"), [0])
    return cases + 5


def setup(j):
    # Record the data head after every joint setup transition.
    tape = ["_"] * (j+2)
    pos = ticks = 0
    for mark in "<" + "M" * j:
        tape[pos] = mark
        pos += 1
        ticks += 1
    tape[pos] = ">"
    pos -= 1
    ticks += 1
    while tape[pos] == "M":
        pos -= 1
        ticks += 1
    assert pos == 0 and "".join(tape) == "<" + "M" * j + ">"
    return tape, ticks + 1  # stay on '<' for start


def timer(j, d):
    tape, base = setup(j)
    assert base == 2*j+3
    B = j+2
    heads = [(0, 1)] * d
    # Hold synthetic completion bits. One finishing on the last tick is
    # deliberately too late for the pre-transition snapshot.
    due = (1, B**d-1, B**d, B**d+1, 1)
    answers = (True, True, True, True, False)
    held = [None] * len(due)
    accepted = []
    # All relays are determined from one snapshot, before any write.
    for n in range(1, B**d+1):
        dst = [tape[x] == (">" if sign == 1 else "<") for x, sign in heads]
        out = all(dst)
        if out:
            accepted.append((base+n, tuple(v is True for v in held)))
        for z, finish in enumerate(due):
            if finish == n:
                held[z] = answers[z]
        following = []
        for i, (x, sign) in enumerate(heads):
            assert 0 <= x <= j+1
            if not all(dst[:i]):
                new = x, sign
            elif dst[i]:
                new = x, -sign
            else:
                new = x+sign, sign
            # Independent reflected walk with a repeated endpoint per turn.
            phase = (n // B**i) % (2*B)
            expected = min(phase, 2*B-1-phase), (1 if phase < B else -1)
            assert new == expected
            following.append(new)
        heads = following
        assert out == (n == B**d)
    assert base+n == 2*j+3+(j+2)**d
    assert all(dst)
    # Old state is sampled on the terminal transition. A bit first stored
    # on that transition would not be available to the gate.
    assert accepted == [(base+B**d, (True, True, False, False, False))]
    return n


def physical():
    samples = {(j, d) for j in range(1, 18) for d in range(1, 4)}
    samples |= {(j, d) for j in (31, 32, 33, 63, 64, 65) for d in (1, 2)}
    samples |= {(j, 4) for j in range(1, 9)} | {(1, 5), (2, 5)}
    ticks = sum(timer(j, d) for j, d in sorted(samples))
    # Mutations at one mark and two timers. Signalling on arrival or
    # charging an extra halt changes the selected time.
    assert 5 + 2**2 == 9 and 5 + 3**2 == 14 and 5 + 3**2 + 1 == 15
    return len(samples), ticks


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    library = fixtures()
    print("table strings, legal, extra malformed", syntax(library))
    print("supplied traces", supplied_paths(library))
    print("timer instances, joint ticks", physical())
