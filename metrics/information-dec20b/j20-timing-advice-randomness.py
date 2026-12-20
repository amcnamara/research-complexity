"""Finite checks of the late-choice reduction. Run with python3.13 -B."""
from collections import defaultdict
from fractions import Fraction as F
from math import prod


def noisy(q, clean):
    """A single noisy word, with dependent clean sites allowed."""
    law = defaultdict(F)
    for x, px in clean.items():
        for mask in range(1 << len(q)):
            flip = prod(t if mask >> i & 1 else 1 - t for i, t in enumerate(q))
            law[x ^ mask] += px * flip
    assert sum(law.values()) == 1
    return law


def bit(mask, y):
    return (mask & y).bit_count() % 2


def block(a, law, tape=0):
    """Two shots with a fresh private choice, then adaptive parity."""
    paths = defaultdict(F)
    for mask in (a ^ tape, a ^ 5 ^ tape):
        for y, py in law.items():
            count, first = y.bit_count(), bit(mask, y)
            follow = (a + count + 3 * first + mask) % 8
            for z, pz in law.items():
                record = (count, first, z.bit_count(), bit(follow, z))
                paths[record] += py * pz / 2
    assert sum(paths.values()) == 1
    return paths


def check(q, weights, clean):
    law = noisy(q, clean)
    # Direct draw, including the header in the observed transcript.
    direct = defaultdict(F)
    for a, w in weights.items():
        for z, mass in block(a, law).items():
            direct[a, z] += w * mass
    # The measurements use no weights. Padding repeats the first header.
    headers = sorted(weights)
    headers += headers[:1] * (3 - len(headers))
    blocks = [block(a, law) for a in headers]
    late = defaultdict(F)
    for active, a in enumerate(headers):
        # Sum out all other blocks. Select only the first occurrence.
        if a in headers[:active]:
            continue
        others = prod(sum(b.values()) for j, b in enumerate(blocks) if j != active)
        for z, mass in blocks[active].items():
            late[a, z] += mass * others * weights[a]
    assert direct == late and sum(direct.values()) == 1
    return len(direct)


def main():
    devices = [((F(0), F(1, 7), F(1, 5)), {2: F(1)}),
               ((F(2, 9), F(0), F(4, 9)), {1: F(31, 32), 4: F(1, 32)}),
               ((F(1, 4), F(2, 7), F(1, 11)), {3: F(1, 6), 1: F(1, 2), 7: F(1, 3)})]
    checks = cells = 0
    for q, weights in devices:
        for x in range(8):
            for r in (F(0), F(2, 7), F(1, 2), F(1)):
                cells += check(q, weights, {x: r, x ^ 7: 1 - r})
                checks += 1
    # The public tape and header can jointly determine the layout.
    # Reusing the same tape in each block preserves the selected law.
    for layout in (0, 1):
        law = noisy(devices[layout][0], {3: F(2, 3), 4: F(1, 3)})
        actual, selected, incorrect = defaultdict(F), defaultdict(F), defaultdict(F)
        for tape in (0, 1):
            a = layout ^ tape
            for z, mass in block(a, law, tape).items():
                actual[tape, a, z] += mass / 2
            for h in (0, 1):
                for z, mass in block(h, law, tape).items():
                    if h == layout ^ tape:
                        selected[tape, h, z] += mass / 2
                    incorrect[tape, h, z] += mass / 4
        assert actual == selected
        assert sum(abs(incorrect[key] - actual[key]) for key in incorrect) / 2 == F(1, 2)
    assert 8 * (F(1, 64) + F(1, 128)) == F(3, 16) < F(1, 3)
    print(f"{checks} adaptive two-shot comparisons, {cells} transcript cells, 4 shared tape cases")


if __name__ == "__main__":
    main()
