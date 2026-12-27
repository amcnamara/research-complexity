"""Finite integer checks for the hour-four mass estimate. No host assumptions."""

from itertools import combinations_with_replacement, product


def tails(law, alphabet):
    return tuple(sum(t >= a for t in law) for a in range(alphabet + 1))


def transition(left, right, alphabet):
    # Each law has atoms with equal masses, allowing repetitions.
    rows, atoms = len(left), len(left[0])
    x = [tails(law, alphabet) for law in left]
    y = [tails(law, alphabet) for law in right]
    assert all(a <= b for p, q in zip(x, y) for a, b in zip(p, q))
    gap = max(0, max(x[i][a] - y[i + 1][a + 1]
                     for i in range(rows - 1) for a in range(alphabet)))
    pooled = [sum(p[a] - p[a + 1] for p in x) for a in range(alphabet)]
    gains = [sum(q[a + 1] - p[a + 1] for p, q in zip(x[1:], y[1:]))
             for a in range(alphabet)]
    assert sum(gains) == sum(sum(q) - sum(p) for p, q in zip(left[1:], right[1:]))
    count = tight = trimmed = 0
    for subset in range(1, 1 << alphabet):
        labels = [a for a in range(alphabet) if subset >> a & 1]
        mass = sum(pooled[a] for a in labels)
        budget = len(labels) * (atoms + (rows - 1) * gap)
        bound = budget + sum(gains[a] for a in labels)
        assert mass <= bound
        tight += mass == bound
        trimmed += mass < rows * atoms and mass > budget
        count += 1
    return count, tight, trimmed


def check():
    totals = [0] * 3
    cases = 0
    for alphabet, rows, atoms in [(4, 2, 2), (3, 3, 2), (3, 2, 3), (2, 4, 2)]:
        laws = list(combinations_with_replacement(range(alphabet), atoms))
        pairs = [(x, y) for x in laws for y in laws if all(a <= b for a, b in zip(x, y))]
        for columns in product(pairs, repeat=rows):
            left, right = zip(*columns)
            result = transition(left, right, alphabet)
            totals = [x + y for x, y in zip(totals, result)]
            cases += 1
    print("transitions", cases, "lists, tight, partial needing drift", *totals)
    trials = tight = 0
    for length in range(2, 11):
        for path in combinations_with_replacement(range(5), length):
            for step in range(1, length):
                drift = sum(b - a for a, b in zip(path, path[step:]))
                assert drift <= step * 4
                tight += drift == step * 4
                trials += 1
    print("paths with step", trials, "tight", tight)


if __name__ == "__main__":
    check()
