"""Adverse tests for the single-request replay argument, at block boundaries."""

from collections import Counter
from itertools import product
from math import gcd

A = 4
E = (1, 0)
Z0 = (0, A-1)
Z1 = (1, A-1)
D = (0, 2)


def q(n):
    return (n-1).bit_length() + 5


def cuts(word, run):
    """Indices just after cyclic occurrences of the run, including overlaps."""
    both = word + word
    return [i for i in range(len(word)) if both.startswith("0"*run, i + len(word) - run)]


def rotate(word, i):
    return word[i:] + word[:i]


def good(word, run):
    return word.startswith("1111") and cuts(word, run) == [0]


def label_zero(word):
    return [(int(b), 0) for b in word[:-1]] + [Z0]


def bits(row):
    return "".join(str(b) for b, _ in row)


def values(row):
    return tuple(sum(block[i] * A**j for j, block in enumerate(row)) for i in (0, 1))


def job(record):
    """Three sweeps using a hardwired validation of one fixed short record."""
    special = [Z1, D] + record[2:]
    return record + special + record * 2, special + record * 3


def run(row, record, complete=False):
    """Check a single proposal and mirrored reads on one growing word.

    This specializes to a fixed legal record in a repetition. 'complete'
    forces the alternative final equality gate for an adverse test.
    """
    tape = row.copy()
    t, p, l = 0, len(row), len(row)
    r = l
    top = r

    def tick(new, paired):
        nonlocal t, p, l, top
        if paired and tape[p] != tape[t]:
            return False
        tape.append(new)
        t += 1
        l += 1
        p += paired
        assert t <= p <= l and l-t == r
        top = max(top, l-t)
        return True

    while True:
        b, x = tape[t]
        if t < 4 and (b, x) != E:
            return "prefix"
        if x == A-1 and b:
            return "sentinel"
        if x not in {0, 1, A-1}:
            return "digit"
        assert tick([Z1, D][t] if t < 2 else (b, x), False)
        if x == A-1:
            break

    s = t
    assert s <= r and p-t == r-s and l-p == s
    if tape[p:l] != [Z1, D] + record[2:]:
        return "invalid"
    assert good(bits(record), q(s)) and record == label_zero(bits(record))
    for _ in range(3):
        for block in record:
            if not tick(block, True):
                return "shadow"
    assert (p-t == r-s) and (top == r)
    if complete:
        return "true request" if t == p else "false request"
    # Scan to the terminal on the newest verified row, rearming P.
    while tape[p] != Z0:
        p += 1
    p += 1
    assert p == l
    if s == r:
        assert tape[t:l] == record
        return "genuine"
    original, emitted = job(record)
    assert t <= r and row[:t] == original
    assert tape[t:l] == row[t:] + emitted
    return "short"


def embedded():
    # A legal short transcript inside a larger admissible word.
    s, r, offset = 16, 131, 4
    word = "1"*(s-q(s)) + "0"*q(s)
    record = label_zero(word)
    original, emitted = job(record)
    assert len(original) == 4*s
    assert good(word, q(s))
    assert run(record, record) == "genuine"
    assert run(record, record, True) == "true request"
    assert run([E]*r, record) == "sentinel"
    # A truncated replay runs into the actual leader's unique Z1.
    for width in range(s+1, 4*s):
        assert run(original[:width], record) == "shadow"

    # At the aligned cut force the desired interval starting at 'offset'.
    # A coprime B covers all residues in one aligned period. A target
    # strictly between B+1 and M is reached with zero carry.
    M = A**r-1
    for pad in product((0, 1), repeat=8):
        aligned = [E]*offset + original + [(b, 0) for b in pad]
        aligned += [E]*(r-len(aligned)-q(r)) + [(0, 0)]*(q(r)-1) + [Z0]
        before = bits(aligned)
        B, X = values(aligned)
        if good(before, q(r)) and gcd(B, M) == 1 and B+1 < X < M:
            break
    else:
        raise AssertionError("missing large lift")
    after = before[:offset] + bits(emitted) + before[offset+len(original):]
    assert good(after, q(r)) and after < before
    for _ in range(offset):
        assert aligned.pop(0) == E
        aligned.append((1, 1))  # one ordinary block, carry stays zero
    assert run(aligned, record) == "short"
    assert run(aligned, record, True) == "false request"
    # Flip just one shadow digit, preserving the measured short row.
    for i in range(s, len(original)):
        damaged = aligned.copy()
        b, x = damaged[i]
        damaged[i] = b, (x+1) % A
        assert run(damaged, record) == "shadow"
    print("embedded", s, r, "offset", offset, "full replay", len(original),
          "overruns rejected", 3*s-1, "damaged", 3*s)


