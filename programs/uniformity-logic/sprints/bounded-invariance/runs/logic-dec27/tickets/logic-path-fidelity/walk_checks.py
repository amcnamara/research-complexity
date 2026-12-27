"""Controls for the field tower, cyclic seed use, block norm, and schedule."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

from amplify import Layout, multiply, schedule, translation, wide_bound


def field_checks():
    total = 0
    for h in (1, 2, 4, 8):
        values = range(1 << h)
        for x in values:
            assert multiply(h, x, 1) == x
            if x:
                assert len({multiply(h, x, y) for y in values}) == len(values)
        top = 1 << (h-1)
        trace, power = 0, top
        for _ in range(h):
            trace ^= power
            power = multiply(h, power, power)
        assert trace == 1 and power == top
        length = min(2*h+1, 6)
        shifts = Counter(translation(length, h, z) for z in range(1 << (2*h)))
        for mask in range(1, 1 << length):
            value = sum((-1)**((y & mask).bit_count()) * c for y, c in shifts.items())
            assert 0 <= value <= (mask.bit_length()-1)*(1 << h)
            total += 1
    return total


def uniform_intervals():
    # Fix changes arbitrarily. The initial state alone supplies fresh coordinates.
    s, m = 3, 2
    states = range(1 << (s*m))
    count = 0
    for x, y in product(states, repeat=2):
        words = {(z & 3, ((z ^ x) >> m) & 3, (z ^ x ^ y) >> (2*m)) for z in states}
        assert len(words) == 64
        count += 1
    return count


def signed(letter, j):
    # Z, -Z, X, -X. Both Z and X are orthogonal. XZ != ZX.
    sgn = (-1)**(letter & 1)
    if letter < 2:
        return j, sgn*(-1)**j
    return 1-j, sgn


def block_check():
    """Full integer matrix for a noncommuting controlled product on 16 states."""
    plan = Layout(c=2, length=1, width=2, h=8, rounds=1)
    changes = Counter(translation(plan.initial, plan.h, z) for z in range(1 << (2*plan.h)))
    denom = sum(changes.values())**2
    entries = Counter()
    for j, z in product(range(2), range(16)):
        for x, y in product(changes, repeat=2):
            v, a = signed(z & 3, j)
            w, b = signed((z ^ x) >> 2, v)
            entries[(w, z ^ x ^ y), (j, z)] += a*b*changes[x]*changes[y]
    rows, cols = Counter(), Counter()
    for (i, j), w in entries.items():
        rows[i] += abs(w)
        cols[j] += abs(w)
    # The product of maximum absolute column and row sums bounds squared norm.
    bound = wide_bound(plan)
    assert 0 < Q(max(rows.values())*max(cols.values()), denom**2) <= bound**2 < 1
    return bound


def schedule_checks():
    # A smaller synthetic starting gap exercises the wide branch by index.
    p, err = schedule(1, 32, 8192)
    assert p.h and p.bits <= 8192 and err < Q(31, 32)**8192
    # Recover all two-round letter strings of a small layout by independent decoding.
    a = Layout(c=2, length=1, width=2, h=1, rounds=2)
    counts = Counter()
    for seed in range(1 << a.bits):
        state = seed & 15
        expected = []
        for i in range(4):
            expected.append((state >> (2*(i % 2))) & 3)
            z = (seed >> (4+2*i)) & 3
            # Over F_2 the power vector is (1, x, x, x).
            if z & 1:
                state ^= 15 if z & 2 else 1
        got = tuple(a.letters(seed))
        assert got == tuple(expected)
        counts[got] += 1
    # Reuse of a coordinate permits nonuniformity after a whole cycle.
    assert len(counts) < 256 or min(counts.values()) < max(counts.values())
    return p.width, p.h, p.rounds


if __name__ == "__main__":
    print("Walsh bounds", field_checks(), "fixed shift pairs", uniform_intervals())
    print("noncommuting two-step bound", block_check())
    print("synthetic schedule (s, h, rounds)", schedule_checks())
