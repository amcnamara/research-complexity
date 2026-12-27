"""Unit-step counter, first-success sweep, and binary-fraction subroutines.

The calling test harness arranges each initial bracket and the enabled bits.
The local table does not choose a bracket, read a position or use a clock.
"""
from collections import Counter, deque
from itertools import product

ALPHABET = ".01ab*XLR<+-!~AB;"
STATES = ("request", "carry", "back", "overflow", "left", "boundary", "scan", "test",
          "skip", "miss", "read")
HALT = ("found", "timeout", "zero", "one", "invalid")


def transition(q, s, coin):
    def go(nxt=q, move=1, out=s):
        return nxt, out, move

    if q == "request":
        if s == "X":
            return go("timeout", 0)
        if s == "*":
            return go("carry", -1)
    if q == "carry":
        if s == "0":
            return go("back", 1, "1")
        if s == "1":
            return go("carry", -1, "0")
        if s == "a":  # marked high bit
            return go("back", 1, "b")
        if s == "b":
            return go("overflow", 1, "a")
        return go(move=-1)
    if q in ("back", "overflow"):
        if s == "*":
            return go("left", 1, "X" if q == "overflow" else "*")
        return go()
    if q == "left":
        return go("boundary") if s == "L" else go()
    if q == "boundary":
        return go("scan") if s == "-" else go()
    if q == "scan":
        if s == "R":
            return go("miss", -1)
        return go("test") if s == "<" else go()
    if q == "test":
        if s == "+":
            return go("test" if coin else "skip")
        if s == "-":
            return go("found", 0, "!")
    if q == "skip":
        return go("scan") if s == "-" else go()
    if q == "miss":
        return go("request", 0) if s in "*X" else go(move=-1)
    if q == "read":
        if s == ";":
            return go("zero", 0)
        if s in "AB":
            bit = int(s == "B")
            if bit == coin:
                return go()
            return go("one" if coin < bit else "zero", 0)
    return go("invalid", 0)


def close():
    table = {}
    for q, s in product(STATES, ALPHABET):
        a, b = (transition(q, s, coin) for coin in (0, 1))
        for r, t, m in (a, b):
            assert r in STATES + HALT and t in ALPHABET and m in (-1, 0, 1)
        assert (a != b) == ((q == "test" and s == "+") or
                            (q == "read" and s in "AB"))
        table[q, s] = a, b
    return table


TABLE = close()
stats = Counter()


def run(tape, pos, q, source, guard):
    """Instrumentation, never supplied to transition()."""
    edits, choices, carries, missed = set(), set(), Counter(), 0
    calls = steps = moves = 0
    while q not in HALT:
        assert 0 <= pos < len(tape) and steps < guard
        s = tape[pos]
        pair = TABLE[q, s]
        if q == "carry" and s in "01ab":
            carries[pos] += 1
        if q == "scan" and s == "R":
            missed += 1
        if pair[0] == pair[1]:
            q, out, m = pair[0]
        else:
            calls += 1
            choices.add(pos)
            q, out, m = pair[source()]
        if s != out:
            edits.add(pos)
            tape[pos] = out
        pos += m
        moves += abs(m)
        steps += 1
    assert q != "invalid"
    stats["local steps"] += steps
    stats["unit moves"] += moves
    stats["genuine choices"] += calls
    return q, pos, edits, choices, carries, missed


def layout(q, j, locations, left, right, D, extra=4):
    """One slot per index including both sentinels. Blank padding on gaps."""
    width = (j+extra)*q
    assert len(locations) == j and locations[-1] <= left < right
    assert sorted(locations) == locations and locations[0] == -1
    assert right <= 2**D
    slots = Counter(locations)
    slots[-1] += extra
    tape, bits, first = [], [], {}
    for x in range(-1, 2**D + 1):
        start = len(tape)
        for _ in range(slots[x]*q):
            bits.append(len(tape))
            tape.append("a" if len(bits) == 1 else "0")
        tape.extend("." * (width-q*slots[x]))
        if x == locations[-1]:
            base = len(tape)
            tape.append("*")
        else:
            tape.append(".")
        tape.append("L" if x == left else "R" if x == right else "~")
        tape.append("<")
        first[x] = len(tape)
        tape.extend("+"*(D+1))
        tape.append("-")
        tape.extend("....")
        assert len(tape)-start == width+D+9
    assert len(bits) == width
    return tape, bits, base, first


def scripted(q, j, locations, l, r, D, extra, misses, at):
    tape, bits, base, first = layout(q, j, locations, l, r, D, extra)
    cap = 2**len(bits)
    complete = min(cap, misses)
    interior = r-l-1
    coin = deque([0]*(complete*interior))
    if misses < cap:
        assert l < at < r
        coin.extend([0]*(at-l-1)+[1]*(D+1))
    result, pos, edits, sites, carries, lost = run(
        tape, base, "request", coin.popleft, 5*len(tape)*(cap+1))
    assert not coin and lost == complete
    if misses == cap:
        assert result == "timeout" and tape[base] == "X" and pos == base
        assert edits == set(bits) | {base}
    else:
        assert result == "found" and pos == first[at]+D+1
        assert edits <= set(bits) | {base, pos}
    inc = min(misses+1, cap)
    assert (tape[base] == "X") == (inc == cap)
    assert int("".join("1" if tape[i] in "1b" else "0" for i in bits), 2) == inc % cap
    for k, loc in enumerate(reversed(bits)):
        assert carries[loc] == inc // (2**k)
    if complete:
        assert all(first[x] in sites for x in range(l+1, r))
    assert not (sites & edits)
    stats["counter and offer scripts"] += 1


def counters():
    # Scaled radices, with the same four extra groups as the proof.
    for q, depth in ((1, 6), (2, 3)):
        for j in range(1, depth+1):
            D = q*j
            for target in (0, 2**D//3, 2**D-1):
                bases = []
                for s in range(j):
                    B = 2**(D-s*q)
                    bases.append((target//B)*B-1)
                l, r = bases[-1], bases[-1]+2**q+1
                cap = 2**((j+4)*q)
                for misses in (0, cap//2, cap-1, cap):
                    scripted(q, j, bases, l, r, D, 4, misses, target)
    # Empty active bracket, displaced left endpoint, and extra sparse digits.
    scripted(2, 2, [-1, 14], 16, 17, 6, 4, 2**12, None)
    scripted(2, 3, [-1, 47, 59], 61, 64, 6, 4, 7, 63)
    scripted(1, 4, [-1, 127, 191, 223], 224, 241, 8, 4, 255, 239)
    # Actual q = 9 and D = 9 from d = 1, without unrolling a huge timeout.
    for x in (0, 255, 511):
        scripted(9, 1, [-1], -1, 512, 9, 4, 2, x)


def fractions():
    for length in range(1, 6):
        for word in product((0, 1), repeat=length):
            tape = list("".join(("B" if b else "A")+"A" for b in word)+";")
            total = 0
            for tosses in product((0, 1), repeat=2*length):
                result, _, edits, _, _, _ = run(tape, 0, "read", iter(tosses).__next__, len(tape)+1)
                assert result in ("zero", "one") and not edits
                total += int(result == "one")
                stats["fraction paths"] += 1
            assert total == int("".join(str(x)+"0" for x in word), 2)
            stats["fraction fields"] += 1


if __name__ == "__main__":
    counters()
    fractions()
    print("nonterminal state-symbol pairs", len(TABLE))
    for item in sorted(stats):
        print(item, stats[item])
