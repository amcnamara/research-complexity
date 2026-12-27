"""Independent word encoders and adverse tests for verifier.py."""
from itertools import product
from verifier import (B, D, END, HEADER, LAPS, U, V, X, Heads, Reject,
                      grow, history, plan, verify)

CODES = tuple(f"{x:04b}" for x in range(16))


def factor(j, depth):
    for _ in range(depth):
        j = j.bit_length()
    return j


def cap(m, depth):
    j = (m+1).bit_length()
    return j * factor(j, depth)


def sweeps(j, depth):
    return sum(factor(j+1, a) for a in range(1, depth+1))


def rows(j):
    return D**(2*j+2)


def paid(h, depth):
    return len(HEADER) + sum(B*j*factor(j, depth)*(rows(j)+sweeps(j, depth))
                             for j in range(1, h))


def length(t, depth):
    h = (t+1).bit_length()
    return paid(h, depth) + B*cap(t, depth)*(rows(h)+t+1)


def layout_after(old, j, depth, forced_rise=None):
    y = factor(j+1, depth)
    delta = y - factor(j, depth) if forced_rise is None else forced_rise
    out = []
    rank = 0
    for cell in old:
        if cell >= U:
            rank += 1
            out.append(U)
            out.extend([X] * (delta + (2 <= rank < y)))
        else:
            out.append(cell)
    return tuple(out + [V, END])


def layout(h, depth):
    shape = (END,)
    for j in range(1, h):
        shape = layout_after(shape, j, depth)
    return shape


def counter(shape, value):
    digits = []
    for cell in shape:
        d = 0
        if cell != X:
            d = value % D
            value //= D
        digits.append(CODES[cell*D+d])
    return "".join(digits)


def phase(shape):
    cycle = "".join(counter(shape, v) for v in range(D**sum(s != X for s in shape)))
    return cycle * LAPS


def planning(shape, j, depth):
    # Rank i at a U slot represents token i+1, since the first token
    # is virtual. The survivors after round a are multiples of 2^a.
    x = j+1
    result = []
    for _ in range(depth):
        y = x.bit_length()
        for a in range(1, y+1):
            i = 0
            for cell in shape:
                token = mark = False
                if cell >= U:
                    i += 1
                    token = i < x and (i+1) % 2**a == 0
                    mark = i < a
                result.append(CODES[D*cell+2*token+(not mark)])
        x = y
    return "".join(result)


def prefix(h, depth):
    parts = [HEADER]
    shape = (END,)
    for j in range(1, h+1):
        parts.append(phase(shape))
        if j < h:
            parts.append(planning(shape, j, depth))
            shape = layout_after(shape, j, depth)
    return "".join(parts)


def trace(shape, moves):
    result = []
    pos = 0
    for step in range(len(moves)+1):
        count = step + 1
        for i, cell in enumerate(shape):
            group = 0
            if cell >= U:
                group = (1 if cell == U else 3) + count % 2
                count //= 2
            tag = (1 + (step == len(moves))) if i == pos else 0
            result.append(CODES[3*group + tag])
        if step < len(moves):
            pos += moves[step]
    return "".join(result)


def outcome(driver, test):
    try:
        test(driver)
        return "accept"
    except Reject as exc:
        return str(exc)


def check(bits, expected, depth=1, peak=None):
    v = Heads(bits, depth)
    actual = outcome(v, lambda z: verify(z, depth))
    assert actual == expected, (len(bits), expected, actual, v.lead)
    assert v.peak <= cap(len(bits), depth)
    if peak is not None:
        assert v.peak == peak


def flip(bits, index):
    return bits[:index] + str(1-int(bits[index])) + bits[index+1:]


def whole():
    count = 0
    for depth, times in ((1, (0, 1, 2, 3, 5, 6, 7)), (2, (0, 2, 3))):
        for t in times:
            h = (t+1).bit_length()
            shape = layout(h, depth)
            w = cap(t, depth)
            assert len(shape) == w
            word = prefix(h, depth) + trace(shape, (1,)*min(t, w-1) + (0,)*max(0, t-w+1))
            assert len(word) == length(t, depth)
            check(word, "accept", depth, B*w)
            count += 1
            print("full", depth, t, "width", w, "bits", len(word), "peak", B*w)
            del word
    print(count, "full words verified")


