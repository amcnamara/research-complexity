"""Finite controls for sharing a set of transcripts. No asymptotic claim."""
from itertools import product


def transcripts(x):
    a, b, c, d = x
    first = a or b
    return 2 * first + (c and d if first else b or d)


def test_restrictions():
    words = list(product((0, 1), repeat=4))
    # Each of four transcript values selects a different positive function.
    actions = (lambda x: 0, lambda x: 1, lambda x: x[0] and x[3],
               lambda x: x[1] or x[2], lambda x: sum(x) >= 2)
    total = fixed = false_freezes = drops = 0
    for flags in product((0, 1, 2), repeat=4):
        if 2 not in flags:
            continue
        cube = [x for x in words if all(f == 2 or f == z for f, z in zip(flags, x))]
        keys = [transcripts(x) for x in cube]
        pairs = [(i, j) for i, x in enumerate(cube) for j, y in enumerate(cube)
                 if all(a <= b for a, b in zip(x, y)) and sum(y) == sum(x) + 1]
        for rule in product(range(len(actions)), repeat=4):
            out = [actions[rule[k]](x) for x, k in zip(cube, keys)]
            frozen = [actions[rule[keys[0]]](x) for x in cube]
            total += 1
            if len(set(keys)) == 1:
                assert frozen == out
                assert all(out[i] <= out[j] for i, j in pairs)
                fixed += 1
            else:
                false_freezes += frozen != out
                drops += any(out[i] > out[j] for i, j in pairs)
    assert fixed and false_freezes and drops
    print("rules on faces, safe, changed, nonmonotone", total, fixed, false_freezes, drops)


def test_losses():
    cases = tight = boundary = 0
    # Integer counts out of 12 trials. Compare a YES and a NO input.
    for y, z in product(range(13), repeat=2):
        if y <= z:
            continue
        for u, v in product(range(13), repeat=2):
            loss = max(0, y-u) + max(0, v-z)
            remaining = y-z-loss
            assert u-v >= remaining
            tight += u-v == remaining > 0 and loss > 0
            boundary += remaining == 0 and u == v
            cases += 1
    assert tight and boundary
    print("ordered comparisons, tight positive, ties at boundary", cases, tight, boundary)


if __name__ == "__main__":
    test_restrictions()
    test_losses()
