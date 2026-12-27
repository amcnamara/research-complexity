"""Replay local sampling, mode selection and simultaneous changes. Python 3."""
from collections import Counter
from itertools import combinations, product
from random import Random


def dot(x, y):
    return (x & y).bit_count() % 2


def hashes():
    # Every linear map on three bits with two output bits.
    maps = [tuple(dot(a, x) + 2*dot(b, x) for x in range(8))
            for a, b in product(range(8), repeat=2)]
    masks = [{x for x in range(8) if h[x] == b} for h in maps for b in range(4)]
    for x, y in combinations(range(8), 2):
        assert sum(x in m for m in masks) == 64
        assert sum(x in m and y in m for m in masks) == 16
    good = later = 0
    # Tighter than the proof budgets. Only test the full-rank implication.
    for sites in combinations(range(8), 4):
        for first in maps:
            rest = tuple(x for x in sites if sum(first[x] == first[y] for y in sites) > 1)
            for last in maps:
                if len(set(last[x] for x in rest)) != len(rest):
                    continue
                rows = {(1 << first[x]) | (16 << last[x]) for x in sites}
                span = {0}
                for row in rows:
                    span |= {v ^ row for v in span}
                assert len(span) == 16
                good += 1
                later += int(bool(rest))
    assert good > later > 0
    print("pair tests, successful placements, needing second map", 28, good, later)


def changes():
    rng = Random(103944)
    tested = simultaneous = 0
    protected = 0
    for trial in range(12):
        # Four disjoint triples, each read by two gates. The first output
        # chooses one of two test families for all later triples.
        tests = [[[rng.randrange(4) for _ in range(8)] for _ in range(4)] for _ in range(2)]
        tests[1][0] = tests[0][0][:]
        def run(x):
            name = prev = 0
            result = []
            for j, a in enumerate(x):
                val = tests[name][j][a] ^ ((prev * 3 + (prev >> 1)) & 3)
                if j == 0:
                    name = val & 1
                result.append(val)
                prev = val
            return tuple(result)

        def options(x, j, name):
            tab = tests[name][j]
            return [b for b in range(8) if b != x[j] and tab[b] == tab[x[j]]]

        # For each pair of triples require at least one alternative for
        # each mode, including the one actually selected at this input.
        def safe(x, j):
            return all(options(x, j, name) or options(x, j+1, name) for name in (0, 1))

        words = list(product(range(8), repeat=4))
        histogram = Counter(run(x) for x in words)
        for j in (0, 2):
            count = sum(bool(safe(x, j)) for x in words)
            assert count * 2 >= len(words)
            protected += count
        for x in words:
            transcript = run(x)
            name = transcript[0] & 1
            flips = []
            for j in (0, 2):
                if safe(x, j):
                    i = j if options(x, j, name) else j+1
                    flips.append((i, options(x, i, name)[0]))
            fiber = set()
            for mask in range(1 << len(flips)):
                y = list(x)
                for i, (j, b) in enumerate(flips):
                    if mask >> i & 1:
                        y[j] = b
                y = tuple(y)
                assert run(y) == transcript
                fiber.add(y)
                tested += 1
            assert len(fiber) == 2**len(flips) <= histogram[transcript]
            simultaneous += int(len(flips) == 2)
    print("good batch incidences, combinations, both batches", protected, tested, simultaneous)


def adverse():
    # One shared AND. The two single changes at zero preserve it, both together fail.
    assert (0 & 0) == (1 & 0) == (0 & 1) != (1 & 1)
    # Any two-bit word can be made a singleton when a mode is chosen by
    # an external oracle. An unconstrained mode is not earlier history.
    modes = range(4)
    tables = [[int(a == z) for a in modes] for z in modes]
    assert all(sum(tab.count(b) == 1 for b in tab) == 1 for tab in tables)
    assert all(tables[x].count(tables[x][x]) == 1 for x in modes)
    print("shared-reader and external-choice controls passed")


if __name__ == "__main__":
    hashes()
    changes()
    adverse()
