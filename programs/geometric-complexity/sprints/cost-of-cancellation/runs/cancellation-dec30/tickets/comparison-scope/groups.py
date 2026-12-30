"""Finite value and tie tests for the directed group construction. Costs in quarters."""
from itertools import combinations, permutations, product

from ties import best, separates, subsets


def checks(weights, relation, requests):
    groups = [frozenset((i, i + 1)) for i in range(0, len(weights), 2)]
    labels = frozenset(range(len(weights)))
    totals = [sum(weights[v] for v in group) for group in groups]

    def cost(cut):
        return sum(weights[v] if v in labels else 4 for v in cut)

    def display(threshold):
        arcs = set()
        centers = []
        for i, j in relation:
            if min(totals[i], totals[j]) >= threshold:
                center = (i, j)
                centers.append(center)
                arcs.update((u, center) for u in groups[i])
                arcs.update((center, v) for v in groups[j])
            else:
                arcs.update(product(groups[i], groups[j]))
        return arcs, subsets(list(labels) + centers)

    displays = [display(t) for t in (0, 5, 4)]
    mismatches = 0
    for a, b in requests:
        data = []
        for arcs, deletions in displays:
            value, opt = best(cost, (c for c in deletions if a & b <= c
                                     and separates(arcs, a, b, c)))
            data.append((value, opt, {c & labels for c in opt}))
        original, values, ties = data
        assert original[0] == values[0] and original == ties
        mismatches += original[2] != values[2]
    return mismatches


def four_labels():
    labels = subsets(range(4))
    requests = list(product(labels, repeat=2))
    count = lost = 0
    for relation in subsets([(0, 1), (1, 0)]):
        for left, right in product(((1, 2), (1, 3), (2, 2), (2, 3), (4, 4)), repeat=2):
            lost += checks(left + right, relation, requests)
            count += len(requests)
    assert lost > 0
    print(f"Four labels: {count} tests, {lost} changes of traces in the values-only graph")


def six_labels():
    labels = frozenset(range(6))
    groups = [frozenset((i, i + 1)) for i in range(0, 6, 2)]
    requests = []
    for a, b in permutations(groups, 2):
        forced = labels - (a | b)
        requests.append((a | forced, b | forced))
    for a in groups:
        requests.extend(((a, labels - a), (labels - a, a)))
    count = 0
    for relation in subsets(list(permutations(range(3), 2))):
        for w in ((2, 2, 2, 2, 2, 2), (1, 2, 1, 3, 2, 3), (2, 3, 2, 3, 2, 3)):
            checks(w, relation, requests)
            count += len(requests)
    print(f"Six labels: {count} tests across all 64 relations")


def merged_centers():
    # Four groups, at half price per label. Probe residual cuts with no terminals,
    # costing at most one after all labels outside the displayed groups are forced.
    groups = [frozenset((i, i + 1)) for i in range(0, 8, 2)]
    labels = frozenset(range(8))
    cells = list(permutations(range(4), 2))

    def signature(first=None, second=None):
        arcs, centers = set(), set()
        for i, j in cells:
            center = first if (i, j) == second else (i, j)
            centers.add(center)
            arcs.update((u, center) for u in groups[i])
            arcs.update((center, v) for v in groups[j])
        sig = []
        for i, j in cells:
            a, b = groups[i], groups[j]
            forced = labels - (a | b)
            sig.append(any(separates(arcs, a, b, forced | {c}) for c in centers))
        for i in range(4):
            u, v = groups[i]
            sig.append(separates(arcs, {u}, {v}, labels - {u, v}))
            for j, k in combinations(sorted(set(range(4)) - {i}), 2):
                left, right = groups[i], groups[j] | groups[k]
                forced = labels - (left | right)
                for a, b in ((left, right), (right, left)):
                    sig.append(not any(separates(arcs, a, b, forced | {c})
                                       for c in centers))
        return sig

    baseline = signature()
    assert all(baseline)
    failed = sum(signature(i, j) != baseline for i, j in combinations(cells, 2))
    assert failed == 66
    print("Four groups: all 66 single identifications lose a required test")


if __name__ == "__main__":
    four_labels()
    six_labels()
    merged_centers()
