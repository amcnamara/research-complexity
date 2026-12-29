"""Budget checks for the two fixed families in budgets.md.

Tree costs, never endpoint search. Q indices, alpha (wide) and dummy
are distinct types. A canonical transcript includes each completed
reply again on a hit. A failing child charges its actual attempt.
"""

from functools import cache


def raw_chain(k):
    # 2**k levels. At each a 2-bit name and one gate in each row.
    levels = 1 << k
    successful = 2 + 3
    local_max = 2 + 3 * successful
    # The last index never has a real next key, so it has only dummy calls.
    # A rejection two levels from the bottom may use the last valid
    # reply three times. This is the most expensive terminal run.
    if levels >= 2:
        terminal = 2 * (levels - 2) + local_max
    else:
        terminal = successful
    measured = successful
    for _ in range(1, levels):
        measured = max(local_max, 2 + measured)
    assert measured == terminal

    # With fixed mandatory child slots these widths are compulsory.
    width = successful
    for _ in range(1, levels):
        width = 2 + 3 * width
    assert width == 6 * 3 ** (levels - 1) - 1
    assert width >= 3 ** (levels - 1)
    print("chain", levels, "answer", successful, "local cap", local_max,
          "terminal", terminal, "binary length of slot width", width.bit_length())


def ends(i, d):
    # Right endpoints of all aligned dyadic intervals containing i.
    m = 1 << d
    return sorted({((i >> s) + 1) << s for s in range(d)} - {m}, reverse=True)


def dyadic(d):
    m = 1 << d
    g = d + 1
    good = 3 + 3 * g
    dummy, wide = -1, -2
    succ = [1, 1, 3, 3, 4, 5, 6, 7]
    pred = [0, 0, 4, 3, 4, 5, 6, 7]
    assert pred[0] == 0 != succ[0] and pred[succ[0]] == 0
    assert [x for x in range(1, 8)
            if (pred[succ[x]] == x) != (succ[pred[x]] == x)] == [1]

    def row(i, x):
        out = [wide if x == 2 else dummy]
        if x == 3:
            out += ends(i, d)
        elif x == 4 and i+1 < m:
            out.append(i+1)
        return out + [dummy] * (g - len(out))

    @cache
    def maxima(i, seen):
        # Maximize bit cost and wide visits separately. The only calls
        # able to suspend this frame for more than their reply length
        # are uncached Q children. Every completed Q visits only dummy.
        best = visits = 0
        for x in range(8):
            held = seen
            bits, big = 3, 0
            for y in (x, succ[x], pred[x]):
                for j in row(i, y):
                    if j == dummy:
                        bits += 1
                    elif j == wide:
                        bits += m
                        big += 1
                    else:
                        assert i < j < m
                        if not (held >> j) & 1:
                            # Keep only future cached indices. At a new
                            # Q choose a failing verification, or complete
                            # its unique valid reply and continue here.
                            child, count = maxima(j, held >> (j+1) << (j+1))
                            best = max(best, bits+child)
                            visits = max(visits, big+count)
                            held |= 1 << j
                        bits += good
            # Only rejected centers can terminate this frame as a failure.
            if x != 1:
                best, visits = max(best, bits), max(visits, big)
        return best, visits

    cap, fat = maxima(0, 0)
    assert cap >= good and fat <= d + 1
    assert cap <= m*(3 + 3*g*good) + (d+1)*m
    # The negative trial at 2 reads row 4 before row 3. Each signed
    # prefix reaches the next index before any jump has been evaluated.
    charged = 0
    for i in range(m):
        assert row(i, 2).count(wide) == 1
        assert not any(j >= 0 for j in row(i, 2))
        assert [j for j in row(i, pred[2]) if j >= 0] == ([i+1] if i+1 < m else [])
        charged += m + 3
    assert 2 * charged <= cap * (cap+1)
    if d >= 8:
        assert charged > cap
    print("dyadic", m, "answer", good, "terminal", cap,
          "wide visits", fat, "signed name bits at least", charged)


if __name__ == "__main__":
    for k in [0, 1, 2, 4, 8, 12]:
        raw_chain(k)
    for depth in range(3, 10):
        dyadic(depth)
