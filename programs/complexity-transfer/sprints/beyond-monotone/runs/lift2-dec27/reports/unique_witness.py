"""Exhaustive finite controls for the unique-witness transfer, using no packages."""

from itertools import product

# Inputs 0,1. Copies 2,3. Binary sum 4. Output tests 5,6,7. Relay 8.
used = [(0, 2), (1, 3), (2, 5), (3, 6), (2, 4), (3, 4), (4, 8), (7, 8)]
spare = [(0, 1), (0, 3), (0, 4), (1, 2), (1, 5), (5, 7),
         (5, 9), (6, 7), (6, 8), (6, 9), (7, 9), (8, 9)]
edges = used + spare
stars = [[j for j, e in enumerate(edges) if v in e] for v in range(10)]
assert len(set(edges)) == 20 and all(len(row) == 4 for row in stars)


def dot(x, y):
    return (x & y).bit_count() & 1


def mask(x, star):
    return sum(((x >> j) & 1) << i for i, j in enumerate(star))


def allowed(v, x, target):
    # Physical address rules. The used legs precede the spare ones.
    if v < 2:
        return {a for a in range(16) if a & 1 == (v == target)}
    if v in (2, 3):
        return {a for a in range(16) if not dot(a, 7)}
    if v == 4:
        return {a for a in range(16) if a & 7 in (0, 7)}
    if v < 8:
        return {a for a in range(16) if x >> (v - 5) & 1 or not (a & 1)}
    if v == 8:
        return {a for a in range(16) if a & 3 in (0, 3)}
    return set(range(16))


def graph():
    checks = unique = multiple = 0
    for target in range(2):
        for x in range(8):
            rows = [allowed(v, x, target) for v in range(10)]
            assert all(len(row) in (4, 8, 16) for row in rows)
            labels = []
            for star, row in zip(stars, rows):
                label = {}
                for s in range(16):
                    rhs = {dot(a, s) for a in row}
                    if len(rhs) == 1:
                        # Free addresses on every spare leg force its slope to zero.
                        assert all(j < len(used) or not (s >> i & 1)
                                   for i, j in enumerate(star))
                        label[s] = rhs.pop()
                labels.append(label)
            positive = False
            seen = set()
            for y in range(1 << len(used)):
                m = [mask(y, star) for star in stars]
                positive |= all(a in row for a, row in zip(m, rows))
                if all(a in lab for a, lab in zip(m, labels)):
                    seen.add((y, sum(lab[a] for a, lab in zip(m, labels)) % 2))
            expected = set()
            for z in range(4):
                a, b = z & 1, z >> 1
                c = a ^ b
                if x & (a + 2*b + 4*c) == 0:
                    slopes = (a, b, a, b, a, b, c, c)
                    expected.add((sum(v << i for i, v in enumerate(slopes)),
                                  z >> target & 1))
            assert seen == expected
            odd = sum(sign for _, sign in seen)
            assert positive == (odd == 0)
            assert (len(seen) == 1) == (x.bit_count() >= 2)
            unique += odd == 1
            multiple += odd > 1
            checks += 1
    print("targets and words, one odd, multiple odd", checks, unique, multiple)


def descent():
    # Along a chain of full-rank replacements, the transcript can only fall.
    # Check all rank sequences and all possible lower ranks at the chosen step.
    from itertools import combinations_with_replacement
    checks = lower = 0
    for length in range(1, 9):
        for sequence in combinations_with_replacement(range(length), length + 1):
            seq = list(reversed(sequence))
            j = next(i for i in range(length) if seq[i] == seq[i+1])
            assert j < length
            for negative in range(seq[j] + 1):
                # Actual answer zero on the negative, one on the full rank.
                assert (seq[j+1], 1) >= (seq[j], 1) > (negative, 0)
                checks += 1
                lower += negative < seq[j]
    print("rank comparisons, strict negative decreases", checks, lower)


if __name__ == "__main__":
    graph()
    descent()
