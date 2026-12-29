"""Replay the conditional count on a small layout of names.

This checks the combinatorics only. The 32 abstract choices are gate
indices for the counting lemma, without a prefix or a suffix.
"""
from itertools import permutations, product

K = 5
W = 6
G = range(1 << K)
Q = {5, 11, 29}  # possible coordinates of all concentrated names together
CONTROLS = tuple(product(range(2), repeat=2))


def dominant(g, other, flip):
    # Three of four marked bits. The final (unmarked) bit of either
    # selector may still affect the name.
    return ((((g >> 2) << 3) | ((g & 1) << 2) | ((other & 1) << 1)) ^ flip)


def rest(g, bit, flip):
    # The fourth marked bit and one control printed twice.
    return (((g >> 1) & 1) << 5 | (17*bit)) ^ flip


def fields(g, other, i, controls):
    a, b = controls
    return [dominant(g, other, 9+13*i), dominant(other, g, 22-13*i),
            rest(g, a, 3+i), rest(other, b, 4-i), 30]


def common(other, i):
    return Q.union(*(set(fields(g, other, i, c)[1:]) for g in G for c in CONTROLS))


def actual(g, other, i):
    return Q.union(*(set(fields(g, other, i, c)) for c in CONTROLS))


def occurrences(g):
    # Ten positions and two records per position. Each of the 64
    # record indices is charged exactly ten times over all gates.
    return [(2*g, 2*((g+j) % 32)+1) for j in range(2*K)]


def score(g, other, i):
    reads = actual(g, other, i)
    return sum(x not in reads or y not in reads for x, y in occurrences(g))


def counts():
    for r in range(1 << W):
        assert sum(r in pair for g in G for pair in occurrences(g)) == 2*K
    total = tightest = 0
    for i, other in product(range(2), G):
        shared = common(other, i)
        tightest = max(tightest, len(shared))
        missing = 0
        for g in G:
            if g == other:
                continue
            seen = actual(g, other, i)
            assert len(seen - shared) <= 1
            assert seen <= set(range(1 << W))
            missing += score(g, other, i)
        bound = (len(G) - 1) * (2*K) - (2*W + 4)*len(shared)
        assert missing >= bound > 0
        total += missing
    scores = [score(g, h, 0) + score(h, g, 1) for g, h in permutations(G, 2)]
    assert total == sum(scores)
    print("largest common set", tightest, "total missed", total, "tuples", len(scores),
          "maximum simultaneous score", max(scores))


def adverse():
    # If a single varying control is allowed in the dominant field,
    # it can hit the whole pair as the controls vary.
    for g in G:
        pair = {2*g, 2*g+1}
        assert {2*g+c for c in (0, 1)} == pair
        assert all(len(pair - {2*g+c}) == 1 for c in (0, 1))


if __name__ == "__main__":
    adverse()
    counts()
