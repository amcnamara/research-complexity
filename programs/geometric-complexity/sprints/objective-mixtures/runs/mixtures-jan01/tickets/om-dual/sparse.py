"""Exact incidences for the sparse uniform mixtures in support.md."""

from collections import defaultdict
from itertools import combinations, product


def run(r, t, u, p):
    k = 3 * r
    modes = [(2*a, 2*a+1) for a in range(t)]
    items = range(2*t, 2*t+u)
    anchors = range(2*t+u, 2*t+u+p-1)
    fillers = range(anchors.stop, anchors.stop+r-2-t)
    assert 0 < t <= r-2 and fillers.stop <= k
    checks = [(i, e) for i in items for e in anchors]

    def subsets(points):
        return sum(1 << i for i in points)

    def masks(tags):
        for i, e in checks:
            use = [a if tags[j*u+i-items.start] > e-anchors.start+1 else b
                   for j, (a, b) in enumerate(modes)]
            yield subsets([*fillers, *use, i, e])

    def display(tags):
        for j, (a, _) in enumerate(modes):
            for level in range(1, p):
                yes = [i for i in items if tags[j*u+i-items.start] <= level]
                comp = [e for e in anchors if e-anchors.start+1 > level]
                yield subsets([a, *yes, *comp])

    def legal(word, family):
        return all((mask & word).bit_count() in (1, 2) for mask in family)

    groups = defaultdict(list)
    controls = ([(a,) for a, b in modes]
                + [(a, c) for (a, b), (c, d) in combinations(modes, 2)]
                + [(a, e) for a, b in modes for e in anchors])
    control_masks = [subsets(keys) for keys in controls]
    for tags in product(range(1, p+1), repeat=t*u):
        family = tuple(masks(tags))
        assert len(set(family)) == u*(p-1)
        assert all(mask.bit_count() == r for mask in family)
        assert all(legal(w, family) for w in display(tags))
        counts = tuple(sum(mask & c == c for mask in family) for c in control_masks)
        groups[counts].append(tags)
    group = max(groups.values(), key=len)
    families = [tuple(masks(tags)) for tags in group]
    assert len(group) > 1 and len(set(families)) == len(group)
    # Check all pair counts, not just those used in the pigeonhole argument.
    changing = []
    for i, j in combinations(range(k), 2):
        c = subsets([i, j])
        freqs = {sum(mask & c == c for mask in fam) for fam in families}
        if len(freqs) > 1:
            assert i < 2*t and j in items
            changing.append((i, j))
    assert changing
    for i, tags in enumerate(group):
        words = tuple(display(tags))
        for j, fam in enumerate(families):
            assert all(legal(w, fam) for w in words) == (i == j)
    print("arrays", p**(t*u), "largest common group", len(group),
          "ordered comparisons", len(group)**2, "varying pairs", len(changing))

    # All flag choices in one mode, including choices inconsistent with tag order.
    x = tuple(subsets(w) for l in range(u+p)
              for w in combinations([*items, *anchors], l))
    values = [[(word & subsets(pair)).bit_count() for pair in checks] for word in x]
    traces = {}
    for flags in product((0, 1), repeat=len(checks)):
        face = tuple(i for i, v in enumerate(values)
                     if all(a+d in (1, 2) for a, d in zip(v, flags, strict=True)))
        if not face:
            continue
        deviations = [sum(values[i][j]-1 for i in face) for j in range(len(flags))]
        signs = tuple((z > 0) - (z < 0) for z in deviations)
        assert traces.setdefault(signs, face) == face
        same = tuple(i for i, v in enumerate(values)
                     if all(a in (1, 1+sgn) for a, sgn in zip(v, signs, strict=True)))
        assert face == same
    print("single-mode flags", 2**len(checks), "distinct nonempty traces", len(traces))


if __name__ == "__main__":
    run(4, 2, 4, 3)
    run(6, 2, 3, 4)
