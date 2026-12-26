"""Finite checks of the counting argument, independent of field arithmetic."""
from itertools import combinations, permutations, product
from math import comb


def variation(xs):
    return sum(abs(a - b) for a, b in zip(xs, xs[1:]))


def rounding():
    cases = 0
    width = 2
    intervals = [range(2), range(2, 4), range(4, 5)]
    descriptions = {}
    for offsets in product(range(-3, 4), repeat=5):
        price = variation(offsets)
        code = tuple(offsets[part.start] // width for part in intervals)
        descriptions.setdefault(price, set()).add(code)
        assert variation(code) <= price // width + len(intervals)
        bad = 0
        for left, part in zip(code, intervals):
            if variation([offsets[i] for i in part]) > width:
                bad += 1
            else:
                assert all(abs(offsets[i] - width * left) <= 2 * width for i in part)
        assert bad <= price // width
        cases += 1
    b = len(intervals)
    for price, codes in descriptions.items():
        assert len(codes) <= 11 * 2**b * comb(price // width + 2*b, b)
    return cases


def matching():
    # Repeated values, repeated reference positions, arbitrary target order.
    u = (4, 2, 5, 4, 3)
    a = (0, 0, 1, 1, 0)
    cases = 0
    for take in range(1, 6):
        for indices in combinations(range(5), take):
            for targets in permutations(range(1, 6), take):
                by_index = dict(zip(indices, targets))
                shifts = [p - u[i] for i, p in by_index.items()]
                d = shifts[0]
                extended = []
                for i in range(5):
                    if i in by_index:
                        d = by_index[i] - u[i]
                    extended.append(d)
                assert variation(extended) == variation(shifts)
                assert len({(by_index[i], a[i]) for i in indices}) == take
                cases += 1
    # If distinctness were dropped, these two matches collapse.
    assert len({(3, a[i]) for i in (0, 1)}) == 1
    return cases


def cut_matching():
    """The first positions and signs suffice to reset displacements."""
    k = 5
    cases = 0
    for size in range(1, k+1):
        for indices in combinations(range(1, k+1), size):
            for targets in permutations(range(1, k+1), size):
                # Zero means continue. A sign starts a new piece.
                for first in (-1, 1):
                    for tail in product((-1, 0, 1), repeat=size-1):
                        starts = (first, *tail)
                        cuts = [j for j, x in enumerate(starts) if x]
                        source = [indices[j] for j in cuts]
                        anchors = [targets[j] for j in cuts]
                        unordered = sorted(anchors)
                        order = [unordered.index(x) for x in anchors]
                        ref = {}
                        for h, j in enumerate(cuts):
                            end = source[h+1] if h+1 < len(cuts) else k+1
                            for i in range(source[h], end):
                                ref[i] = unordered[order[h]] + starts[j]*(i - source[h])
                                assert -k <= ref[i] <= 2*k
                        offsets = [p-ref[i] for i, p in zip(indices, targets)]
                        price = 0
                        for j, sign in enumerate(starts):
                            if sign:
                                assert offsets[j] == 0
                                orientation = sign
                            else:
                                price += abs(targets[j] - targets[j-1]
                                             - orientation*(indices[j] - indices[j-1]))
                        assert variation(offsets) <= 2*price
                        cases += 1
    return cases


def incidence():
    cases = 0
    for n in range(1, 6):
        for t in range(1, n + 1):
            subsets = [set(xs) for xs in combinations(range(n), t)]
            for size in range(1, len(subsets) + 1):
                for family in combinations(subsets, size):
                    d = max((len(x & y) for x, y in combinations(family, 2)), default=0)
                    sq = sum(sum(i in x for x in family)**2 for i in range(n))
                    assert (t*size)**2 <= n*sq
                    assert sq + size*d <= size*t + size**2*d
                    assert size*(t*t - d*n) <= n*(t-d)
                    cases += 1
    return cases


def thinning():
    cases = 0
    vertices = set(range(4))
    arcs = list(permutations(sorted(vertices), 2))
    for bits in product((0, 1), repeat=len(arcs)):
        edges = {edge for edge, bit in zip(arcs, bits) if bit}
        bound = max(sum(x == i for x, _ in edges) for i in vertices)
        remaining = vertices.copy()
        picked = set()
        while remaining:
            neighbors = {i: {j for j in remaining if (i, j) in edges or (j, i) in edges}
                         for i in remaining}
            i = min(remaining, key=lambda v: len(neighbors[v]))
            assert len(neighbors[i]) <= 2*bound
            picked.add(i)
            remaining -= neighbors[i] | {i}
        assert not any(i in picked and j in picked for i, j in edges)
        assert len(vertices) <= len(picked)*(2*bound + 1)
        cases += 1
    return cases


if __name__ == "__main__":
    for check in (rounding, matching, cut_matching, incidence, thinning):
        print(check.__name__, check())
