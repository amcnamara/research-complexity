"""Finite controls for the supervisor's padding argument. No circuit search."""

from itertools import combinations, product


def gate_control():
    # C(x,z) = x1. Two NOT inputs u, v are read in this order.
    def wires(x, z, freeze=None):
        a, p, c, d = x
        u = z and ((a and c) or (a and d) or (c and d))
        nu = not (u if freeze is None else freeze[0])
        v = (z or p) and nu
        nv = not (v if freeze is None else freeze[1])
        out = (a and u) or (a and v) or (a and nu and nv)
        return (u, v), out

    def odd_cut(x, z, word):
        inputs, bit = wires(x, z, word)
        for signal, guess in reversed(list(zip(inputs, word))):
            bit = (signal and bit) if guess else (signal or bit)
        return bit

    cube = list(product((0, 1), repeat=4))
    words = sorted({wires(x, z)[0] for x in cube for z in (0, 1)})
    assert words == [(0, 0), (0, 1), (1, 0)]
    band = [x for x in cube if 2 <= sum(x) <= 3]
    totals = dict.fromkeys(band, 0)
    gap = []
    for z in (0, 1):
        ranks = {}
        for x in cube:
            word, answer = wires(x, z)
            assert answer == x[0]
            ranks[x] = words.index(word)
            cuts = [odd_cut(x, z, t) for t in words]
            assert cuts == [word > t or (word == t and answer) for t in words]
            assert sum(cuts) == ranks[x] + answer
            if x in band:
                totals[x] += sum(cuts)
        gap.append(max(ranks[x] for x in band if not x[0])
                   - min(ranks[x] for x in band if x[0]))
    no = max(totals[x] for x in band if not x[0])
    yes = min(totals[x] for x in band if x[0])
    assert (gap, no, yes) == ([1, 1], 3, 4)
    # A single NOT on x2 with output (x1 AND x2) OR (x1 AND NOT x2).
    ties = {x: 2 * (x[1] + x[0]) for x in band}
    assert max(ties[x] for x in band if not x[0]) == min(ties[x] for x in band if x[0])
    print("Individual rank gaps", gap, "pooled no/yes scores", no, yes)


def weight_control():
    # Enumerate every possible set of weight boundaries. The ranks of
    # consecutive attained words differ by one, regardless of skipped codes.
    tests = 0
    for n in range(1, 7):
        for m in range(7):
            for k in range(n + m + 1):
                for jumps in combinations(range(1, n + m + 1), k):
                    h = [sum(t <= w for t in jumps) for w in range(n + m + 1)]
                    sums = [sum(h[w:w + m + 1]) for w in range(n + 1)]
                    for a, b in combinations(range(n + 1), 2):
                        assert 0 <= sums[b] - sums[a] <= (b - a) * k
                        if (b - a) * k <= m:
                            assert sums[b] < sums[a] + m + 1
                        tests += 1
    print("Ordered weight interval checks", tests)


if __name__ == "__main__":
    gate_control()
    weight_control()
