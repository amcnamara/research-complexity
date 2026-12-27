"""Independent row encoder, boundary checks and adversarial tests for packing.py."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import isqrt, prod

from packing import Driver, E, F, HISTORY, Layout, O, Reject, TIMER, U, choose, verify


def roles(h):
    row = [O] * (h*h)
    for i in range(h-1):
        j = i*(2*h-i)
        row[j:j+3] = [U, F, F]
    row[-1] = E
    return row


def bits(n, w):
    assert 0 <= n < 1 << w
    return format(n, "0%db" % w) if w else ""


def encode(l, kind, role, payload):
    return bits(kind, 1) + bits(role, 2) + bits(payload, l.b-3)


@lru_cache(maxsize=4)
def prefix(l, h):
    D = 1 << l.p
    output = "0"*D
    for j in range(1, h+1):
        table = [[encode(l, TIMER, role, x) for x in range(D)] for role in range(4)]
        layout = roles(j)
        lap = []
        for n in range(D**j):
            for role in layout:
                x = 0
                if role in (U, E):
                    n, x = divmod(n, D)
                lap.append(table[role][x])
        output += "".join(lap) * D
    assert len(output) == l.paid(h)
    return output


def trace(l, steps, h=None, r=None):
    """Construct from whole tapes and absolute positions, including invalid traces."""
    j, residual = l.hr(len(steps))
    h, r = h or j, r or residual
    w = l.c*((h-1)*l.q+r)**2
    tapes = [[0]*w for _ in l.alph]
    pos = [0]*l.k
    blocks = []
    for time, (value, move) in enumerate(steps + [(None, None)], 1):
        tag = 0 if value is None else 1 + (value << l.k) + move
        base, count = 0, time
        for role in roles(h):
            n = l.c * (l.q if role in (O, U) else r) * (r if role == E else l.q)
            marks = [i-base+1 if base <= i < base+n else 0 for i in pos]
            rank = 0
            for i in reversed(range(base, base+n)):
                for tape, a in reversed(list(zip(tapes, l.alph))):
                    rank = rank*a + tape[i]
            digit = 0
            if role in (U, E):
                count, digit = divmod(count, 1 << l.q)
            payload = 0
            for x, f in reversed(list(zip([digit, r-1, tag, *marks, rank], l.widths))):
                assert x < 1 << f
                payload = (payload << f) + x
            blocks.append(encode(l, HISTORY, role, payload))
            base += n
        assert base == w
        if tag:
            for i, a in enumerate(l.alph):
                value, symbol = divmod(value, a)
                if pos[i] < w:
                    tapes[i][pos[i]] = symbol
                pos[i] += (move >> i) & 1
    return "".join(blocks)


def check(l, word, expected):
    read = Driver(word, l)
    try:
        verify(l, read)
        actual = True
    except Reject:
        actual = False
    assert actual == expected, (l, len(word), read.lead, actual)
    if expected:
        assert read.eof()
    return read


def replay(l, steps, ok=True, h=None, r=None):
    t = len(steps)
    j = h or l.hr(t)[0]
    word = prefix(l, j) + trace(l, steps, j, r)
    read = check(l, word, ok)
    if ok:
        assert len(word) == l.size(t)
        assert read.peak == l.b*j*j
        assert read.first_peak == l.paid(j-1) + read.peak
    return word


def change(word, start, patch):
    return word[:start] + patch + word[start+len(patch):]


def arithmetic():
    total = 0
    for c, alph, target, too_small in [
        (1, (1,), "101/100", "1"),
        (1, (2,), "101/100", "1"),
        (1, (3,), "127/100", "5/4"),
        (2, (2, 5), "13/5", "5/2"),
        (4, (2, 2, 2), "7/2", "17/5"),
        (1, (2, 3, 5), "9/4", "11/5"),
    ]:
        try:
            choose(c, alph, Fraction(too_small))
            raise AssertionError
        except ValueError:
            pass
        l = choose(c, alph, Fraction(target))
        b, p, q = l.b, l.p, l.q
        assert b <= p*p and q <= p and Fraction(p, q) < Fraction(target)
        assert b >= 3+sum(l.widths)
        assert l.widths[-1] == (prod(alph)**(c*q*q) - 1).bit_length()
        assert p == max(3, q, 1 + isqrt(sum(l.widths)+2))
        D = 1 << p
        for h in (1, 2, 3, 4, 7, 12, 24):
            row = roles(h)
            assert [row.count(i) for i in (O, U, F, E)] == [(h-1)*(h-2), h-1, 2*(h-1), 1]
            for r in sorted({1, (q+1)//2, q}):
                j = (h-1)*q+r
                assert sum(l.live(role, r) for role in row) == c*j*j
                for t in [2**(j-1)-1, 2**j-2]:
                    assert l.hr(t) == (h, r)
                    m = l.size(t)
                    assert m < l.size(t+1)
                    assert 2**(p*h) <= l.paid(h-1)
                    assert b*h*h <= (l.paid(h-1)+1).bit_length()**2
                    assert m <= (1+3*b*h*h)*D**(h+1)
                    assert m**q <= ((1+3*b*h*h)*D**2)**q * (t+1)**p
                    total += 1
        print("layout", c, alph, target, "q,p,b =", q, p, b)
    print("arithmetic endpoints", total)


def binary():
    l = Layout(1, 2, (2,))
    b = l.b
    assert (b, l.p) == (16, 4)
    idle = (0, 0)
    right = (1, 1)
    for t in (0, 1, 2, 3, 6, 7, 14, 15, 24, 25, 30, 31, 62):
        replay(l, [idle]*t)
    replay(l, [right]*24)
    replay(l, [right]*25, False)  # offending terminal move
    replay(l, [right]*25 + [idle]*5, False, r=2)  # space fits, high digit too small
    replay(l, [right]*31)
    replay(l, [idle]*31, False, r=1)  # high digit too large
    replay(l, [idle]*3, False, h=1, r=2)  # overflow
    replay(l, [idle]*2, False, h=2, r=1)  # leading zero
    print("time, terminal and width cases passed")
    for h in (1, 2, 3):
        start = l.paid(h-1)
        peak = b*h*h
        seed = prefix(l, h)[:start+peak]
        for gap in range(peak+1):
            got = check(l, seed[:start+gap], False)
            assert got.peak <= peak
            if gap + 1 == peak or gap == peak:
                assert got.peak == gap
        if h > 1:
            for off, fake in [(0, O), (1, O), (2, U), (h*h-1, U)]:
                corrupted = change(seed, start + off*b+1, bits(fake, 2))
                assert check(l, corrupted, False).lead == start + (off+1)*b
    print("growth prefixes checked", sum(b*h*h+1 for h in (1, 2, 3)))

    word = replay(l, [])
    for j in range(len(word)):
        # Some edits of valid histories can encode other instructions in general.
        # At time zero only one stop word exists.
        check(l, word[:j], False)
        check(l, change(word, j, str(1-int(word[j]))), False)
    check(l, word+"0", False)
    print("proper prefixes and single bit flips", len(word), "each")

    for data in ((0,)*25, (1,)*25, tuple(i % 2 for i in range(25))):
        steps = [(x, int(i < 24)) for i, x in enumerate(data)] + [(data[-1], 0)]*5
        replay(l, steps)
    prefix3 = prefix(l, 3)
    histories = []
    for v in range(4):
        data = [v & 1, (v >> 1) & 1] + [1]*23
        steps = [(x, int(i < 24)) for i, x in enumerate(data)] + [(1, 0)]*5
        histories.append(trace(l, steps))
    cut = 26 * b * 9
    for i, j in product(range(4), repeat=2):
        check(l, prefix3 + histories[i][:cut] + histories[j][cut:], i == j)
    print("full tapes with idle split", 16)

    row = l.paid(2)
    valid = replay(l, [idle]*3)
    prep = sum(l.widths[:3])
    # Put a mark and then a nonblank symbol beyond the live part of the first F.
    for x in [3 << prep, (2**2) << (prep+l.widths[3])]:
        off = row + b
        bad = change(valid, off, encode(l, HISTORY, F, (1 << l.q+1) | x))
        assert check(l, bad, False).lead == off+b
    # Mismatched residual, tag, digit and old data in the second configuration.
    for block, lowbit in [(1, l.q), (1, l.q+1), (0, 0), (0, prep+l.widths[3])]:
        at = row + b*(5+block) - 1 - lowbit
        check(l, change(valid, at, str(1-int(valid[at]))), False)
    multi = Layout(1, 2, (2, 3))
    replay(multi, [(5, 1), (4, 2)])
    # Out of range for radix six even though the field is wide enough.
    last = trace(multi, [(5, 1), (4, 2)])[-multi.b:]
    base = sum(multi.widths[:-1])
    bad = change(last, 3, bits(6**4, multi.widths[-1]))
    assert int(bad[3:], 2) >> base == 6**4
    check(multi, prefix(multi, 1) + trace(multi, [(5, 1), (4, 2)])[:-multi.b]+bad, False)
    # One-symbol tape with only idle steps. Compare the same length on a dense trace.
    tiny = Layout(1, 2, (1,))
    replay(tiny, [idle]*62)
    assert tiny.size(62) > tiny.size(0)
    assert len(replay(l, [idle]*30)) == len(prefix3)+len(histories[0])
    print("padding, row consistency, mixed radix, idle cases passed")


if __name__ == "__main__":
    assert __debug__
    arithmetic()
    binary()
