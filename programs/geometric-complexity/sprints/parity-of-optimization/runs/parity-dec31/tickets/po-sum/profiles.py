"""Finite wall and padding certificates. No optimization oracle is used."""
from collections import defaultdict
from itertools import combinations, permutations, product

from controls import add, dot, parity, scale


def change(x, y):
    return parity(add(x, y))


def xor_compatible(left, right):
    d = change(left[-1], right[-1])
    return all(change(x, y) in {(0, 0, 0), d}
               for x, y in zip(left, right, strict=True))


def check_forest(edges):
    components = {}
    for u, v in edges:
        a = components.get(u, {u})
        b = components.get(v, {v})
        assert a.isdisjoint(b)
        for z in a | b:
            components[z] = a | b


def four_labels():
    # The four competing points of Cross.lean's 'base' in this exact order.
    labels = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 1)]
    # The price-independent slope records at the two additions.
    fixed = ((1, 1, 0), (1, 1, 1))
    records = {}
    options = defaultdict(set)
    for order in permutations(labels):
        scores = [order.index(labels[0]) - order.index(x) for x in labels]
        _, a, b, abc = scores
        w = (a, b, abc - a - b)
        assert [dot(x, w) for x in labels] == scores
        assert scores[labels.index(order[0])] > scores[labels.index(order[1])]
        left = next(x for x in order if x in labels[:2])
        right = next(x for x in order if x in labels[2:])
        trace = fixed + (left, right, order[0])
        records[order] = (w, trace)
        options[order[0]].add(trace)
    all_profiles = set(t for _, t in records.values())
    assert len(all_profiles) == 8
    assert all(len(options[x]) == 2 for x in labels)

    # The vertices after adding twice every gate. The recorded order
    # exposes the claimed vertex strictly among all profile images.
    padded = {t: add(t[-1], scale(2, add(*t))) for t in all_profiles}
    assert len(set(padded.values())) == 8
    wall_edges = defaultdict(set)
    for order, (w, t) in records.items():
        assert parity(padded[t]) == t[-1]
        assert all(dot(padded[t], w) > dot(padded[z], w)
                   for z in all_profiles if z != t)
        u, v, p, q = order
        w2, t2 = records[(v, u, p, q)]
        middle = add(w, w2)
        assert dot(middle, u) == dot(middle, v) > dot(middle, p) > dot(middle, q)
        assert dot(middle, padded[t]) == dot(middle, padded[t2])
        assert all(dot(middle, padded[t]) > dot(middle, padded[z])
                   for z in all_profiles if z not in (t, t2))
        assert xor_compatible(t, t2)
        wall_edges[change(u, v)].add(tuple(sorted((t, t2))))
    assert len(wall_edges) == 6
    assert sum(map(len, wall_edges.values())) == 8
    for chosen in product(*wall_edges.values()):
        check_forest(chosen)
        assert len({v for e in chosen for v in e}) >= 7

    counts = []
    for chosen in product(*(options[x] for x in labels)):
        compatible = [(l, r) for l, r in combinations(chosen, 2)
                      if xor_compatible(l, r)]
        check_forest(compatible)
        counts.append(len(compatible))
        # Both substitutions occupy strict midpoints at the common zero tie.
        for l, r in combinations(chosen, 2):
            if xor_compatible(l, r):
                continue
            i = next(i for i in range(len(l))
                     if l[i] != r[i] and change(l[i], r[i]) != change(l[-1], r[-1]))
            for x, y in ((l, r), (r, l)):
                rest = add(padded[x], scale(-2, x[i]))
                cross = add(rest, x[i], y[i])
                far = add(rest, scale(2, y[i]))
                assert far != padded[x] and add(padded[x], far) == scale(2, cross)
            assert any(change(x[-1], change(x[i], y[i])) not in labels
                       for x, y in ((l, r), (r, l)))
    assert len(counts) == 16 and max(counts) <= 3
    print("four labels: 24 orders, 8 profiles, 8 wall edges, 6 differences, "
          f"16 transversals with {min(counts)}..{max(counts)} compatible pairs")


def payload():
    # Project each fixed-anchor label onto its payload singles and its
    # anchor-payload pairs. Both projections must be the same bit string.
    k = 5
    words = list(product(range(2), repeat=k))
    zero = (0,) * k
    inside = {x: x + zero for x in words}
    outside = {x: zero + x for x in words}
    labels = {x + x for x in words}
    assert len(set(inside.values())) == len(set(outside.values())) == len(labels)
    assert {change(inside[x], outside[x]) for x in words} == labels
    failures = 0
    for x, y in permutations(words, 2):
        assert change(inside[x], outside[y]) not in labels
        failures += 1
    assert failures == len(labels) * (len(labels) - 1)
    print(f"anchored padding: {len(labels)} disjoint pairs, {failures} forbidden ordered crosses")


if __name__ == "__main__":
    assert __debug__, "run with assertions enabled"
    four_labels()
    payload()
