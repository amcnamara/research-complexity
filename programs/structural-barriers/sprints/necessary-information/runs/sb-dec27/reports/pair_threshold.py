"""Exact finite controls for pair_threshold.md. Run with Python 3, no dependencies."""

from fractions import Fraction as F
from itertools import combinations, product


def drift():
    # Conditional on a disagreement. The anchor can be any fixed true row.
    cases = 0
    for d in range(1, 65):
        for i in range(d):
            g = 1 - F(i, d)
            s = g / 4
            win, loss = 1 - s, 1 + s + 2 * s**2
            assert win * loss == 1 + s**2 * (1 - 2 * s) > 1
            for p in (0, (1 - g) / 4, (1 - g) / 2):
                assert (1 - p) * win + p * loss <= 1 - 3 * s**2
                cases += 1
    return cases


def joint():
    # Truth, anchor and opponent on six equally likely atoms, allowing ties.
    # Multiplication by the true sign lets us take truth positive everywhere.
    seen = 0
    for anchor, rival in product(range(64), repeat=2):
        b0, r0 = anchor.bit_count(), rival.bit_count()
        if 2 * b0 >= r0:
            continue
        s = (1 - F(2 * b0, r0)) / 4
        loss_count = (rival & anchor).bit_count()
        win_count = (rival & ~anchor).bit_count()
        expected = 6 + loss_count * (s + 2 * s**2) - win_count * s
        assert win_count + loss_count == r0 and expected < 6
        seen += 1
    return seen


def boundary():
    # One inactive atom of mass 1/3 and sixteen equiprobable active masks.
    # A row is recorded by its negative set on the active masks.
    m, t = 16, 1
    full = (1 << m) - 1
    rows = [sum(((x & j).bit_count() % 2) << x for x in range(m))
            for j in range(m)]
    for j, k in combinations(range(m), 2):
        for u, v in product((0, full), repeat=2):
            assert (rows[j] ^ u ^ rows[k] ^ v).bit_count() == m // 2
    assert all((a ^ (a ^ full)).bit_count() == m for a in rows)
    # For each fixed choice of exceptional positions the survivor guess has
    # no more wrong bits than missing true rows plus double survivors.
    cases = 0
    for true in range(1 << m):
        # Nonexceptional positions: only one sign survives on the first 10,
        # and neither survives on the next four. Symmetry fixes the signs.
        both = ((1 << (2 * t)) - 1) << (m - 2 * t)
        single = (1 << 10) - 1
        missing = (true & single).bit_count() + m - 2 * t - single.bit_count()
        errors = true.bit_count()
        assert errors <= missing + both.bit_count()
        cases += 1
    # Extreme case for a single first message with <2t exceptions.
    # Each coordinate can keep one vertex, plus at most 2t-1 extra vertices.
    assert F(m + 2*t - 1, 2*m) < 1 - 2 * F(1, 32)
    return cases


def decoder():
    e = F(1, 24)
    diameter, radius = 4 * e, F(17, 48)
    assert 2 * diameter < radius
    assert max(2 * diameter, radius) + 3 * e == F(23, 48)
    assert (F(1, 2) - F(23, 48)) / 36 - F(1, 10000) > F(1, 2500)
    # Opposite legal signs at one question. For 24 second tapes each can
    # be wrong once. On constant tapes, a fresh dummy is fair.
    counts = 0
    for pos, neg in product(range(3), repeat=2):
        for bad_pos, bad_neg in product(range(2), repeat=2):
            if neg + bad_pos > 1 or pos + bad_neg > 1:
                continue
            for bad in (bad_pos, bad_neg):
                assert (bad + F(pos + neg, 2)) / 24 <= 2 * e
                counts += 1
    return counts


if __name__ == "__main__":
    print("Conditional laws, sign pairs, selections, decoder cases:",
          drift(), joint(), boundary(), decoder())
