"""Count both conditional laws of partners.md on small sets."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def first_exposure():
    # v=8, h=4. Row a=0 ends with two outsiders. Partner z=1
    # has a reference prefix of two outsiders if core, otherwise
    # an independent outside graph and one cross neighbor per core row.
    labels = set(range(8))
    trials = Counter()
    for inside in (False, True):
        hist = defaultdict(Counter)
        for rest in combinations(range(2, 8), 3 - inside):
            C = {0, *rest}
            if inside:
                C.add(1)
            out = labels - C
            for pair in combinations(sorted(out), 2):
                S = (C - {0}) | set(pair)
                if inside:
                    options = [((C - {1}) | set(two), 1)
                               for two in combinations(sorted(out), 2)]
                else:
                    options = []
                    # At the center, membership of z in the final pair
                    # makes its earlier membership equiprobable if present.
                    for bits in product((0, 1), repeat=7):
                        T = {i for i, bit in zip(sorted(labels - {1}), bits) if bit}
                        if 0 in T and 1 not in S:
                            continue
                        mass = 3 ** len(C - {0} - T)
                        options.append((T, mass))
                for T, mass in options:
                    cell0, cell1 = S - T - {1}, (S & T) - {1}
                    k0, k1 = len(C & cell0), len(C & cell1)
                    key = frozenset(S), frozenset(T), k0, k1
                    part = frozenset(C & cell0), frozenset(C & cell1)
                    hist[key][part] += mass
                    trials["row exposures"] += 1
        for (S, T, k0, k1), hist0 in hist.items():
            assert len(hist0) == comb(len(S - T - {1}), k0) * comb(len((S & T) - {1}), k1)
            assert len(set(hist0.values())) == 1
            trials["core partner" if inside else "outside partner"] += 1
    return trials


def intersections():
    # Three active rows with two nominated outside partners, one shared.
    W = {0, 1}
    rows = [{0, 1, 2, 3, 4, 5}, {0, 2, 3, 4, 6, 7}, {0, 1, 3, 5, 6, 7}]
    samples = [[frozenset(s) for s in combinations(sorted(row), 2)] for row in rows]
    cells = defaultdict(list)
    for batches in product(*samples):
        cell = tuple(z & W for z in batches)
        cells[cell].append(tuple(z - W for z in batches))
    joint = predicted = 0
    for cell, residuals in cells.items():
        sizes = [2 - len(hit) for hit in cell]
        expected = prod(comb(len(r - W), s) for r, s in zip(rows, sizes))
        assert expected == len(residuals) == len(set(residuals))
        # Every target below may depend on the ENTIRE tuple of intersections.
        index = sum((i + 1) * (1 + x) for i, hit in enumerate(cell) for x in hit)
        targets = [sorted(row - W)[(index + i) % len(row - W)] for i, row in enumerate(rows)]
        miss = sum(all(y not in rem for y, rem in zip(targets, r)) for r in residuals)
        exp_miss = prod(comb(len(r - W) - 1, s) for r, s in zip(rows, sizes))
        assert miss == exp_miss
        joint += miss
        predicted += exp_miss
    assert predicted == joint
    total = prod(map(len, samples))
    return len(cells), total, joint, Fraction(joint, total)


if __name__ == "__main__":
    print(dict(first_exposure()))
    print("intersection classes, tuples, joint misses, probability", *intersections())
