"""Finite exact controls for the nonlinear projection and the menu bound."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def subsets(n):
    for size in range(n + 1):
        for xs in combinations(range(n), size):
            yield frozenset(xs)


def parity(xs):
    return sum(xs) % 2


def first(x):
    return parity(a & 1 for a in x)


def second(x):
    return parity((a >> 1) & 1 for a in x)


def cross(x):
    return first(x) ^ (second(x[:2]) & second(x[2:]))


def local(x):
    return first(x) ^ parity((a & 6) == 6 for a in x)


def cycle(x):
    return first(x) ^ parity(bool(x[i] & x[i - 1] & 2) for i in range(5))


def mix(group, a, z):
    return tuple(y if v in group else x for v, (x, y) in enumerate(zip(a, z)))


def good_groups(color, n, width):
    """Interpolate on zero and unit vectors. Check against the full truth table."""
    table = {x: color(x) for x in product(range(1 << width), repeat=n)}
    zeros = (0,) * n

    def agrees(group, x):
        origin = mix(group, x, zeros)
        b = table[origin]
        predicted = b
        for v in group:
            for bit in range(width):
                if x[v] & (1 << bit):
                    unit = origin[:v] + (1 << bit,) + origin[v + 1:]
                    predicted ^= b ^ table[unit]
        return predicted == table[x]

    return {g for g in subsets(n) if all(agrees(g, x) for x in table)}


def controls():
    parts = (frozenset((0, 1)), frozenset((2, 3)))
    assert good_groups(cross, 4, 3) == {g for g in subsets(4) if any(g <= p for p in parts)}
    assert good_groups(local, 4, 3) == {frozenset()}
    independent = good_groups(cycle, 5, 2)
    assert independent == {g for g in subsets(5) if all((v + 1) % 5 not in g for v in g)}
    pairs = [g for g in independent if len(g) == 2]
    assert all(sum(Fraction(1, 2) for g in pairs if v in g) == 1 for v in range(5))
    assert Fraction(len(pairs), 2) == Fraction(5, max(map(len, independent))) == Fraction(5, 2)
    print("Good groups including empty:", 7, 1, len(independent), "cycle weight 5/2")

    for color in (cross, local):
        classes = [[x for x in product(range(8), repeat=4) if color(x) == c]
                   for c in (0, 1)]
        assert list(map(len, classes)) == [2048, 2048]
        for u in range(4):
            left, right = (Counter(x[:u] + x[u + 1:] for x in xs) for xs in classes)
            assert left == right
        if color is local:
            scores = []
            for c, xs in enumerate(classes):
                counts = [local(x[2:]) + (1 ^ local(x[:2])) for x in xs]
                assert all(max(r, 2 - r) == 1 + c for r in counts)
                scores.append([Fraction(sum(a), 2 * len(xs))
                               for a in (counts, [2-r for r in counts],
                                         [max(r, 2-r) for r in counts])])
            assert scores[0][:2] == scores[1][:2]
            assert scores[1][2] - scores[0][2] == Fraction(1, 2)
    print("Omitted marginals agree for both colors. Local fixed gaps 0, best gap 1/2.")


def menus():
    # Every union of the four cells on two single-bit groups. Include an unused slot.
    for cells in subsets(4):
        for value in range(4):
            scores = [2]
            for cell in cells:
                scores.append(2 * ((value & 1) == (cell & 1)) +
                              2 * ((value >> 1) == (cell >> 1)))
            assert max(scores) == 2 + 2 * (value in cells)

    for t in range(2, 513):
        a = t // 2
        numerator = sum((-1)**(r + a + 1) * comb(t, r) * max(r, a) for r in range(t + 1))
        assert numerator == comb(t - 2, a - 1)
        assert numerator * 2 * (t - 1) >= (1 << (t - 1))
        if t <= 9:
            masks = [s for s in range(1 << t) if (s.bit_count() ^ a) % 2 == 0]
            totals = [set(), set()]
            for x in range(1 << t):
                totals[x.bit_count() % 2].add(sum(max((s ^ x).bit_count(), a) for s in masks))
            low, high = totals
            assert len(low) == len(high) == 1 and high.pop() - low.pop() == numerator
    print("64 union tests. All patterns and masks through 9, binomial identity through 512.")


def projection(color, nslots, width, groups):
    # N = 4, s = 2. Each output row is a linear map on four-by-four label arrays.
    positions = range(4)
    slots = range(nslots)
    labels = list(product(positions, repeat=2))
    zero = (0,) * nslots
    mask = (1 << width) - 1
    trials = 0
    completions = set()
    for S in combinations(positions, 2):
        for r in S:
            I, = set(S) - {r}
            rows = [i for i in positions if i != r]
            for G in subsets(4):
                if r in G or I not in G or len(G) < 2:
                    continue

                def normal(z):
                    return parity(a == b or a not in G or b not in G for a, b in z)

                tables = []
                for i in rows:
                    j = (r, i)
                    row = {label: tuple(((13 * i + 7 * v + 3 * r + 11 * l + i * v * l)
                                          ^ (l >> (v % 3))) & mask for v in slots)
                           for l, label in enumerate(labels)}
                    a = row[j]
                    row[j] = a = (a[0] ^ color(a) ^ int(i in S),) + a[1:]
                    assert color(a) == (i in S)
                    choices = []
                    # Every public coefficient in this row, including invisible pairs.
                    for selected in subsets(3):
                        other = [l for l in positions if l != i]
                        z = {(i, other[m]) for m in selected}
                        if len(selected) % 2:
                            z.add((i, i))
                        t = normal(z)
                        assert not t or i in G
                        corrected = z ^ ({j} if t else set())
                        assert normal(corrected) == 0

                        def evaluate(v, labels_used):
                            value = 0
                            for label in labels_used:
                                value ^= row[label][v]
                            return value

                        def observe(hidden, v, labels_used):
                            assert v != hidden or normal(labels_used) == 0
                            return evaluate(v, labels_used)

                        y = tuple(evaluate(v, z) for v in slots)
                        sent, seen = [], []
                        for group in groups:
                            b = color(mix(group, a, zero))
                            sent.append(color(mix(group, a, y)) ^ b)
                            received = set()
                            for u in group:
                                d = tuple(observe(u, v, {j}) if v not in group else mask
                                          for v in slots)
                                yp = tuple(observe(u, v, corrected) if v in group else mask
                                           for v in slots)
                                offset = color(mix(group, d, zero))
                                part = color(mix(group, d, yp)) ^ offset
                                received.add(part ^ (t & offset))
                                completions.add((offset, color(mix(group, a, y)) ^ b))
                            seen_bit, = received
                            seen.append(seen_bit)
                        choices.append((t, sent, seen))
                    tables.append(choices)

                law = Counter()
                for probes in product(*tables):
                    selectors = {i: entry[0] for i, entry in zip(rows, probes)}
                    law[tuple(selectors[i] for i in sorted(G))] += 1
                    for g in range(len(groups)):
                        message = parity(sent[g] for _, sent, _ in probes)
                        decoded = message ^ parity(seen[g] for _, _, seen in probes)
                        assert decoded == selectors[I]
                        trials += 1
                assert len(law) == 1 << len(G) and len(set(law.values())) == 1
    assert len(completions) == 4
    print(color.__name__, "aggregate checks:", trials)


def cells():
    for size in (2, 3, 4):
        positions = range(size)
        for I in positions:
            errors = 0
            for labels in product(range(4), repeat=size):
                names = [a // 2 for a in labels]
                bins = [a % 2 for a in labels]
                collided = labels.count(labels[I]) > 1
                errors += collided
                for V in product((0, 1), repeat=size):
                    report = [next((V[i] for i in positions
                                    if bins[i] == b and names[i] == names[I]), 0)
                              for b in (0, 1)]
                    assert collided or report[bins[I]] == V[I]
            assert errors == 4**size - 4 * 3**(size - 1)
            assert Fraction(errors, 4**size) <= Fraction(size - 1, 4)
    print("Two cells, one-bit names, all tables and targets through four positions.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    controls()
    menus()
    projection(cross, 4, 3, [(0, 1), (2, 3)])
    projection(cycle, 5, 2, [(i, (i + 2) % 5) for i in range(5)])
    cells()
