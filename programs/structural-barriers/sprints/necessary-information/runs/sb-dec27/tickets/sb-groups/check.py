"""Exact checks for the bounded-group comparison. Python standard library."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from math import comb, prod

# The first answer coordinate is the low bit of a packed binary word.
TRIPLE = (0b011, 0b110, 0b100)


def image(cols):
    values = [0]
    for c in cols:
        values += [x ^ c for x in values]
    return values


@lru_cache(None)
def packing(g, changes):
    """Largest disjoint family of sensitive blocks, by available physical set."""
    best = [0] * (1 << g)
    for available in range(1, 1 << g):
        block = available
        while block:
            if changes & (1 << block):
                best[available] = max(best[available], 1 + best[available ^ block])
            block = (block - 1) & available
    return best[-1]


def costs(cols):
    """Both leading bounds and the prediction from adding all discounts."""
    g = len(cols)
    effects = image(cols)
    assert len(set(effects)) == 1 << g
    counts = [0] * g
    weighted = 0
    for e in range(1 << g):
        weight = e.bit_count()
        mass = 2 ** (g - weight)  # denominator 3**g
        changes = sum(1 << s for s, effect in enumerate(effects)
                      if (e ^ effect).bit_count() != weight)
        weighted += mass * packing(g, changes)
        for j in range(g):
            if not changes & (1 << (1 << j)):
                counts[j] += mass
    for c, count in zip(cols, counts):
        w = c.bit_count()
        expected = 0 if w % 2 else comb(w, w // 2) * 2 ** (w // 2) * 3 ** (g - w)
        assert count == expected
    base = g * 3**g
    return (F(2 * weighted, base), 2 - F(2 * max(counts), base),
            2 - F(2 * sum(counts), base))


def small_groups():
    for g in range(1, 5):
        total = strict = coincide = nonadditive = 0
        for cols in permutations(range(1, 1 << g), g):
            if len(set(image(cols))) != 1 << g:
                continue
            total += 1
            even = sum(c.bit_count() % 2 == 0 for c in cols)
            lower, upper, additive = costs(cols)
            assert additive <= lower <= upper <= 2
            assert (upper < 2) == (even > 0)
            if even <= 1:
                assert lower == upper
            strict += upper < 2
            coincide += lower == upper
            nonadditive += lower > additive
        assert total == prod(2**g - 2**i for i in range(g))
        print(f"g={g} matrices={total}, strict upper={strict}, "
              f"matched={coincide}, additive ruled out={nonadditive}")
    assert costs(TRIPLE) == (F(14, 9), F(46, 27), F(38, 27))
    print("triple (lower, upper, additive):", *costs(TRIPLE))


def triple_counts(num, den):
    """Type table with denominator den**3, grouped by physical (b,c) errors."""
    rows = {}
    effects = image(TRIPLE)
    for rest in range(4):
        u = (rest & 1, rest >> 1)
        pair = []
        for a in (0, 1):
            w = effects[2 * rest + a].bit_count()
            pair.append(num**w * (den - num)**(3 - w))
        rows[u] = tuple(pair)
    assert sum(map(sum, rows.values())) == den**3
    assert all((x == y) == bool(b) for (b, c), (x, y) in rows.items())

    # On tied cells integrate out the fair unread bit, then test each row.
    answer_errors = [0] * 3
    for (b, c), (x, y) in rows.items():
        if b:
            x = y = F(x + y, 2)
        for a, mass in enumerate((x, y)):
            ans = (a, a ^ b, b ^ c)
            for j, error in enumerate(ans):
                answer_errors[j] += mass * error
    assert answer_errors == [num * den**2] * 3
    return rows


def index_width(total, hits, groups):
    """Ceiling bits for ceil((3*groups+1) / hit_probability) entries."""
    size = ((3 * groups + 1) * total + hits - 1) // hits
    return (size - 1).bit_length()


def triple_budget():
    assert triple_counts(1, 3) == {
        (0, 0): (8, 2), (1, 0): (2, 2), (0, 1): (4, 1), (1, 1): (4, 4)
    }
    # Finite illustration with exact integral counts, p=5/16, eta=1/20.
    n = 16**3
    m = 3 * n
    rows = triple_counts(5, 16)
    remaining, hits_b_c, hits_a, skipped = n, 1, 1, 0
    for (b, _), (x, y) in rows.items():
        hits_b_c *= comb(remaining, x + y)
        remaining -= x + y
        if b:
            skipped += x + y
        else:
            hits_a *= comb(x + y, y)
    assert remaining == 0 and skipped == 1760
    q1 = index_width(2 ** (2*n), hits_b_c, n)
    q2 = index_width(2 ** (n-skipped), hits_a, n)

    # R + eta = 103/60 - log_2(3). Use ceil(log_2(3**(60*m))) exactly.
    cap = (103 * m - (3 ** (60*m)).bit_length()) // 60
    assert q1 + q2 <= cap

    # Gap five, 11 trials per selected bit pooled as a hard total budget.
    # If unfinished, the signed sum of all correct-minus-incorrect votes
    # is below 5*N. It has mean 11*N/2 and variance 33*N/4.
    selected = m - skipped
    reads = 11 * selected
    timeout = F(33, selected)
    pointwise = F(5, 16) + F(3, 1 + 3**5) + timeout
    assert pointwise < F(1, 3)
    print(f"n={n}, list bits={q1}+{q2}={q1+q2}, cap={cap}, "
          f"omitted={skipped}, reads<={reads}, pointwise error<={pointwise}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    small_groups()
    triple_budget()
