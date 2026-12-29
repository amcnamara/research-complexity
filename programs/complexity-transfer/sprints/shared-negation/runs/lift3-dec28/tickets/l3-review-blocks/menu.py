"""A terminal-table fixture with no trial good for every mark.

The finite producer supplies exact mathematical fibres and thinned alternatives
to the read operation. It does not simulate the large random scan.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product

COLS = (3, 5, 6, 0, 7)
NAMES = (0, 1, 2, 4, 8, 16, 32)
TRIALS = range(1, 8)
POS = range(16)
COUNTS = Counter()


def dot(u, v):
    return (u & v).bit_count() & 1


def projection(j, v):
    # One kernel direction per trial, distinct modulo the ordinary span.
    pivot = j & -j
    return v ^ (((j << 3) | 7) if v & (pivot << 3) else 0)


def span(mask):
    s = {0}
    for i, x in enumerate(COLS):
        if mask >> i & 1:
            s |= {v ^ x for v in s}
    return frozenset(s)


def key(y, z):
    return (y & 7) | (z << 3)


def code(y, z, i):
    # All eight high-part linear forms, repeated with a low-part addition.
    bit = dot(y >> 3, i & 7)
    if i >= 8:
        bit ^= dot(key(y, z), (1 << (i-8)) if i < 14 else 63)
    return bit


@cache
def hull_add(a, b):
    sums = {x ^ y for x in a for y in b}
    if not sums:
        return frozenset()
    at = min(sums)
    out = {at}
    for z in sums:
        out |= {x ^ z ^ at for x in out}
    return frozenset(out)


@cache
def producer(w, r, thin):
    # Y ranges over enabled words in the low three coordinates. E places
    # three auxiliaries on those coordinates. Name tables precede any mark.
    bank = {}
    for name in NAMES:
        rows = [(y, z) for y in w for z in range(8)
                if (y ^ z ^ name) % (1 << r) == 0
                and (not thin or (key(y, z) ^ (7*name)) % 5)]
        bank[name] = tuple(frozenset(key(y, z) | (code(y, z, i) << 6)
                                     for y, z in rows) for i in POS)
    return bank


@cache
def read(w, r, thin, rhs):
    bank = producer(w, r, thin)
    requested = key(rhs, 0)
    # Evaluate the private addition chain separately for each single
    # observation. Selecting any tuple of observations uses these same bits.
    permitted = set()
    present = None
    for i in POS:
        data = bank[0][i]
        for unit in NAMES[1:]:
            if rhs & unit:
                data = hull_add(data, bank[unit][i])
        flags = {t >> 6 for t in data if t & 63 == requested}
        if present is None:
            present = bool(flags)
        assert present == bool(flags)
        real = rhs & 7
        expected = {code(real, 0, i)} if real in w else set()
        assert flags <= expected
        if not thin:
            assert flags == expected
        if code(rhs, 0, i) in flags:
            permitted.add(i)
    COUNTS['projected_tables'] += 16
    return present, frozenset(permitted)


def classes():
    # Ordered samples with replacement, grouped only after the read test.
    multiplicity = Counter()
    for word in product(POS, repeat=4):
        missed = sum(1 << h for h in range(8) if all(not dot(h, i & 7) for i in word))
        multiplicity[missed] += 1
    assert sum(multiplicity.values()) == 16**4
    return multiplicity


def check():
    weights = [sum(code(y, z, i) for i in POS) for y in range(64)
               for z in range(8) if y or z]
    assert min(weights) == 2
    mult = classes()
    indices = [(j, missed, n) for j in TRIALS for missed, n in mult.items()]
    total = sum(n for _, _, n in indices)
    queries = []
    worst, label_only = 0, 0
    # All spans and all stored names are fixed before ranging over the marks.
    spans = [span(mask) for mask in range(1 << len(COLS))]
    for w in spans:
        for r in range(4):
            producer(w, r, True)
            producer(w, r, False)
    for w in spans:
        rank = len(w).bit_length() - 1
        for mark in range(64):
            truth = mark in w
            err = set()
            label_err = 0
            singular = 0
            for j in TRIALS:
                rhs = projection(j, mark)
                present, hits = read(w, rank, False, rhs)
                label_err += present != truth
                assert present == ((rhs & 7) in w)
                # Additional partial rows cannot pass more samples than
                # this full table, even if the partial choice varies per word.
                for r in range(4):
                    other, allowed = read(w, r, True, rhs)
                    assert not other or present
                    assert allowed <= hits
                if truth:
                    assert hits == frozenset(POS)
                elif rhs in w:
                    singular += 1
                    assert len(hits) == 16
                elif present:
                    assert len(hits) == 8
                    COUNTS['label_aliases'] += 1
                else:
                    assert not hits
                assert hits == {i for i in POS if present and not dot(rhs >> 3, i & 7)}
                for pos, (trial, missed, _) in enumerate(indices):
                    if j == trial and (present and bool(missed >> (rhs >> 3) & 1)) != truth:
                        err.add(pos)
            assert singular <= 1
            if singular:
                COUNTS['singular_queries'] += 1
            mass = sum(indices[i][2] for i in err)
            assert 4*mass < total
            worst = max(worst, mass)
            label_only = max(label_only, label_err)
            queries.append(err)
    # No single test is exact. Select a list by the integer potential in Common.lean.
    assert set.union(*queries) == set(range(len(indices)))
    k = len(COLS) + 6
    assert len(queries) == 1 << k
    errors = [0]*len(queries)
    chosen = []
    for _ in range(6*k+1):
        charges = [0]*len(indices)
        for failures, misses in zip(queries, errors):
            for i in failures:
                charges[i] += 3**misses
        pick = min(range(len(indices)), key=charges.__getitem__)
        chosen.append(pick)
        errors = [e + (pick in failures) for e, failures in zip(errors, queries)]
        assert (2**len(chosen) * sum(3**e for e in errors)
                <= 3**len(chosen) * len(queries))
    assert 2*max(errors) < len(chosen)
    print('Menu', len(queries), 'queries', total, 'indices', len(indices), 'classes',
          'worst error', Fraction(worst, total), 'label alone', Fraction(label_only, 7),
          'list', len(chosen), 'max wrong', max(errors), dict(COUNTS))


if __name__ == '__main__':
    check()
