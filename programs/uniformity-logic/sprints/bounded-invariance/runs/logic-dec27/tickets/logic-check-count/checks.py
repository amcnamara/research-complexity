"""Adverse counting tests. Run under Python 3.12+ in the original Git checkout."""
from hashlib import sha256
from itertools import product
from math import isqrt
from pathlib import Path
from subprocess import check_output
import sys
from types import ModuleType
from typing import NamedTuple


def pinned(ticket, name, rev, digest):
    """Load only the listed public control files, checking historical bytes."""
    root = Path(__file__).resolve().parents[1]
    repo = root.parents[6]
    path = root.relative_to(repo) / ticket / (name + ".py")
    raw = check_output(["git", "show", rev + ":" + str(path)], cwd=repo)
    assert sha256(raw).hexdigest() == digest
    mod = ModuleType(name)
    mod.__file__ = str(path)
    sys.modules[name] = mod
    exec(compile(raw, str(path), "exec"), mod.__dict__)
    return mod


class Instruction(NamedTuple):
    source: str
    read: tuple
    write: tuple
    moves: tuple
    target: str
    index: int


def reconverge():
    power = "1adb9660b57cfce23be8cfee0a02012f03d060d9"
    pinned("logic-clock", "padding", power,
           "bd2c126c0242e18b8a99ebf1ccd2f3e5565603a5568ecf637cd797e8725ee253")
    clock = pinned("logic-clock", "interface", power,
                   "36943928560e9c75e6c071edead8798a452bdba18a9ff439b08ca3b77c991b83")
    tape = pinned("logic-syntax", "rows", "8fbddf57e266da9570d301865d710ef3ff69ec3d",
                  "e6b2faaac8fe0c8db0472e837952359561d3126cc86f10c4b4f56b02a48897ca")
    tape.Rule = Instruction
    z, w = (0, 0), (1, 1)
    # Write both origins, move apart, write at the two extreme cells, return.
    out = [Instruction("s", z, w, (-1, 1), "q", i) for i in range(2)]
    back = [Instruction("q", z, w, (1, -1), "f", i) for i in range(2)]
    wrong = Instruction("q", (0, 1), w, (1, -1), "f", 2)
    codes, run = tape.compile_rows("s", {"f"}, out + back + [wrong], 2, 2)
    b = (len(codes)-1).bit_length()
    c = (16*b)**2
    tape.Heads = clock.clock_driver(tape, 0, c, c, True)
    # Form the bytes directly, without the clock encoder.
    def row(tags, data):
        cells = [tape.Cell(tag, sym, heads) for tag, (sym, heads) in zip(tags, data, strict=True)]
        return "".join(format(codes.index(x), f"0{b}b") for x in cells + [None])

    first = ["0"*c + row([k], [(z, 3)])*c for k in out]
    middle = [(z, 1), (w, 0), (z, 2)]
    last = [(z, 0), ((1, 0), 0), (w, 3), ((0, 1), 0), (z, 0)]
    stop = row(["f"]*5, last)
    good = {}
    for i, j in product(range(2), repeat=2):
        raw = first[i] + row([back[j]]*3, middle)*c + stop*c
        assert len(raw) == c*(1 + 12*b)
        assert run(raw) == (True, 6*b)
        decoded = tuple(codes[int(raw[p:p+b], 2)].tag.index for p in (c, len(first[0])))
        assert decoded == (i, j)
        good[raw] = decoded
    assert len(good) == 4
    r0, r1 = [row([k]*3, middle) for k in back]
    changed = last[:-1] + [((0, 1), 0)]  # a never-again-read, unwritten cell
    bad = [
        first[0] + mid + stop*c for mid in (
            row([back[0], back[1], back[0]], middle)*c,
            row([wrong]*3, middle)*c, r0 + r1*(c-1), r0*(c-1), r0*(c+1))
    ]
    stem = first[0] + r0*c
    bad += [stem + row(["f"]*5, changed)*c, stem + stop*(c-1), stem + stop*c + "0"]
    for raw in bad:
        ok, peak = run(raw)
        assert not ok and peak**2 <= len(raw)
    print("two tapes", len(good), "words of length", len(stem)+len(stop)*c, "rejected edits", len(bad))


