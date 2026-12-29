"""Exhaustive algebraic checks on two endpoints of a free edge."""
from itertools import product


def dot(f, x):
    return (f & x).bit_count() % 2


def linear_sum(cols, bits):
    value = 0
    for j, col in enumerate(cols):
        if (bits >> j) & 1:
            value ^= col
    return value


def check(cols, canonical, section, rank):
    n = len(section)
    table = [linear_sum(cols, x) for x in range(1 << len(cols))]
    ref = [linear_sum(canonical, x) for x in range(len(table))]
    errors = {a for a, y in zip(table, ref) if y == 0}
    for a, y in zip(table, ref):
        assert a ^ table[linear_sum(section, y)] in errors
    lost = {y for y in range(1 << n) if table[linear_sum(section, y)] in errors}
    observations = set()
    for f in range(1 << rank):
        z = sum(dot(f, table[x]) << i for i, x in enumerate(section))
        if all(dot(f, c) == dot(z, b) for c, b in zip(cols, canonical)):
            assert all(dot(f, d) == 0 for d in errors)
            assert all(dot(z, y) == 0 for y in lost)
            observations.add(z)
    assert len(observations) * len(lost) == 1 << n
    assert len(observations) * len(errors) == len(set(table)) <= 1 << rank
    return len(errors) > 1, len(lost) > 1


def replay():
    # The two vertex bits and one slope bit on their common edge.
    ref = (1, 5, 2, 6)
    section = (1, 4, 3)
    total = defects = losses = 0
    for cols in product(range(8), repeat=4):
        d, l = check(cols, ref, section, 3)
        total += 1
        defects += int(d)
        losses += int(l)
    # Add an incidence with fixed slope one and remove its known contribution
    # using a target vector. Perturb each resulting label separately.
    wide = ref + ref
    perturbations = 0
    for target in range(1, 16):
        raw = ref + tuple(c ^ target for c in ref)
        for i, error in product(range(8), range(16)):
            normalized = tuple(c ^ (target if j >= 4 else 0) ^ (error if j == i else 0)
                               for j, c in enumerate(raw))
            d, _ = check(normalized, wide, section, 4)
            assert d == bool(error)
            perturbations += 1
    return total, defects, losses, perturbations


if __name__ == "__main__":
    print("matrices, nonzero defects, lost directions, fixed-slope controls", replay())
