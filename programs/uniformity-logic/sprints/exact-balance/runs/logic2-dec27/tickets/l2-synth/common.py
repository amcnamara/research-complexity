"""Check a single optimal-width transition rule against every permitted readout."""
from bisect import bisect_right
from itertools import combinations
from math import isqrt

from profile import endpoints, sizes, width


def eligible(s):
    if s < 128 or s % 2 == 0:
        return False
    unit = 1 << (s.bit_length() - 1)
    return 9*unit < 8*s < 10*unit


def encoder(d, m):
    """Return number of states and loop destination, independent of the test language."""
    k = isqrt(m // d) // 2 * 2
    if k == 0:
        return 1, 0
    if k == 2:
        # One peak at 4d. A copy can only match trailing zeros.
        peak = 4*d
        return (peak+1, 0) if m-peak <= peak else (peak+2, peak+1)
    if k == 4:
        # The only two peaks are 4d,16d. There are 4d initial zeros.
        return (12*d, 0) if m-16*d < 12*d else (16*d+2, 16*d+1)
    if any(eligible(s) for s in (k-3, k-1, k+1)):
        return m+1, m
    peak = d*k*k
    g, h = 4*d*(k-1), 4*d*(k-3)
    if m-peak < g:
        return peak+1-h, peak+1-h-g
    return peak+2, peak+1


def check():
    d, last = 262, 170
    end = d*last*last
    optional = tuple(filter(eligible, range(last)))
    cases = loops = 0
    for length in range(len(optional)+1):
        for extras in combinations(optional, length):
            ones = sizes(d, last, extras)
            events = endpoints(ones, end)
            starts = set(events)
            for k in range(2, last+1, 2):
                peak = d*k*k
                starts.update((peak, peak + (4*d+1 if k == 2 else 4*d*(k-1))))
            # Include both ends of every range of constant optimal counts
            # and fixed encoder branch. Identity through m uses m+1 labels,
            # so its bit width between these ends follows by monotonicity.
            stops = sorted({x for x in starts if x <= end} | {end+1})
            for a, b in zip(stops, stops[1:]):
                if a in events:
                    optimum = events[a]
                for m in (a, b-1):
                    states, entry = encoder(d, m)
                    assert 0 <= entry < states <= m+1
                    assert width(states) == width(optimum), (m, extras, states, optimum)
                    cases += 1
                # Directly match both supports of the proposed return at
                # the largest horizon. Include the entire overlap.
                if states <= m:
                    gap = states-entry
                    left = [v+gap for v in ones if entry <= v <= m-gap]
                    right = ones[bisect_right(ones, states-1):bisect_right(ones, m)]
                    assert left == right, (m, extras, entry, states)
                    loops += 1
    print("common widths at endpoints", cases, "nonempty return tests", loops)


if __name__ == "__main__":
    check()