def square_boundary():
    sq = pinned("logic-clock-square", "square", "3352be8b3eb7c38c18ca76192e0b9983cd5e2000",
                "25b9c984ae74b2e871efb2c3085227fa18cd92799becae43290e5dfd55d23515")
    assert (sq.B, sq.D, sq.STOP, sq.RIGHT, sq.STAY) == (9, 8, 1, 3, 2)

    def layout(j):
        cols = [1]
        for _ in range(1, j):
            cols = [x for sel in cols for x in ([1, 0, 0] if sel else [0])] + [1]
        assert len(cols) == j*j and sum(cols) == j
        return cols

    # Reconstruct actual block strings using insertion rather than selected offsets.
    def row(j, tag, pos, value):
        flags = layout(j)
        out = []
        for k, flag in enumerate(flags):
            digit = 0
            if flag:
                value, digit = divmod(value, 2 if tag else 8)
            out.append(f"{int(k+1 == len(flags))}{flag}{int(pos == k)}{tag:03b}{digit:03b}")
        return "".join(out)

    def trace(t, j):
        return "".join(row(j, sq.RIGHT if i < t else sq.STOP, min(i, j*j-1), i+1)
                       for i in range(t+1))

    def check_fragment(j, bits):
        # Start at the last already validated timer row. No huge timer materialization.
        anchor = row(j, sq.TIMER, -1, 8**j-1)
        h = sq.Heads(anchor + bits, fragment_width=len(anchor))
        try:
            sq.history(h, h.pair())
        except sq.Reject as err:
            return str(err)
        return "accepted"

    statuses = []
    for t in range(72):
        j = (t+1).bit_length()
        result = check_fragment(j, trace(t, j))
        assert result == ("accepted" if t+1 <= j*j else "right exit"), (t, result)
        statuses.append(result)
    assert [statuses[i] for i in (24, 25, 30, 31)] == [
        "accepted", "right exit", "right exit", "accepted"]
    assert check_fragment(2, trace(0, 2)) == "top bit"
    assert check_fragment(1, row(1, sq.STAY, 0, 1) + row(1, sq.STOP, 0, 2)) == "overflow"

    # At width one, test a complete input. At width four, fix the timer as above.
    zero = "0"*8 + "".join(row(1, 0, -1, i) for i in range(8))*8
    tests = 0
    for t in (0, 1):
        bits = trace(t, t+1)
        for k in range(0, len(bits), 9):
            successes = []
            for x in range(512):
                alt = bits[:k] + format(x, "09b") + bits[k+9:]
                if not t:
                    try:
                        sq.verify(sq.Heads(zero + alt))
                        successes.append(alt)
                    except sq.Reject:
                        pass
                elif check_fragment(2, alt) == "accepted":
                    successes.append(alt)
                tests += 1
            assert successes == [bits]
    print("square rightward histories", len(statuses), "with", statuses.count("right exit"),
          "exits, block alternatives", tests)


def position_traces():
    # Exhaust all head movements for six steps. Use distinct position names
    # for the symbols to detect even a swap that identical bits would hide.
    moves = tuple(product((0, 1), repeat=2))
    trials = 0
    for m in range(7):
        for script in product(moves, repeat=6):
            a = b = 0
            window = [0]
            asked = []
            for dx, dy in script:
                old = min(a, b)
                high = max(a, b)
                a, b = min(m+1, a+dx), min(m+1, b+dy)
                window = window[min(a, b)-old:]
                if max(a, b) > high:
                    z = max(a, b)
                    window.append(z)
                    if z <= m:
                        asked.append(z)
                assert window == list(range(min(a, b), max(a, b)+1))
                assert (window[a-min(a, b)], window[b-min(a, b)]) == (a, b)
                # Allow this very move to be terminal, then complete the suffix.
                suffix = list(range(min(m, max(a, b))+1, m+1))
                assert asked + suffix == list(range(1, m+1))
                trials += 1
    print("named position and suffix checks", trials)


def terminal():
    # One head waits at zero. The other advances until it sees the first one,
    # then advances and accepts simultaneously. An all-zero word rejects.
    # Marker arrival, too, must pass the check. No state guesses are involved.
    trials = 0
    for m in range(10):
        for gap in (isqrt(m), (m+1).bit_length()**2):
            answers = []
            for word in product((0, 1), repeat=m):
                if 1 in word and word.index(1)+2 <= gap:
                    answers.append(word)
            # Branch sites before the halt include the bit reached by the
            # terminal move. Complete just the remaining positions.
            recovered = []
            for first in range(1, min(m+1, gap)):
                fresh = int(first < m)
                for last in product((0, 1), repeat=fresh):
                    read = (0,)*(first-1) + (1,) + last
                    for rest in product((0, 1), repeat=m-len(read)):
                        recovered.append(read + rest)
            assert sorted(recovered) == answers
            trials += len(answers)
    # At 25 even the square cap excludes the final move onto the marker.
    assert (25+1).bit_length()**2 == 25 < 26
    assert 1**2 <= 1 < 2**2  # root check at m=1 for word 1
    print("first-one accepted words with multiplicity", trials)


def clocks():
    checks = 0
    for d, b in product(range(2, 8), (8, 13)):
        c = (16*b)**d
        before = c
        for i in range(256):
            width = 2*(i+1)
            assert (b*width)**d <= before
            # Check the paid prefix against the peak before using this group.
            after = before + c*(width**(d-2))*width*b
            assert before < after <= (c+c*b*2**(d-1))*(i+1)**d
            before = after
            checks += 1
    for p in (3, 4, 7):
        b, radix = p*p, 2**p
        paid = radix
        prev = level = 0
        for t in range(4096):
            j = (t+1).bit_length()
            if level != j:
                assert j == level+1 and b*j*j <= (paid+1).bit_length()**2
                paid += b*j*j*radix**(j+1)
                level += 1
            new = paid + b*j*j*(t+1)
            assert prev < new <= radix + b*(t+1)**3*(radix*(2*(t+1))**p+1)
            prev = new
            checks += 1
    print("forward clock boundaries", checks)

    def time(e, m, j):
        return 2*j+3 + (2*j+2)*(2**(e*j)+m+1)

    checks = 0
    for k, a in ((1, 1), (3, 2), (23, 4), (100, 2)):
        e = a + k.bit_length()
        while e*e < max(k, 3):
            e += 1
        prev = 0
        for m in range(4096):
            j = (m+1).bit_length()
            target = time(e, m, j)
            assert prev < target and k*(m+2)**a < 2**(e*j) <= (2*(m+1))**e
            assert max(k*j*j, j+2) <= (target+1).bit_length()**2
            prev = target
            checks += 1
    # A spurious high zero on the seed for m=0 would create an off-image time.
    assert time(2, 0, 1) == 25 < time(2, 0, 2) == 109 < time(2, 1, 2) == 115
    print("reverse time and per-tape bounds", checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    reconverge()
    square_boundary()
    position_traces()
    terminal()
    clocks()
