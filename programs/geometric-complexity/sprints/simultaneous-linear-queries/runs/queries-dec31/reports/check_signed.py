"""Exact signed control for physical fan-out, nonzero biases and persistent ties.

The small graph exercises the algebra of one step. It is outside the
asymptotic size and cap hypotheses, so it supplies no query rate.
"""
from collections import Counter
from itertools import combinations, product

# Two x, two y, a spare, then five bits of U. The anchors themselves
# appear in the mixed differences. Directions vary all retained prices.
WORDS = range(1024)
L, R = 5, 10
REST = [w for w in WORDS if w not in (L, R)]
PAIRS = list(product(range(2), range(2, 4)))
GATES = 1 + len(REST) + len(REST) - 1
ZERO = (0, 0, 0)


def atom(w):
    return tuple(int(w == (1 << i) + (1 << j)) - int(w == 1 << i)
                 - int(w == 1 << j) + int(w == 0) for i, j in PAIRS)


# Each comparison has two assigned columns. The reduction tree uses
# only earlier hinge values, so its two raw extraction columns are zero.
NEG = atom(L)
POS = tuple(-v for v in atom(R))
FIXED = [(w, atom(w)) for w in REST if any(atom(w))]


def scores(a, z):
    # Four times the legal objective.
    def entry(w):
        d = a[0] * (w & 1) + a[1] * ((w >> 1) & 1) - (w >> 5)
        return d * (z[0] * ((w >> 2) & 1) + z[1] * ((w >> 3) & 1) - 4 * d)
    return [entry(w) for w in WORDS]


def retained(seed):
    masks = [1 << i for i in range(5)]
    masks += [(1 << i) + (1 << j) for i, j in combinations(range(5), 2)]
    prices = [(seed * (i + 2) + 3*i*i + 5) % 17 - 8 for i in range(15)]
    return [sum(p for p, mask in zip(prices, masks, strict=True) if w & mask == mask)
            for w in range(32)]


def sub(x, y):
    return x[0] - y[0], x[1] - y[1], x[2] - y[2]


def add(x, y):
    return x[0] + y[0], x[1] + y[1], x[2] + y[2]


def graph(s, direction):
    # Three channels carry value, true tangent and a deliberately wrong
    # tangent that discards the second input on every equality.
    ties = 0
    strict = 0

    def gate(x, y):
        nonlocal ties, strict
        if x[0] == y[0]:
            ties += 1
            return x[0], max(x[1], y[1]), x[2]
        strict += 1
        return x if x[0] > y[0] else y

    def wval(w):
        d = direction[w % 32]
        return s[w], d, d

    anchor = gate(wval(L), wval(R))
    # One physical scalar feeds every negative edge and the final bypass.
    layer = [gate(ZERO, sub(wval(w), anchor)) for w in REST]
    while len(layer) > 1:
        new = [gate(layer[i], layer[i+1]) for i in range(0, len(layer)-1, 2)]
        if len(layer) % 2:
            new.append(layer[-1])
        layer = new
    assert strict + ties == GATES
    return add(anchor, layer[0]), strict, ties


def decode(s, wrong=False):
    gap = s[L] - s[R]
    col = NEG if gap < 0 or wrong else POS
    shared = s[R] + max(gap, 0)
    return tuple(gap * col[i] + sum((s[w]-shared)*d[i] for w, d in FIXED)
                 for i in range(4))


def evaluate(values):
    # Exact scalar evaluation with the same anchor, clips and reduction.
    h = max(values[L], values[R])
    return h + max(max(0, values[w] - h) for w in REST)


def run():
    outcomes = Counter()
    spare = [(w >> 4) & 1 for w in range(32)]
    for a in product(range(16), repeat=2):
        for z in [(0, 0), (1, 2), (-1, 2), (1, -2)]:
            s = scores(a, z)
            expected = tuple(x * y for x in a for y in z)
            assert decode(s) == expected
            outcomes["wrong-column"] += int(decode(s, wrong=True) != expected)
            gap = s[L] - s[R]
            outcomes["anchor+" if gap > 0 else "anchor-" if gap < 0 else "anchor="] += 1
            assert max(s) == 0 and s.count(0) == 32
            for direction in (spare, retained(outcomes["prices"])):
                (base, exact, broken), strict, ties = graph(s, direction)
                assert (base, exact) == (0, max(direction))
                assert strict > 0 and ties > 0
                outcomes["wrong-tie"] += int(broken != exact)
                # Two consecutive scales provide a direct ray check.
                for t in (2048, 2049):
                    values = [t*s[w] + direction[w % 32] for w in WORDS]
                    assert evaluate(values) == t*base + exact
                outcomes["directions"] += 1

            # Bias -w at each word is bounded in magnitude by 1023 on
            # every input. Word zero wins uniquely at the base price.
            biased = [s[w] - w for w in WORDS]
            assert max(biased) == 0 and biased.count(0) == 1
            (_, premature, _), _, _ = graph(biased, spare)
            assert premature == 0 < max(spare)
            outcomes["premature"] += 1
            # The biased graph has the correct leading slope even where
            # the optimal word is far from zero and that slope is nonzero.
            # Add the spare price to the base, making the best value one.
            shifted = [s[w] + spare[w % 32] for w in WORDS]
            assert evaluate(shifted) == 1
            vals = [evaluate([t*shifted[w] - w for w in WORDS]) for t in (2048, 2049)]
            assert vals[1] - vals[0] == 1
            assert all(0 <= t-y <= 1023 for t, y in zip((2048, 2049), vals, strict=True))
            outcomes["prices"] += 1

    assert outcomes["wrong-column"] == outcomes["anchor+"] > 0
    assert outcomes["anchor="] and outcomes["anchor-"] and outcomes["wrong-tie"]
    print("physical gates", GATES, "shared negative edges", len(REST))
    print(dict(sorted(outcomes.items())))


if __name__ == "__main__":
    run()
