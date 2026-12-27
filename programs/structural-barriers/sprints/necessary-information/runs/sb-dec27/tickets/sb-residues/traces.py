"""Check the three binary prefix matrices and the sharp antichain pattern."""

from itertools import combinations, product
from math import comb


def independent(cols):
    basis = {}
    for c in cols:
        while c:
            hi = c.bit_length()
            if hi not in basis:
                basis[hi] = c
                break
            c ^= basis[hi]
        else:
            return False
    return True


def prefixes(d):
    at_zero = [1 << i for i in range(d)]
    at_one = [sum((comb(j, i) % 2) << j for j in range(i, d)) for i in range(d)]
    count = 0
    for a, b in product(range(d + 1), repeat=2):
        c = d - a - b
        if c >= 0:
            assert independent(at_zero[:a] + at_one[:b] + at_zero[::-1][:c])
            count += 1
    return count


def obstruction(q):
    m = q + 2
    pairs = set(combinations(range(m), 2))
    traces = [{p for p in pairs if i in p} for i in range(m)]
    for s in traces:
        assert min(len(s), len(pairs - s)) > q
    for s, t in combinations(traces, 2):
        assert s - t and t - s
    return len(traces)


if __name__ == "__main__":
    print("binary prefix ranks", sum(prefixes(d) for d in range(1, 33)))
    print("incomparable traces", [obstruction(2**b) for b in range(1, 7)])
