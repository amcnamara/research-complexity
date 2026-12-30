"""Preselected groups and all local matching types on eight labels."""
from itertools import combinations, permutations, product

I = range(8)
PREFIX = frozenset(range(4))
TARGET = frozenset(I)-PREFIX
GROUPS = (frozenset(range(4)), frozenset(range(4, 8)))
LOCAL = ((0, 1), (2, 3))


def orders(row, match, left):
    own = row//4
    labels = LOCAL[own]
    variable = sorted(TARGET - (match if left else set()))
    seen = set()
    total = 0
    for values in product((1, 2), repeat=len(variable)):
        length = dict(zip(variable, values, strict=True))
        after = {(k, j): k in labels[:length.get(j, 0)] for k, j in product(PREFIX, TARGET)}
        assert all(not v or row in GROUPS[k//2] for (k, _), v in after.items())

        def tight(chosen):
            return all((j in chosen) <= (k in chosen) if v else
                       (k in chosen) <= (j in chosen) for (k, j), v in after.items())

        assert tight(match if left else frozenset(I))
        cells = []
        for j in variable:
            prior = {k for k in TARGET if (length.get(k, 0), k) < (length[j], j)}
            source = {k for k in PREFIX if after[k, j]}
            chosen = prior | source
            assert j not in chosen
            assert tight(chosen) and tight(chosen | {j})
            if left:
                assert match <= chosen
            cells.append(frozenset(source))
            total += 1
        signature = tuple(cells)
        assert signature not in seen
        seen.add(signature)
    return total


def dummies():
    tests = 0
    for size in range(5):
        for frozen in combinations(I, size):
            reserve = sorted(set(I)-set(frozen))[:3]
            assert len(reserve) == 3
            for k in range(4):
                for active in combinations(reserve, k):
                    for images in permutations(TARGET, k):
                        assignment = dict(zip(active, images))
                        for j, l in combinations(TARGET, 2):
                            h = next(i for i in reserve if assignment.get(i) not in (j, l))
                            base = {assignment[h]} if h in assignment else set()
                            assert base <= TARGET-{j, l}
                            # The pure-pair alternating sum cancels each extra incidence.
                            points = [base | extra for extra in (set(), {j}, {l}, {j, l})]
                            for pair in combinations(TARGET, 2):
                                values = [int(set(pair) <= x) for x in points]
                                assert values[0]-values[1]-values[2]+values[3] == int(pair == (j, l))
                            tests += 1
    return tests


if __name__ == "__main__":
    n = sum(orders(i, frozenset() if m is None else {m}, left)
            for i, m, left in product(I, [None]+sorted(TARGET), (False, True)))
    print("target increments", n, "dummy tests", dummies())
