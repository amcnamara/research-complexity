"""Controls for square.py. Run with assertions enabled."""
from itertools import product

from square import (B, D, P, TIMER, STOP, STAY, RIGHT, LEFT, Heads, Reject,
                    clock_block, decode, grow, height, history, paid, prefix,
                    row, size, trace, verify)


def outcome(heads, procedure):
    try:
        procedure(heads)
    except Reject as exc:
        return str(exc)
    return "accept"


def run(bits, expected, peak=None):
    heads = Heads(bits)
    actual = outcome(heads, verify)
    assert actual == expected, (len(bits), actual, expected)
    if peak is not None:
        assert heads.peak == peak, (heads.peak, peak)
    assert heads.peak <= (len(bits) + 1).bit_length() ** 2


def flip(bits, index):
    return bits[:index] + str(1 - int(bits[index])) + bits[index+1:]


def whole():
    count = 0
    headers = {h: prefix(h) for h in range(1, 5)}
    for h, word in headers.items():
        assert len(word) == paid(h)
    for t in (0, 1, 2, 3, 6, 7):
        h = height(t)
        for moves in {(RIGHT,)*t, (STAY,)*t}:
            bits = headers[h] + trace(h, moves)
            assert len(bits) == size(t)
            run(bits, "accept", B*h*h)
            count += 1

    # Small complete histories. Include width errors in both directions.
    pairs = 0
    for t, h in product(range(3), (1, 2)):
        for moves in product((LEFT, STAY, RIGHT), repeat=t):
            position = 0
            legal = True
            for m in moves:
                position += (m == RIGHT) - (m == LEFT)
                legal &= 0 <= position < h*h
            bits = headers[h] + trace(h, moves)
            v = Heads(bits)
            assert (outcome(v, verify) == "accept") == (legal and h == height(t))
            pairs += 1
    run(headers[2] + trace(2, (RIGHT, LEFT)), "accept")
    run(headers[2] + trace(2, (LEFT,)), "left exit")
    run(headers[2] + trace(2, ()), "top bit")
    run(headers[1] + trace(1, (STAY,)), "overflow")

    short = headers[1] + trace(1, ())
    for n in range(len(short)):
        run(short[:n], "short")
    for i in range(len(short)):
        v = Heads(flip(short, i))
        assert outcome(v, verify) != "accept"
    run(short + "0", "suffix")
    run(short + short, "suffix")

    # A full timer followed by a forged or truncated next row. Probe at
    # every bit of the first growth into levels one and two, and around
    # each type of move at level three. Level four is also tested whole.
    cuts = 0
    for h in (1, 2, 3):
        start = paid(h-1)
        width = h*h*B
        offsets = range(width+1) if h < 3 else (0, 1, B-1, B, B+1, 3*B, width-1, width)
        for r in offsets:
            v = headers[h][:start+r]
            run(v, "short")
            cuts += 1

    a = paid(1)
    for index, error in ((0, "copy"), (1, "copy"), (B+1, "extra"),
                         (2*B, "extra"), (3*B, "last"), (3*B+1, "last")):
        run(flip(headers[2], a+index), error)
    run(flip(headers[1], D+B), "timer")
    run(headers[1][:-B] + trace(1, ()), "timer")
    run(headers[1] + row(1, TIMER, -1, 0) + trace(1, ()), "copy")
    run(headers[2][:-4*B] + trace(2, (RIGHT,)), "timer")
    # Drop a complete lap, or append one. The digits alone would allow a wrap.
    lap = 4*B*D**2
    run(headers[2][:-lap] + trace(2, (RIGHT,)), "timer")
    run(headers[2] + headers[2][-lap:] + trace(2, (RIGHT,)), "copy")
    base = headers[2] + trace(2, (RIGHT, LEFT))
    last = paid(2) + 8*B
    for i, error in ((0, "shape"), (1, "shape"), (2, "left update"),
                     (B+5, "choice"), (3*B+8, "time")):
        run(flip(base, last+i), error)
    for idx in (D+B*D-1, D+B*D, D+B*D+1, a-1, paid(2)-1, paid(2),
                paid(2)+1, last-1, last, last+1, len(base)-1):
        run(base[:idx], "short")
    run(base + "1", "suffix")
    print("whole binary successes", count, "small (trace, height) cases", pairs)
    print("all proper prefixes and one-bit flips at time zero", len(short), "each")
    print("growth cuts in full prefixes", cuts, "lap, tag and boundary controls passed")


def fragments():
    def check(h, moves, expected):
        old = row(h, TIMER, -1, D**h-1)
        word = old + trace(h, moves)
        v = Heads(word, fragment_width=len(old))
        actual = outcome(v, lambda x: history(x, x.pair()))
        assert actual == expected, (len(moves), h, actual, expected)
        if expected == "accept":
            assert len(word)-len(old) + paid(h) == size(len(moves))
            assert v.peak == B*h*h

    # All-right runs fit the next larger square, but the source time does
    # not. Two legal runs of each duration use the minimum and maximum widths.
    for t in (25, 63):
        h = height(t)
        assert h*h < t+1 <= (h+1)**2
        check(h, (RIGHT,)*t, "right exit")
        check(h+1, (RIGHT,)*t, "top bit")
        check(h, (STAY,)*t, "accept")
        check(h, (RIGHT,)*(h*h-1) + (STAY,)*(t-h*h+1), "accept")
        print("fragment", t, "visits", 1, h*h, t+1, "G", size(t))
    for h in range(1, 10):
        check(h, (STAY,) * (2**(h-1)-1), "accept")
        check(h, (STAY,) * (2**h-2), "accept")
        check(h, (STAY,) * (2**h-1), "overflow")
        if h > 1:
            check(h, (STAY,) * (2**(h-1)-2), "top bit")

    # No timer materialized here. Check the actual growth control against
    # independently generated row offsets and a missing final end flag.
    cuts = 0
    for j in range(2, 33):
        old = row(j-1, TIMER, -1, D**(j-1)-1)
        new = row(j, TIMER, -1, 0)
        assert decode(old[-B:]) == clock_block(True, True, D-1)
        for i in (0, 1, B-1, B, B+1, 2*B, 3*B-1, len(new)-1):
            v = Heads(old + new[:i], fragment_width=len(old))
            assert outcome(v, lambda x: grow(x, x.pair())) == "short"
            assert v.peak <= B*j*j <= (paid(j-1)+1).bit_length()**2
            cuts += 1
        for bits, result in ((new, "accept"), (flip(new, len(new)-B), "last")):
            v = Heads(old + bits, fragment_width=len(old))
            assert outcome(v, lambda x: grow(x, x.pair())) == result
            assert v.peak == B*j*j
    print("fragment growth cuts", cuts, "through level 32")


def arithmetic():
    count = 0
    assert P**2 >= B
    for b0 in (1, 6, 7, 16, 31, 112, 2000):
        p = 2
        while p*p < p + b0:
            p += 1
        b, d = p+b0, 2**p
        paid_before = d
        previous = 0
        for h in range(1, 129):
            assert 2**(p*h) <= paid_before
            assert b*h*h <= (paid_before + 1).bit_length()**2
            paid_before += b*h*h*d**(h+1)
            for t in sorted({2**(h-1)-1, 2**h-2}):
                assert height(t) == h
                g = paid_before + b*h*h*(t+1)
                assert previous < g <= d + b*(t+1)**3 * ((2*(t+1))**p*d + 1)
                previous = g
                count += 1
    print("arithmetic endpoints", count, "through level 128")


if __name__ == "__main__":
    assert __debug__
    whole()
    fragments()
    arithmetic()
