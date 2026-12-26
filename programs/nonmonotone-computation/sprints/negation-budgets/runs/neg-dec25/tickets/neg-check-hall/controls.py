"""Exact finite controls for the Hall review. Run with Python 3 without -O."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, perm


def stars():
    """Check both orientations of a star of one-edge terms on the original boards."""
    tests = 0
    for n in range(1, 8):
        for k in range(1, n + 1):
            for t in range(1, n + 1):
                row = col = 0
                for u, v in product(combinations(range(n), k), combinations(range(n), k - 1)):
                    row += all(0 in u and i not in v for i in range(t))
                    col += all(i in u and 0 not in v for i in range(t))
                assert row == comb(n - 1, k - 1) * comb(n - t, k - 1)
                assert col == (comb(n - t, k - t) if t <= k else 0) * comb(n - 1, k - 1)
                tests += 1
    print(tests, "star parameters, both orientations")


def group():
    """Two ordered prefixes model one group, after removing fixed history."""
    b, length, t = 5, 4, 2
    sequences = list(permutations(range(b), length))
    mass = Counter()
    joint = Counter()
    for rows, cols in product(sequences, repeat=2):
        hits = [frozenset(pairs) for pairs in combinations(zip(rows, cols), t)]
        mass.update(hits)
        joint.update(product(hits, repeat=2))
    assert len(mass) == comb(b, t) ** 2 * perm(t)
    trials = len(sequences) ** 2
    assert all(v * perm(b, t) ** 2 == trials * perm(length, t) for v in mass.values())
    classes = Counter()
    for a, c in product(mass, repeat=2):
        edges = a | c
        j = len(edges)
        if len({r for r, _ in edges}) < j or len({s for _, s in edges}) < j:
            assert joint[a, c] == 0
            classes["conflict"] += 1
        else:
            assert joint[a, c] * perm(b, j) ** 2 == trials * perm(length, j)
            classes[f"overlap {len(a & c)}"] += 1
    print(trials, "prefix pairs,", sum(classes.values()), "event pairs", dict(classes))


def slots():
    """Two singleton attempts on ordered shores of sizes 4 and 3 in a 5 by 5 board.

    The upward family accepts any record hitting a marked edge. Fix the
    slots for attempt one to (0,0) by symmetry. Branch on both endpoints.
    Group by all exposed values and slot choices. Test every possible pair
    of fresh slots at the next attempt, without selecting a favourite edge.
    """
    n = 5
    marked = {(0, 0), (0, 1), (1, 0), (1, 2), (2, 3), (3, 2), (4, 4)}
    branches = [(0, 0)] + list(product(range(1, 4), range(1, 3)))
    counts = Counter()
    for rows, cols in product(permutations(range(n), 4), permutations(range(n), 3)):
        if (rows[0], cols[0]) not in marked:
            continue
        for i, j in branches:
            # Row in slot 0 gets column j. Column 0 gets row i.
            record = frozenset(((rows[0], cols[j]), (rows[i], cols[0])))
            if record & marked:
                continue
            for x, y in product(set(range(4)) - {0, i}, set(range(3)) - {0, j}):
                counts[rows[0], cols[0], i, j, rows[i], cols[j], x, y, rows[x], cols[y]] += 1
    hist = Counter()
    good = Counter()
    for key, multiplicity in counts.items():
        history, pair = key[:-2], key[-2:]
        hist[history] += multiplicity
        if pair in marked:
            good[history] += multiplicity
    assert hist and good
    for history, total in hist.items():
        r, c, i, j, ri, cj, x, y = history
        assert i and j and x not in (0, i) and y not in (0, j)
        available = [e for e in marked if e[0] not in (r, ri) and e[1] not in (c, cj)]
        assert good[history] * (n - 2) ** 2 == total * len(available)
    # A row-only query at the attempt (0,0) could answer (0,3) and
    # leave a second legal attempt (1,0) reusing the named column 0.
    assert (0, 0) in marked and (0, 3) not in marked and (1, 0) in marked
    print(len(hist), "histories and fresh slot choices,", sum(hist.values()), "continuations")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimizations to enable assertions.")
    stars()
    group()
    slots()
