"""Finite checks of conditional directed gaps, cut envelopes and signed tests."""
from itertools import combinations_with_replacement, permutations, product


def truth(x):
    a, b = x & 1, (x >> 1) & 1
    return 0, 1, a, b, a & b, a | b


def cost(pairs, price):
    # Unnormalized. Constants and input wires cost zero.
    return max(sum(truth(x)[j]-truth(z)[j] for x, z in pairs)
               for j in range(4 if price == 0 else 6))


def transport():
    # A letter encodes a word on two bits and one prescribed label.
    sides = list(combinations_with_replacement(range(8), 3))
    group = list(permutations(range(3)))
    index = {(x, z): (2*(x >> 2)+(z >> 2), (x % 4, z % 4))
             for x in range(8) for z in range(8)}
    cases = strict = repaired = need = 0
    for left, right in product(sides, repeat=2):
        raw = list(zip(left, right, strict=True))
        high = cost(raw, 1)
        low = cost(raw, 0)
        values = []
        for perm in group:
            cells = [[], [], [], []]
            for k in range(3):
                label, pair = index[left[k], right[perm[k]]]
                cells[label].append(pair)
            values.append(sum(cost(cell, 0) for cell in cells))
        # Check even without sampling error here. In two bits the
        # price-one tests already include every increasing predicate.
        assert low <= min(values) <= high
        cases += 1
        strict += min(values) < high
        repaired += max(values) > high
        need += min(values) > low
    print("labelled pairs, strict slack, adverse pairings, strict cost increase among permutations", cases, strict, repaired, need)


def envelope():
    # Two possible votes per cell, averaged in units of one half.
    # Offsets may force a threshold to be identically true or false.
    choices = [(a, b, c) for a, b in ((2, 2), (2, 3), (3, 3))
               for c in (-1, 0, 1)]
    total = tails = errors = 0
    for layout in product(choices, repeat=4):
        for word in range(4):
            row = truth(word)
            z = [row[a]+row[b]+c for a, b, c in layout]
            top = max(min(z[:2]), min(z[2:]))
            clipped = max(0, min(2, top))
            for t in (1, 2):
                bits = [row[a]+row[b] >= t-c for a, b, c in layout]
                assert (clipped >= t) == (all(bits[:2]) or all(bits[2:]))
                tails += 1
            # A separate adverse sample at each entry. Check the first
            # row and second column for each possible true label.
            for pick in (0, 1):
                observed = [2*row[cell[pick]]+cell[2] for cell in layout]
                estimate = max(0, min(2, max(min(observed[:2]), min(observed[2:]))))
                for indices in ((0, 1), (2, 3)):
                    a = min(2, min(z[i] for i in indices))
                    assert a <= estimate+max(0, *(z[i]-observed[i] for i in indices))
                for indices in ((0, 2), (1, 3)):
                    b = max(0, max(z[i] for i in indices))
                    assert estimate <= b+max(0, *(observed[i]-z[i] for i in indices))
                errors += 4
            total += 1
    print("tables at words, threshold cuts, clipped one-sided errors", total, tails, errors)


def signed():
    total = cuts = 0
    for n in range(1, 5):
        for x in range(1 << n):
            w = x.bit_count()
            for f in (0, 1):
                for outside in (0, 1):
                    hits = 0
                    for t in range(1, n+2):
                        layer = t-1
                        if w == layer:
                            for i in range(n):
                                xi = (x >> i) & 1
                                assert (w-xi >= layer) == (not xi)
                        value = f if w == layer else outside
                        answer = w >= t or (w >= layer and value)
                        assert answer == (w+f >= t)
                        hits += answer
                        cuts += 1
                    assert hits == w+f
                    total += 1
    print("signed output assignments with off-layer alternatives, cuts", total, cuts)

    # Weights and arbitrary signed outputs on three equally likely atoms.
    n, low, high = 6, 2, 4
    left = list(combinations_with_replacement(product(range(high+1), (0, 1)), 3))
    right = list(combinations_with_replacement(product(range(low, n+1), (0, 1)), 3))
    def scores(l, sign):
        a = [w+(f ^ sign) for w, f in l]
        return [sum(v >= t for v in a) for t in range(1, n+2)]
    def table(laws):
        return [(sum(w for w, _ in l), sum(f for _, f in l), scores(l, 0), scores(l, 1))
                for l in laws]
    joint = tight = 0
    for (w, f, a, b), (v, g, c, d) in product(table(left), table(right)):
        err = max([0]+[x-y for x, y in zip(a+b, c+d, strict=True)])
        margin = v-w-abs(f-g)+(high+1-low)*err
        assert margin >= 0
        tight += margin == 0 and err > 0
        joint += 1
    print("empirical signed bounds and tight examples with positive error", joint, tight)


if __name__ == "__main__":
    assert __debug__
    transport()
    envelope()
    signed()
