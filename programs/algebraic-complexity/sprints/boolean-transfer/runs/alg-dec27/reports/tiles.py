"""Finite checks of the hidden-pair counting and first-difference argument."""
from itertools import product
from collections import Counter

Q = 3
pairs = list(product(range(Q), repeat=2))


def offset(x):
    return (x[1] - x[0]) % Q


def extension(guessed, x):
    return [y for y in pairs if y not in guessed and offset(y) == offset(x)]


def prefixes():
    checks = 0
    for subset in range(1 << len(pairs)):
        guesses = [e for j, e in enumerate(pairs) if subset >> j & 1]
        cost = spoiled = 0
        for x in pairs:
            cost += guesses.index(x) + 1 if x in guesses else len(guesses)
            spoiled += x in guesses or 2 * len(extension(guesses, x)) < Q
            checks += 1
        assert 2 * cost >= len(pairs) * len(guesses)
        assert spoiled <= 3 * len(guesses)
        assert spoiled <= 6 * cost // len(pairs)
    return checks


def split(hidden, seed):
    # Queries repeat and change sites based on earlier answers.
    history, whole, read = [], set(), [set() for _ in hidden]
    for t in range(1 + seed % 8):
        j = (t + seed + sum(history)) % len(hidden)
        if (seed + t + sum(history)) % 13 == 0:
            whole.add(j)
            history.append(2 + pairs.index(hidden[j]))
        else:
            x = pairs[(seed + 5 * t + sum(history)) % len(pairs)]
            read[j].add(x)
            history.append(int(hidden[j] == x))
    choices, visible = [], []
    for i, x in enumerate(hidden):
        a = extension(read[i], x)
        if i in whole or x in read[i] or 2 * len(a) < Q:
            choices.append([x])
            visible.append(("fixed", x))
        else:
            choices.append(a)
            visible.append(("free", offset(x)))
    return (tuple(history), tuple(visible)), choices


def fibers():
    checks = 0
    for seed in range(32):
        counts = Counter()
        sizes = {}
        for hidden in product(pairs, repeat=3):
            key, choices = split(hidden, seed)
            counts[key] += 1
            assert all(x in a for x, a in zip(hidden, choices))
            size = len(choices[0]) * len(choices[1]) * len(choices[2])
            assert sizes.setdefault(key, size) == size
            checks += 1
        assert counts == sizes
    return checks


def filter_controls():
    # Two internal tables of cap two. For Q=3 the positive-support
    # transform through size two uses the six nonempty legal subsets.
    masks = range(1, 7)
    for u, v in product(range(1, 8), repeat=2):
        actual = sum((a & u == u) and (b & v == v)
                     for a, b in product(masks, repeat=2)) % 2
        assert actual == (max(u.bit_count(), v.bit_count()) <= 2)
    columns = set()
    for stage in range(2):
        for i, j in product(range(3), repeat=2):
            value = 0
            for a, b in product(masks, repeat=2):
                hit = (stage == 0 and i == 0) or (stage == 1 and i > 0)
                if i == j and hit:
                    value ^= (a >> i) & (b >> i) & 1
                # On an earlier diagonal, the second answer can be arbitrary.
                if stage == 1 and i == j == 0:
                    value ^= (a & 1) & ((b >> 1) & 1)
            if i != j:
                assert value == 0
            elif (i == 0) == (stage == 0):
                assert value == 1
                columns.add(i)
    assert len(columns) == 3
    return len(columns)


if __name__ == "__main__":
    print("prefix-label cases", prefixes())
    print("adaptive transcripts with multiplicity", fibers())
    print("distinct diagonal columns", filter_controls())