def hostile():
    h1 = prefix(1, 1)
    h2 = prefix(2, 1)
    h3 = prefix(3, 1)
    s2, s3 = layout(2, 1), layout(3, 1)
    short = h1 + trace((END,), ())
    for n in range(len(short)):
        check(short[:n], "header" if n < len(HEADER) else
              "short insert" if n < len(HEADER)+B else "short pair")
        v = Heads(flip(short, n))
        assert outcome(v, verify) != "accept"
    print(len(short), "proper prefixes and single-bit flips each")
    check(short+"0", "suffix")
    check(h1+trace((END,), (0,)), "overflow")
    check(h2+trace(s2, ()), "top bit")
    check(h2+trace(s2, (1, 1))+h3, "suffix")
    check(h1[:-B]+trace((END,), ()), "timer")
    check(h1[:-D*B]+trace((END,), ()), "timer")
    check(h2[:len(h1)+B]+h2[len(h1)+2*B:], "plan")
    # At level 1 the last plan code and an END with zero digit coincide.
    # Duplicating it fails at the first copy. An active token fails earlier.
    cut = paid(2, 1)
    assert h2[cut-B:cut] == counter((END,), 0)
    check(h2[:cut-B]+counter((END,), 0)+h2[cut-B:], "copy")
    check(flip(h2, cut-2), "plan")
    # Fabricating a fresh marker or losing an end block fails locally.
    check(flip(h2, cut+B), "rise insert")
    check(flip(h2, cut+2*B), "append V")
    check(flip(h2, cut+3*B), "append END")
    # A complete earlier timer followed by an invalid growth or truncation.
    for j,word in enumerate((h1, h2, h3), 1):
        a = paid(j, 1)
        for n in range(a, a + B*len(layout(j, 1))+1):
            v = Heads(word[:n])
            assert outcome(v, verify) in ("short pair", "short insert")
            assert v.peak <= B*len(layout(j, 1))
    print("all bit cuts at the first three entries passed")

    # At t=6, j=3, seven cells exceed W=6 but the three-bit value 7
    # is perfectly legal. Force a spurious rise when growing from j=2.
    for moves in ((0,)*6, (1,)*5+(0,)):
        word = h3 + trace(s3, moves)
        assert len(word) == length(6, 1)
        check(word, "accept", peak=24)
    check(h3+trace(s3, (1,)*6), "missing head")
    fake = layout_after(s2, 2, 1, forced_rise=1)
    assert len(fake) == 8 and sum(a >= U for a in fake) == 3
    body = trace(fake, (1,)*6)
    old = counter(fake, -1)
    v = Heads(old+body, old=len(old))
    assert outcome(v, lambda z: history(z, z.pair())) == "accept"
    forged = h2 + planning(s2, 2, 1) + phase(fake) + body
    check(forged, "copy")
    check(forged + "0"*10000, "copy")
    s4 = layout(4, 1)
    old = counter(s4, -1)
    v = Heads(old+trace(s4, (1,)*6), old=len(old))
    assert outcome(v, lambda z: history(z, z.pair())) == "top bit"
    print("t=6, widths 1 and 6 accepted, 7 rejected, forged 8 rejected")


def fragments():
    runs = cuts = bad = 0
    for depth in (1, 2, 3, 6):
        old = (END,)
        for j in range(1, 65):
            last = counter(old, -1)
            extra_rows = planning(old, j, depth)
            new = layout_after(old, j, depth)
            fresh = counter(new, 0)
            assert len(new) == (j+1)*factor(j+1, depth)
            assert new.count(U)+1 == j+1 and new.count(V) == j
            assert len(extra_rows) == len(last)*sweeps(j, depth)
            v = Heads(last+extra_rows+fresh, depth, len(last))
            rise = plan(v, v.pair(), depth)
            assert rise == factor(j+1, depth)-factor(j, depth)
            assert v.lead == len(last+extra_rows)
            assert v.rear == len(extra_rows)
            grow(v, rise)
            assert v.rear == len(last+extra_rows) and v.eof()
            assert v.peak == len(fresh)
            runs += 1
            for n in (0, 1, B-1, B, B+1, len(fresh)-B, len(fresh)-1):
                tail = extra_rows[-len(last):] + fresh[:n]
                v = Heads(tail, depth, len(last))
                assert outcome(v, lambda z: grow(z, rise)).startswith("short")
                assert v.peak <= len(fresh) <= cap(paid(j+1, depth), depth)
                cuts += 1
            if j <= 4:
                for i in range(len(extra_rows)):
                    v = Heads(last + flip(extra_rows, i), depth, len(last))
                    assert outcome(v, lambda z: plan(z, z.pair(), depth)) == "plan"
                    bad += 1
            old = new
    print("fragment plans and growth", runs, "cuts", cuts, "planning flips", bad)


def thresholds():
    endpoints = 0
    for depth in (1, 2, 3, 6):
        previous = 0
        for j in range(1, 129):
            p = paid(j, depth)
            w = j*factor(j, depth)
            assert B*w <= cap(p, depth)
            for t in sorted({2**(j-1)-1, 2**j-2}):
                g = length(t, depth)
                assert g == p+B*w*(rows(j)+t+1)
                assert g > previous
                previous = g
                endpoints += 1
    # A single timer digit per U at unchanged code width would lose
    # the all-word bound already on a legal prefix at the new width.
    j = 64
    prefix_cost = len(HEADER) + B*sum(i*factor(i, 1)*(D**(i+3)+sweeps(i, 1))
                                     for i in range(1, j))
    gap = B*j*factor(j, 1)
    allowance = cap(prefix_cost+gap, 1)
    assert gap > allowance
    print("endpoints", endpoints, "one-slot failure", gap, ">", allowance)
    linear = 0
    for r, payload in product((1, 2, 3, 7, 31, 127), (1, 2, 9, 23)):
        p = r*payload
        b = p+payload
        for j in range(1, 513):
            slots = j+(j-1)//r
            old_slots = (j-1)+max(0, j-2)//r
            assert slots-old_slots == 1+int(j > 1 and (j-1) % r == 0)
            earned = p*(old_slots+3)
            assert b*j <= earned
            assert b*slots <= earned+(earned-1)//r
            linear += 1
    print("linear profile checks", linear)
    previous, spacing = 0, 0
    for j in range(1, 129):
        t = 2*j+3 + (2*j+2)*2**j
        assert j+2 <= (t+1).bit_length()
        assert t-previous > spacing
        previous, spacing = t, t-previous
    print("unit endpoint sparse clock through height 128")


if __name__ == "__main__":
    assert __debug__
    whole()
    hostile()
    fragments()
    thresholds()
