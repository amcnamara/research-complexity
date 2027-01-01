"""Rational tests of the fixed-padding variant, with two adverse controls."""
from fractions import Fraction as Q
from itertools import combinations, product


def total(terms):
    result = {}
    for factor, row in terms:
        for key, value in row.items():
            result[key] = result.get(key, 0) + factor * value
    return {i: x for i, x in result.items() if x}


def residue(row, pivots):
    while row and (p := max(row)) in pivots:
        row = total([(1, row), (-row[p], pivots[p])])
    return row


def entry(i, j):
    if i == j:
        i = 0
    return {tuple(sorted((i, j))): 1}


def basis(masks):
    # One variable per constant, single or unordered pair of padded coefficients.
    pivots = {}
    for mask in sorted(map(sorted, masks)):
        eq = total([(1, entry(0, 0))] + [(-1, entry(0, i)) for i in mask]
                   + [(1, entry(i, j)) for i, j in combinations(mask, 2)])
        row = residue(eq, pivots)
        if row:
            pivot = max(row)
            pivots[pivot] = total([(Q(1, row[pivot]), row)])
    return pivots


def loss(mask, word):
    j = len(mask & word)
    return (j - 1) * (j - 2) // 2


def fixture():
    # Four bits, one check with repeated occurrences and a second ordinal.
    checks = [((1, 1, 2, 2), 2), ((3, 4), 1)]
    traces = list(product((0, 1), repeat=2))
    bits = [(x, 1-x, y, 1-y) for x, y in traces]
    pin = 9
    labels = {i+1: col for i, col in enumerate(zip(*bits))}
    for i in range(1, 5):
        labels[i+4] = tuple(1-x for x in labels[i])
    labels[pin] = (1,) * len(bits)
    occurrence, ordinal = [], []
    for row, rhs in checks:
        columns = [set() for _ in range(rhs)]
        for o, bit in enumerate(row):
            group = {bit+4}
            for j in range(rhs):
                name = len(labels) + 1
                group.add(name)
                columns[j].add(name)
                labels[name] = tuple(int(w[bit-1] and
                                         sum(w[i-1] for i in row[:o]) == j)
                                     for w in bits)
            occurrence.append(group)
        ordinal.extend(columns)

    copies = {}
    for original in [*range(1, 10), *range(1, 10), pin]:
        name = len(labels) + 1
        labels[name] = labels[original]
        copies[name] = original
    # The remaining 19 labels (one third of the ground set) are fixed fillers.
    assert len(labels) == 38
    words = [{i for i, col in labels.items() if col[b]} for b in range(4)]
    tight = set()

    def insert(base, more):
        tight.add(frozenset(base))
        tight.update(frozenset(base | {j}) for j in more)

    for i in range(1, 5):
        insert({i, i+4}, labels)
    insert({pin}, labels)
    for i, v in copies.items():
        insert({i} if v == pin else {i, v+4 if v <= 4 else v-4}, labels)
    for group in occurrence:
        insert(group, range(1, pin+1))
    incomplete = basis(tight)
    for group in ordinal:
        insert(group, range(1, pin+1))
    assert max(map(len, tight)) <= 19
    assert all(loss(mask, word) == 0 for mask in tight for word in words)
    full = basis(tight)
    relations = [
        total([(1, entry(i, a)) for i in row] + [(-rhs, entry(0, a))])
        for row, rhs in checks for a in range(5)
    ]
    # At least one column relation must become unsupported without ordinals.
    missed = sum(bool(residue(eq, incomplete)) for eq in relations)
    assert missed and all(not residue(eq, full) for eq in relations)

    def form(label):
        v = copies[label]
        if v == pin:
            return [(0, 1)]
        return [(v, 1)] if v <= 4 else [(0, 1), (v-4, -1)]

    pairs = 0
    for i, j in combinations(copies, 2):
        eq = total([(1, entry(i, j))] +
                   [(-x*y, entry(a, b)) for a, x in form(i) for b, y in form(j)])
        assert not residue(eq, full)
        pairs += 1
    print("masks, column relations, copy pairs, failures without ordinals:",
          len(tight), len(relations), pairs, missed)

    # Two signed preferences. The second is chosen AFTER the words.
    # It vanishes at every tight mask but changes sign on the new cube.
    def preferences(mask):
        return (2 * int(pin in mask) - 1,
                loss(mask, words[2]) - loss(mask, words[1]))

    base = tuple((3*a + Q(sum(preferences(m)[j] for m in tight), len(tight))) / 4
                 for j, a in enumerate(preferences({pin})))
    assert base[0] > 0 and base[1] == 0
    eps = Q(1, 10)
    winners = []
    for subset in [set(), {1}, {3}, {1, 3}]:
        h = [(1-eps)*a + eps*b for a, b in zip(base, preferences(subset))]
        assert h[0] > 0
        # Each sign uses the pair of coefficients h+ and h-.
        offsets = {z: sum(max(0, u)*(1-v) + max(0, -u)*v for u, v in zip(h, z))
                   for z in traces}
        winners.append({z for z in traces if offsets[z] == 0})
    assert all(winners) and not set.intersection(*winners)
    print("post-selection switch, minimizers by test:", [sorted(w) for w in winners])


if __name__ == "__main__":
    fixture()
