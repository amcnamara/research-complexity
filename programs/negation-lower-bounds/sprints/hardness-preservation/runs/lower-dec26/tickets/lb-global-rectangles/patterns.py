"""Exhaust the two pattern tables on three physical coordinates."""
from itertools import product


def cases():
    universe = range(8)
    for positive in range(1, 1 << 8):
        xs = [x for x in universe if positive >> x & 1]
        admissible = [y for y in universe if all(x & ~y for x in xs)]
        for take in range(1, 1 << len(admissible)):
            yield xs, [y for j, y in enumerate(admissible) if take >> j & 1]


def check():
    tested = 0
    full = 7
    for (xs, ys), left in product(cases(), range(8)):
        right = full ^ left
        pos = {x & left for x in xs}
        neg = {(~y) & right for y in ys}
        clauses = {p: {(~y) & right for y in ys if not p & ~y} for p in pos}
        assert all(family <= neg for family in clauses.values())

        def test(z):
            return any(not p & ~z and all(z & q for q in clauses[p])
                       for p in pos)

        assert all(test(x) for x in xs)
        assert not any(test(y) for y in ys)
        tested += 1
    print(f"patterns: {tested} signed families and splits")


if __name__ == "__main__":
    check()
