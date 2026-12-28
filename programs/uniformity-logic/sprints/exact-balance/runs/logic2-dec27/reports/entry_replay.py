"""Supervisor replay of the existing DECIDE record and tag tests.

Reduced configurations, two full two-tick segments and a final single tick.
The three seed bits are data. All completion counts refer to external words.
"""
from itertools import product

RUN, WAIT, LAST, FAILED, RETURN0, RETURN1 = range(6)
# Terminal states are absorbing. Codes 6 and 7 and the high padding bit
# are unusable in a stored four-bit configuration.
END = (2, 4, 5)
EXPECTED = (
    (RETURN0, RETURN0, RETURN0),  # early terminal
    (RETURN1, RETURN1, RETURN1),  # second possible value
    (RUN, RUN, FAILED),           # never halts before clipping
    (FAILED, FAILED, FAILED),     # malformed output
    (WAIT, LAST, RETURN1),        # exact final tick
    (WAIT, FAILED, FAILED),      # illegal move
    (WAIT, LAST, FAILED),        # last tick exhausts choice field
    (WAIT, FAILED, FAILED),      # work range exceeded
)


def advance(seed, state, tick):
    if state >= FAILED:
        return state
    if tick == 1:
        return (RETURN0, RETURN1, RUN, FAILED, WAIT, WAIT, WAIT, WAIT)[seed]
    if tick == 3 and seed in (5, 7):
        return FAILED
    if tick == 4 and state == WAIT:
        return LAST
    if tick == 5:
        return RETURN1 if state == LAST and seed == 4 else FAILED
    return state


def defects(seed, trace):
    faults = 0
    for start, stop, before, after in zip((0, 2, 4), END, (RUN,)+trace, trace):
        if before > RETURN1 or after > RETURN1:
            faults += 1
            continue
        state = before
        for tick in range(start+1, stop+1):
            state = advance(seed, state, tick)
        faults += (state != after)
    return faults


def check():
    # The first two valid records contribute opposite signs. Vary the
    # last-tick contribution so the signed sum takes -1, 0, 1.
    counts = [0, 0, 0]
    many = 0
    for seed in range(8):
        unique = []
        for trace in product(range(16), repeat=3):
            bad = defects(seed, trace)
            if bad == 0:
                unique.append(trace)
            many += (bad > 1)
            for j, last in enumerate((-1, 0, 1)):
                sign = {RETURN0: 1, RETURN1: last if seed == 4 else -1}.get(trace[-1], 0)
                for tag in (0, 1):
                    # Even when the branch can pick multiple defects, only
                    # one word is counted per tag. Ignore invalid summaries.
                    counts[j] += bool(bad) or tag < 1+sign
        assert unique == [EXPECTED[seed]]
    assert many > 0
    for length in range(17, 25):
        words = 1 << length
        floor = (2*words)//3
        interval = 8*16**3*2
        assert interval < floor+8 <= words
        for inside, score in zip(counts, (-1, 0, 1)):
            total = floor+8-interval+inside
            assert total == floor+score
            assert (3*total >= 2*words) == (score > 0)
    print("32768 records, 8 unique, multiple defects", many,
          "and 24 signed endpoint comparisons passed")


if __name__ == "__main__":
    check()
