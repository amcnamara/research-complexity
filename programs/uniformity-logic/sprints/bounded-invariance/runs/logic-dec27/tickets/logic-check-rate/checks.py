"""Finite controls for the fixed-machine rate review. Python 3, assertions on.

Only supplied labelled walks and supplied deterministic tape prefixes are
tested. These counts are separate from the asymptotic proof.
"""

from itertools import product


# Three classes. Mode 0 can always continue. Mode 1 must next read a
# zero, mode 2 a one. The intermediate mode can change the best weight.
STATES = tuple(product(range(3), repeat=2))


def endpoint_scores(word):
    """All defined endpoint maxima for this particular labelled word."""
    scores = {(s, s): 0 for s in STATES}
    for bit in word:
        next_scores = {}
        for (s, (lane, mode)), value in scores.items():
            if mode == (2 if bit == "0" else 1):
                continue
            if bit == "0":
                gain, dest, modes = (1 if lane == 0 else -1), lane, (0, 2)
            else:
                gain, dest, modes = int(mode == 2), (lane + 1) % 3, (0, 1)
            for new_mode in modes:
                pair = (s, (dest, new_mode))
                score = value + gain
                if pair not in next_scores or score > next_scores[pair]:
                    next_scores[pair] = score
        scores = next_scores
    return scores


def frames():
    # Every piece has the same unweighted relation as 0. The two words
    # favor opposite choices in different classes.
    a, b = "00000", "01110"
    high = (a, b, b)
    low = (b, a, a)
    sa, sb = endpoint_scores(a), endpoint_scores(b)
    assert sa.keys() == sb.keys() == endpoint_scores("0").keys()
    assert len(sa) == 12
    assert {sa[p] - sb[p] for p in sa} == {2, -4}

    def word(flags):
        slots = [(high if bit else low)[j % 3] for j, bit in enumerate(flags)]
        return ("10" + "".join(slots[:3]) + "1" + "".join(slots[3:6])
                + "010" + "".join(slots[6:]) + "11")

    cases = {x: endpoint_scores(word(x)) for x in product((0, 1), repeat=9)}
    support = next(iter(cases.values())).keys()
    assert len(support) == 12
    assert all(values.keys() == support for values in cases.values())
    changes = 0
    for x, values in cases.items():
        for pair, val in values.items():
            start = pair[0][0]
            for j in range(3):
                # One class shift before frame one and one between frames.
                lane = (start + 1 + j) % 3
                index = 3*j + lane
                if not x[index]:
                    y = x[:index] + (1,) + x[index+1:]
                    assert cases[y][pair] - val == (2 if lane == 0 else 4)
                    changes += 1
    assert changes == 9216
    print("Three classes, 512 words, 12 endpoint pairs, 9216 strict improvements")


def trace(word):
    """A fixed two-head control. Return the trace from the first cut.

    After initialization each cycle consumes two trailer bits, then
    two more while revealing four or five fresh leader bits.
    """
    tape = "<" + word + ">"
    t = l = 0
    state = "start"
    trace_from_cut = []
    while True:
        if state == "short" or trace_from_cut:
            trace_from_cut.append((state, t, l))
        if tape[l] == ">":
            return trace_from_cut
        if state == "start":
            t, l, state = 1, 1, 10
        elif isinstance(state, int):
            l += 1
            state = state - 1 if state > 1 else "short"
        elif state == "short":
            t += 1
            state = "again"
        elif state == "again":
            t += 1
            state = "long"
        elif state == "long":
            t, l, state = t+1, l+1, "branch"
        elif state == "branch":
            state = "extra" if tape[l] == "1" else "lead"
            l += 1
        elif state == "extra":
            l += 1
            state = "lead"
        elif state == "lead":
            l += 1
            state = "last"
        else:
            assert state == "last"
            t, l, state = t+1, l+1, "short"


def overlap():
    word = "".join("1" if j in (2, 16, 21) else "0" for j in range(1, 30))
    run = trace(word)
    # Cuts at the start and after trailer moves, including the ones that
    # end each two-edge block. Use two spans offset by one four-edge cycle.
    cuts = [0] + [j for j in range(1, len(run)) if run[j][1] > run[j-1][1]]
    tape = "<" + word + ">"

    def record(start):
        points = [run[cuts[j]] for j in range(start, start+9, 2)]
        vertices = tuple((q, tape[t], tape[l]) for q, t, l in points)
        _, t, l = points[0]
        assert l-t == 10
        suffix = tape[t+9:l+1]
        pairs = [(tape[i+1:r+1], tape[j+1:s+1])
                 for (_, i, j), (_, r, s) in zip(points, points[1:])]
        # Length of the recorded string distinguishes the two cases.
        data = tuple(u if len(v) >= 2 else v for u, v in pairs)
        return (l-t, suffix, vertices, data), pairs

    early, a = record(0)
    late, b = record(4)
    assert early == late and a[0][0] != b[0][0]
    assert [len(v) for _, v in a] == [0, 4, 0, 5]
    assert [len(v) for _, v in b] == [0, 5, 0, 5]
    assert run[cuts[0]] == ("short", 1, 11)
    assert run[cuts[4]] == ("short", 5, 15)
    mixed = word[:11] + word[15:]
    new_run = trace(mixed)
    target = run[cuts[12]:]
    # Eight edges of mixed replay instead of twelve. Check the full tail
    # including the final marker, shifted to its new absolute positions.
    join = next(j for j, (_, t, _) in enumerate(new_run) if t == 9)
    assert new_run[join:] == [(q, t-4, l-4) for q, t, l in target]
    assert new_run[-1][2] == len(mixed)+1
    assert mixed[8:] == word[12:]
    print("Overlapping spans, unequal output totals 9 and 10, four trailer moves saved")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    frames()
    overlap()
