"""Exact controls for the row sampling estimate and the separating generators."""
from fractions import Fraction
from itertools import combinations, product


def sign_tests(s):
    labels = range(1 << s)
    basis = [b for b in labels if b.bit_count() <= 2]
    eps = Fraction(1, 2 * (s + 1) ** 2)
    total = 0
    for a in labels:
        def score(b):
            return -(1 - (a & b).bit_count()) ** 2
        for j, v, orient in product(range(s), basis, (-1, 1)):
            h = 1 << j
            val = 2 * score(h) - score(0) + orient * eps * score(v)
            assert (1 if a & h else -1) * val > 0
            total += 1
    return total


def sample_test():
    # All possible column sets for each active label on two bits.
    labels = range(4)
    allowed = {a: [b for b in labels if (a & b).bit_count() != 1] for a in labels}
    choices = [[frozenset(c) for j in range(len(bs) + 1)
                for c in combinations(bs, j)] for bs in allowed.values()]
    tables = marks = 0
    for columns in product(*choices):
        groups = sorted(set(columns), key=lambda c: tuple(sorted(c)))
        pairs = [(a, b) for a in labels for b in columns[a] if not a & b]
        forbidden = {b: {columns[a] for a in labels if (a & b).bit_count() == 1}
                     for b in labels}
        counts = {e: 0 for e in pairs}
        for bits in product((False, True), repeat=len(groups)):
            marked = {c for c, flag in zip(groups, bits) if flag}
            kept = [(a, b) for a, b in pairs if columns[a] in marked
                    and not (marked & forbidden[b])]
            assert len(kept) <= 4
            for a, b in kept:
                assert all((a & y).bit_count() != 1 for _, y in kept)
                counts[a, b] += 1
            marks += 1
        for (a, b), n in counts.items():
            assert n == 2 ** (len(groups) - 1 - len(forbidden[b]))
        tables += 1
    return tables, marks


if __name__ == "__main__":
    print("tables, markings", sample_test())
    print("strict generator signs", sum(sign_tests(s) for s in range(1, 8)))
