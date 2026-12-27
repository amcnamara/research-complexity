"""Bit-by-bit controls for image.md. Python storage is only a replay device."""

from itertools import product
from random import Random


def words(n):
    for row in product("01", repeat=n):
        yield "".join(row)


def target(n):
    # A specification independent of the moving counter below.
    out = []
    k = 1
    while 4 * len(out) < n:
        digits = bin(k)[2:][::-1]
        out.append("1000")
        out.extend("0" + d + "00" for d in digits)
        out.extend(["1100"] * (1 + len(digits)))
        k += 1
    return "".join(out)[:n]


def parity_flip(s):
    return s.translate(str.maketrans("01", "10")) if len(s) % 2 else s


def push_pop(s):
    # Independent specification using whole commands.
    commands = [s[i + 2:i + 4] for i in range(0, len(s) - 3, 4)]
    turn = next((i for i, c in enumerate(commands) if c[0] == "1"), len(commands))
    pops = commands[turn:]
    return len(pops) <= turn and all(
        c == "1" + commands[turn - 1 - i][1] for i, c in enumerate(pops)
    )


def prescribed(s, y):
    return all(c == y[i] for i, c in enumerate(s) if i % 4 < 2) and push_pop(s)


def produce(s):
    # Head at the top. The three extra tracks are used only for delayed replay.
    cells = {}
    head = phase = offset = 0
    tracks = [{}, {}, {}]
    online = []
    failed = False
    high = 0
    for bit in s:
        old = head
        if phase == 2:
            out = "1"
            head += 1
        elif offset < 2:
            out = bit
        elif offset == 2:
            push = bit == "0"
            if not push:
                phase = 1
            elif phase == 0:
                head += 1
            out = "0"
        else:
            if push and phase == 0:
                cells[head] = bit
            elif push or cells.get(head) != bit:
                failed = True
            else:
                head -= 1
            out = str(int(failed))
        assert 0 <= head and abs(head - old) <= 1
        high = max(high, head)
        online.append(out)
        saved = tracks[phase].setdefault(old, [])
        saved.append(out)
        assert len(saved) <= 8
        if failed:
            phase = 2
        offset = (offset + 1) % 4
    late = []
    for track, sweep in zip(tracks, (1, -1, 1)):
        start, stop = (0, high) if sweep == 1 else (high, 0)
        assert head == start or track is tracks[0]
        head = start
        while True:
            late.extend(track.get(head, ()))
            if head == stop:
                break
            head += sweep
    assert late == online and len(online) == len(s)
    return "".join(online)


def consume(s, odd_version=False):
    # Each loop reads exactly one input bit. The tag is chosen from one
    # current work symbol at offset 0. Offset 1 can initialize digit one.
    home, head, cells = 0, 0, {}
    first, offset, parity = True, 0, 0
    returning = mismatch = False
    flip = odd_version and bool(s) and s[0] != "1"
    for raw in s:
        old = head
        parity ^= 1
        bit = str(int(raw) ^ int(flip))
        if offset == 0:
            if head == home:
                tag, carry, returning = "10", 1, False
                head += 1
            elif returning or head not in cells:
                if not returning and carry:
                    cells[head] = 1
                tag, returning = "11", True
                head -= 1
            else:
                tag = "0" + str(cells[head])
                carry, cells[head] = divmod(cells[head] + carry, 2)
                head += 1
        if offset == 1 and first:
            cells[head] = 1
            first = False
        mismatch |= bit != (tag + "00")[offset]
        assert head >= 0 and abs(old - head) <= 1
        assert head <= 1 + (len(s) + 1).bit_length()
        offset = (offset + 1) % 4
    return not mismatch and (not odd_version or parity == flip)


def trial(s, y):
    f = produce(s)
    expected = prescribed(s, y)
    assert consume(f) == expected == (f == y)
    assert consume(parity_flip(f), True) == expected
    assert consume(s) == (s == y)
    assert consume(s, True) == (s == parity_flip(y))
    return expected


def pair(y, x, other):
    m = len(x)
    extra = (len(y) // 4) % 2
    assert m == len(other) == len(y) // 8
    commands = ["00"] * extra + ["0" + b for b in x]
    commands.extend("1" + b for b in reversed(other))
    s = "".join(y[4 * i:4 * i + 2] + c for i, c in enumerate(commands))
    return s + (y[len(s):len(s) + 2] + "1")[:len(y) % 4]


def check():
    exhaustive = cross = diagonal = changes = starts = 0
    for n in range(15):
        y = target(n)
        accepted = set()
        for s in words(n):
            if trial(s, y):
                accepted.add(produce(s))
            exhaustive += 1
        assert accepted == {y}
    for n in range(40):
        y = target(n)
        for x in words(n // 8):
            for z in words(n // 8):
                s = pair(y, x, z)
                assert trial(s, y) == (x == z)
                cross += x != z
                diagonal += x == z
    rng = Random(271)
    for n in (47, 80, 257, 1024, 4097, 32771, 65536):
        y = target(n)
        x = "".join(rng.choices("01", k=n // 8))
        assert trial(pair(y, x, x), y) and trial(y, y)
        for _ in range(12):
            i = rng.randrange(n)
            bad = y[:i] + str(1 - int(y[i])) + y[i + 1:]
            assert not consume(bad) and not consume(parity_flip(bad), True)
            trial(bad, y)
            changes += 1
        length = 4 * (4 * (n + 1).bit_length() + 8)
        masked = "".join(b if i % 4 < 2 else "-" for i, b in enumerate(y))
        for phase in range(4):
            seen = set()
            for i in range(phase, n - length + 1, 4):
                part = masked[i:i + length]
                assert part not in seen
                seen.add(part)
                starts += 1
    print(f"{exhaustive} raw words, {diagonal} diagonal and {cross} crossed pairs, "
          f"{changes} damaged targets, {starts} aligned starts")


if __name__ == "__main__":
    check()