def arcs():
    # Scaled-down anchors. Check every circular join to a binary suffix
    # through length 12, for two possible inputs and outputs.
    count = overlap = broken = 0
    words = ["11110100", "11111100"]
    for b, nxt in product(words, repeat=2):
        assert good(b, 2) and good(nxt, 2)
        alt = "10" + b[2:]
        old = b + alt + b*2
        new = alt + b*2 + nxt
        for length in range(13):
            for tail in product("01", repeat=length):
                rest = "".join(tail)
                large = old + rest
                locations = cuts(large, 4)
                if len(locations) != 1:
                    continue
                cut = locations[0]
                changed = new + rest
                assert cuts(changed, 4) == [cut]
                assert rotate(changed, cut) < rotate(large, cut)
                count += 1
                overlap += rest.startswith("00") and cut == len(old)+2
                # Dropping the first guard can join a preceding long run.
                broken += cuts("0"+changed[1:], 4) != locations
    assert count and overlap and broken
    print("valid joins", count, "overlaps", overlap, "broken without guard", broken)


def arithmetic():
    """Exhaust a scaled clock, with the new digit guard and nontrivial labels."""
    counts = Counter()
    for r in (8, 9):
        M = A**r-1
        launches = {}
        for middle in product("01", repeat=r-6):
            word = "1111" + "".join(middle) + "00"
            if not good(word, 2):
                continue
            base = label_zero(word)
            B, _ = values(base)
            g = gcd(B, M)
            # Scaled divisor cutoff four. Use two binary coefficients.
            H = max(d for d in range(1, 5) if g % d == 0)
            for j in range(H):
                z = next(pair for pair in product((0, 1), repeat=2)
                         if (pair[0]+A*pair[1]) % H == j)
                rec = base.copy()
                for i, digit in enumerate(z, start=4):
                    rec[i] = rec[i][0], digit
                assert B+1 < values(rec)[1] < M
                counts["nonminimal integer"] += z[0]+A*z[1] != j
                launches[tuple(rec)] = M // g
        for initial, period in launches.items():
            row = initial
            carry = 0
            for ticks in range(1, r*period+1):
                bit, digit = row[0]
                carry, out = divmod(digit+bit+carry, A)
                row = row[1:] + ((bit, out),)
                if carry or row[0] != E:
                    continue
                counts["possible"] += 1
                if row[:4] != (E,)*4:
                    counts["bad prefix"] += 1
                    continue
                # Read the first forbidden digit or terminal, including
                # the just appended sentinel if the old row did not end.
                for s, (b, x) in enumerate(row+(Z1,), 1):
                    if x > 1:
                        break
                if (b, x) != Z0:
                    counts["digit or sentinel"] += 1
                elif s < r:
                    assert 4*8 > r  # no successful short transcript
                    counts["early"] += 1
                elif row not in launches:
                    counts["invalid record"] += 1
                else:
                    assert row == initial and ticks == r*period
                    counts["aligned"] += 1
            assert row == initial and carry == 0
            counts["ticks"] += r*period
        counts["records"] += len(launches)
    assert counts["records"] == counts["aligned"]
    assert counts["nonminimal integer"] and counts["early"]
    print("scaled arithmetic", dict(counts))


if __name__ == "__main__":
    assert __debug__
    embedded()
    arcs()
    arithmetic()
