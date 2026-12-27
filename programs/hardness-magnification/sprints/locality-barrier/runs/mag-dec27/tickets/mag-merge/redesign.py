"""Finite controls for limit.md and singleton.md, with toy address spaces.

At n=6 take two one-bit axes. The address code is the entire two-bit
space of one-variable functions. r=2 is illustrative. No assertion about
the asymptotic gate budget or membership in full MCSP is tested here.
"""

from collections import defaultdict
from itertools import combinations, product
from random import Random

N = 64
R = 2
FULL = (1 << N) - 1
AXES = (0b001111, 0b110011)


def positions(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def word(test):
    return sum(1 << x for x in range(N) if test(x))


def bit(t, x):
    return (t >> x) & 1


def address(x):
    return sum(((x & row).bit_count() % 2) << i for i, row in enumerate(AXES))


LITERALS = tuple(word(lambda x: bit(x, i)) for i in range(6))
HALVES = (*LITERALS, *(FULL ^ p for p in LITERALS))
CELLS = tuple(word(lambda x: address(x) == a) for a in range(4))
REPS = tuple(next(positions(cell)) for cell in CELLS)
SAMPLES = tuple(tuple(positions(FULL ^ p))[:4 * R + 1] for p in LITERALS)


def at_most_r(atoms):
    # Disjoint supports, so addition builds their union.
    return {sum(c) for k in range(R + 1) for c in combinations(atoms, k)}


def generate():
    parities = {word(lambda x: (x & row).bit_count() % 2) for row in AXES}
    middle = parities | {t ^ FULL for t in parities}
    sparse = at_most_r(tuple(1 << i for i in range(N)))
    errors = at_most_r(tuple((1 << i) | (1 << (63 ^ i)) for i in range(N // 2)))
    markers = {literal ^ e for e in errors for literal in HALVES}
    assert (len(middle), len(sparse), len(markers)) == (4, 2081, 6348)
    return middle, sparse, markers


def axis_test(t):
    c = bit(t, REPS[0])
    deviations = [c ^ bit(t, REPS[1 << i]) for i in range(len(AXES))]
    if sum(deviations) > 1:
        return False
    # Each axis word belongs to the full address code.
    values = [c]
    for d in deviations:
        values = values + [v ^ d for v in values]
    return t == sum(cell for cell, v in zip(CELLS, values) if v)


def marker_test(t):
    selected = []
    for i, points in enumerate(SAMPLES):
        disagreements = sum(bit(t, x) ^ bit(t, x ^ (1 << i)) for x in points)
        if disagreements > 2 * R:
            selected.append(i)
    if len(selected) != 1:
        return False
    i = selected[0]
    sign = int(sum(bit(t, x) for x in SAMPLES[i]) > 2 * R)
    values = [sign]
    for j in range(6):
        values = values + [v ^ int(i == j) for v in values]
    literal = sum(v << x for x, v in enumerate(values))
    if (literal ^ t).bit_count() > 2 * R:
        return False
    return all(bit(t, x) != bit(t, x ^ 63) for x in range(N // 2))


def test_circuits(middle, sparse, markers):
    rng = Random(13)
    corpus = middle | sparse | markers | {FULL, LITERALS[0] & LITERALS[1]}
    corpus |= {t ^ (1 << rng.randrange(N)) for t in corpus}
    corpus |= {rng.getrandbits(N) for _ in range(2000)}
    assert LITERALS[0] & LITERALS[1] not in middle | sparse | markers
    for t in corpus:
        assert axis_test(t) == (t in middle or t in (0, FULL))
        assert (axis_test(t) and N // 4 <= t.bit_count() <= 3 * N // 4) == (t in middle)
        assert (t.bit_count() <= R) == (t in sparse)
        assert marker_test(t) == (t in markers)
    return len(corpus)


def residuals(tables, p):
    cols = defaultdict(set)
    for t in tables:
        cols[t & p].add(t & ~p)
    return {x: frozenset(ys) for x, ys in cols.items()}


def test_residuals(accepted, sparse):
    live = 0
    for p in HALVES:
        rows = residuals(accepted, p)
        assert len(set(rows.values())) == len(rows)
        # The zero column has many accepted rows despite this injectivity.
        assert sum(0 in values for values in rows.values()) > 1
        live += len(rows)
        old_rows = residuals(sparse, p)
        a, b, *_ = positions(p)
        assert old_rows[1 << a] == old_rows[1 << b]
        assert rows[1 << a] != rows[1 << b]
    return live


def test_pairs(accepted, family):
    # Every coordinate subcube of codimension one or two.
    cuts = set(HALVES) | {a & b for a, b in combinations(HALVES, 2) if a & b}
    assert len(cuts) == 72
    indexed = {}
    for p in cuts:
        labels = {x & p: x for x in family}
        assert len(labels) == len(family)
        indexed[p] = {t: labels[t & p] for t in accepted if t & p in labels}
    diagonal = {(x, x) for x in family}
    pairs = 0
    for p, q in product(cuts, repeat=2):
        if p & q:
            continue
        left, right = indexed[p], indexed[q]
        possible = {(left[t], right[t]) for t in left.keys() & right.keys()}
        assert possible == diagonal
        pairs += 1
    return pairs


if __name__ == "__main__":
    middle, sparse, markers = generate()
    accepted = middle | sparse | markers
    print("accepted tables", len(accepted))
    print("tables checked against three tests", test_circuits(middle, sparse, markers))
    print("distinct live rows summed over 12 halves", test_residuals(accepted, sparse))
    print("ordered disjoint subcube pairs", test_pairs(accepted, middle))
