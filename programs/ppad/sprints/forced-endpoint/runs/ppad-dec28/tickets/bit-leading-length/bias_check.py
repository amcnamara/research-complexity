"""Exhaust the small conditional distributions in bias.md.

Each field is an ordered list of constants or signed position names.
Positions have one to three occurrences in the designated fields.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product


def check(rows, colors):
    w = len(rows[0])
    locations = defaultdict(list)
    for i, row in enumerate(rows):
        assert len(row) == w
        for j, entry in enumerate(row):
            if isinstance(entry, tuple):
                locations[entry[0]].append((i, j, entry[1]))
    for copies in locations.values():
        support = {i for i, _, _ in copies}
        assert len(copies) <= 3
        assert len({colors[i] for i in support}) == len(support)

    cases = 0
    for i, row in enumerate(rows):
        variables = sorted({x[0] for x in row if isinstance(x, tuple)})
        expected = sum((Fraction(1, len(locations[x[0]]))
                        for x in row if isinstance(x, tuple)), Fraction(w)) / 2
        trials = total = squares = 0
        for owners in product(*(locations[x] for x in variables)):
            owner = dict(zip(variables, owners))
            hits = sum(a == i for a, _, _ in owners)
            outside = sorted({(colors[a], j) for a, j, _ in owners if a != i})
            owner_total = owner_trials = 0
            for bits in product((0, 1), repeat=len(outside)):
                partial = dict(zip(outside, bits))
                twice_dev_sq = twice_dev = 0
                for own in product((0, 1), repeat=w):
                    state = dict(partial)
                    state.update(((colors[i], j), x) for j, x in enumerate(own))

                    def get(x):
                        if isinstance(x, int):
                            return x
                        a, slot, sign = owner[x[0]]
                        return state[colors[a], slot] ^ sign ^ x[1]

                    score = sum(get(x) == y for x, y in zip(row, own))
                    dev = 2*score - (w + hits)
                    twice_dev += dev
                    twice_dev_sq += dev**2
                    owner_total += score
                    owner_trials += 1
                assert twice_dev == 0
                assert twice_dev_sq <= 4 * (8*w) * 2**w
                cases += 2**w
            # Average over neighbour bits before averaging over owners.
            # The number of outside bits can differ with the chosen owners.
            assert 2*owner_total == owner_trials*(w+hits)
            trials += 1
            total += hits
            squares += hits**2
        assert Fraction(w + Fraction(total, trials), 2) == expected
        assert Fraction(squares, trials) - Fraction(total, trials)**2 <= w
        print("row", i, "slots", w, "mean agreement", expected)
    return cases


def collision():
    # With only one common template the two opposite signs in the
    # same column of different fields cannot both be biased.
    for w in range(1, 9):
        for x, y in product(range(1 << w), repeat=2):
            d = (x ^ y).bit_count()
            opposite = (x ^ y ^ ((1 << w) - 1)).bit_count()
            assert d + opposite == w


if __name__ == "__main__":
    collision()
    print("conditional trials", check([
        [("a", 1), ("a", 0), ("b", 1), ("c", 0), ("d", 0)],
        [("a", 0), ("e", 1), ("e", 1), ("e", 0), 1],
        [("b", 0), 0, ("b", 1), 0, 0],
        [("c", 1), ("d", 0), 1, 0, ("d", 1)],
    ], [0, 1, 1, 1]))
