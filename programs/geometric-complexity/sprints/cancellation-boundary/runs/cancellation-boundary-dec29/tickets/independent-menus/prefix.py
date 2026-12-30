"""Only the bipartite path summand. Unit of account is a half."""
from collections import Counter
from itertools import product


def peak(values):
    high = max(values)
    return high, tuple(i for i, value in enumerate(values) if value == high)


def forward(row):
    return (max(row),) + tuple(v-row[0] for v in row[1:])


def inverse(changed):
    offsets = (0,)+changed[1:]
    first = changed[0]-max(offsets)
    return tuple(first+x for x in offsets)


def block(rows, tally):
    k = len(rows)
    assert k == 2 and all(len(row) == 3 for row in rows)
    scores = {}
    for b in (0, 1):
        for word in product(range(4), repeat=k):
            scores[b, word] = 2*(1-b) + sum((4*b, *row)[i]
                                            for row, i in zip(rows, word, strict=True))
    top = max(scores.values())
    paths = {key for key, value in scores.items() if value == top}
    changed = [forward(row) for row in rows]
    assert [inverse(y) for y in changed] == rows
    via_changed = [2*(1-b) + sum(max(4*b, y[0]) for y in changed) for b in (0, 1)]
    assert max(via_changed) == top

    # A single disjoint star matching has branch-specific centers in each row.
    # For either branch the second graph prices one leaf by the affine sum
    # read off any corresponding labels of the first witness.
    branch_words = []
    scalars = []
    for b in (0, 1):
        stars = [peak((4*b, *row)) for row in rows]
        scalars.append(2*(1-b)+sum(v for v, _ in stars))
        branch_words.append(tuple(product(*(ties for _, ties in stars))))
    assert scalars == via_changed
    winning = peak(scalars)[1]
    assert paths == {(b, word) for b in winning for word in branch_words[b]}
    tally['inputs'] += 1
    tally['tied branches'] += len(winning) == 2
    tally['tied paths'] += len(paths) > 1
    for pair in product(*branch_words):
        affine = [2*(1-b) + sum((4*b, *row)[j]
                                 for row, j in zip(rows, word, strict=True))
                  for b, word in enumerate(pair)]
        assert affine == scalars and peak(affine) == (top, winning)
        assert all((b, pair[b]) in paths for b in winning)
        tally['first witnesses'] += 1


if __name__ == "__main__":
    tally = Counter()
    for raw in product((-2, 0, 3, 4, 6), repeat=6):
        block([raw[:3], raw[3:]], tally)
    print(dict(tally))
    # Separate the first coordinate and retain only differences.
    # Rows (3,1,2) and (2,0,1) have identical differences, distinct maxima.
    assert forward((3, 1, 2))[1:] == forward((2, 0, 1))[1:]
    assert forward((3, 1, 2))[0] != forward((2, 0, 1))[0]
