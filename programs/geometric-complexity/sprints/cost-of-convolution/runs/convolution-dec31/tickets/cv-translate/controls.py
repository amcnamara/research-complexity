"""Exact negative tests on the auxiliary simplex, box and the supplied cube.
All scores, tight sets, barycentric coefficients and sign rules are specified.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def subsets(items):
    for size in range(len(items) + 1):
        for chosen in combinations(items, size):
            yield frozenset(chosen)


def shared_centers():
    checks = atoms = 0
    for n in range(2, 8):
        indices = frozenset(range(n))
        coords = [s for s in subsets(indices) if 1 <= len(s) <= 2]
        p = F(1, 8 * n)
        for test in subsets(indices):
            s = len(test)
            if s < 2:
                continue
            outside = indices - test
            # Exact moments of the stated distribution over all tight words.
            moment = {c: F(0) for c in coords}
            total = F(0)
            for word in subsets(indices):
                hit = len(test & word)
                if hit not in (1, 2):
                    continue
                j = len(word & outside)
                prob = p**j * (1 - p)**(len(outside) - j) / (2 * comb(s, hit))
                assert prob > 0
                total += prob
                atoms += 1
                for c in coords:
                    if c <= word:
                        moment[c] += prob
            assert total == 1
            # The auxiliary simplex has only singletons and pairs on this face.
            mixed = 5 * p / (4 * s)
            weights = {}
            for c in coords:
                if c.isdisjoint(test):
                    continue
                if len(c) == 1:
                    weights[c] = F(1, 2 * s) - len(outside) * mixed
                elif c <= test:
                    weights[c] = F(1, s * (s - 1))
                else:
                    weights[c] = mixed
            assert all(w > 0 for w in weights.values())
            assert sum(weights.values()) == 1
            for c in coords:
                residual = moment[c] - sum(w for d, w in weights.items() if c <= d)
                if c <= test:
                    assert residual == 0
                elif len(c) == 1:
                    assert -1 < residual == -p / 4
                elif c & test:
                    assert 0 < residual == p / (4 * s) < 1
                else:
                    assert 0 < residual == p**2 < 1
            score = sum((1 if len(c) == 1 else -1) * moment[c] for c in coords if c <= test)
            assert score == 1
            checks += 1
    return checks, atoms


def cube_labels(blocks, width, *, full=False):
    """Check the forced zero-coordinate lists of the non-target control."""
    n = blocks * width
    rows = frozenset(product(range(blocks), range(2**width)))
    labels = set()
    traces = set()
    fingerprint = {(j, 2**width - 1) for j in range(blocks)}
    comparisons = 0
    for bits in product((0, 1), repeat=n):
        s = sum(bits)
        if s < 2:
            continue
        # Signed tests from the published cube. No unknown support values.
        assert all((((n + 1) * v - s) > 0) == bool(v) for v in bits)
        selected = frozenset(
            (j, sum(bits[j * width + i] << i for i in range(width))) for j in range(blocks)
        )
        required = rows - selected
        assert required not in labels
        labels.add(required)
        traces.add(required & fingerprint)
        if full:
            for sublist in subsets(rows):
                allowed = rows - sublist
                if len({j for j, _ in allowed}) < blocks:
                    continue
                # A feasible product face lies entirely at the designated corner
                # precisely when every remaining choice is the designated one.
                assert (allowed <= selected) == (sublist == required)
                comparisons += 1
    assert len(labels) == 2**n - n - 1
    assert rows == frozenset.union(*labels)
    if width >= 2:
        assert len(traces) == 2**blocks
    else:
        assert len({frozenset(row for row in t if row[0] < n - 2) for t in traces}) == 2**(n - 2)
    return len(labels), comparisons


def joint_inclusions():
    """One specified point challenges every nontrivial antecedent at once."""
    probes = comparisons = 0
    for p in range(1, 6):
        faces = list(product((-1, 0, 1), repeat=p))
        for h in faces:
            s = sum(abs(v) for v in h)
            if not s:
                continue
            probes += 1
            delta = F(1, s) + F(1, 2 * s * s)
            z = [(1 + delta) * v for v in h]
            for face in faces:
                # The domain is the displayed box plus the l1 unit ball.
                excess = sum(max(0, abs(x + side) - 2) if side else max(0, abs(x) - 3)
                             for x, side in zip(z, face))
                refines = all(not side or side == item for side, item in zip(h, face))
                assert (excess > 1) == refines
                comparisons += 1
    return probes, comparisons


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions for these checks")
    print("shared centers and positive atoms", shared_centers())
    print("cube probes and joint comparisons", joint_inclusions())
    for case in [(4, 1), (2, 2), (6, 1), (3, 2), (2, 3), (3, 3), (4, 3)]:
        print("blocks and width", case, "labels and full comparisons",
              cube_labels(*case, full=case[0] * 2**case[1] <= 12))
