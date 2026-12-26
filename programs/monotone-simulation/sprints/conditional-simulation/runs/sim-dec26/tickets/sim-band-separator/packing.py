"""Finite checks of the switch construction, its capacity, and two bad relaxations."""

from itertools import combinations, product
from math import prod


def switches(a, m, d):
    # Vertices 0 through a-1 are anchors. The next d blocks have m candidates
    # followed by m selectors each. All pairs start joined.
    k = a + m * d
    vertices = range(a + 2 * m * d)
    edges = set(combinations(vertices, 2))
    groups = []
    for i in range(d):
        base = a + 2 * m * i
        selectors = range(base + m, base + 2 * m)
        edges.difference_update(combinations(selectors, 2))
        edges.difference_update((base+j, base+m+j) for j in range(m))
        groups.append([(alpha, base+j) for j in range(m) for alpha in range(a)])
    # Enumerate local k-sets on this *fixed* switch gadget.
    cliques = [set(combinations(c, 2)) for c in combinations(vertices, k)]
    full = [c for c in cliques if c <= edges]
    assert len(full) == (m+1)**d
    cuts = list(product(*groups))
    witnesses = []
    for cut in cuts:
        remaining = edges.difference(cut)
        hit = [c for c in full if c <= remaining]
        assert len(hit) == 1
        for group, (_, deleted) in zip(groups, cut):
            for e in group:
                assert (e in hit[0]) == (e[1] != deleted)
        witnesses.append(hit[0])
    for i, j in combinations(range(len(cuts)), 2):
        same = all(e[1] == f[1] for e, f in zip(cuts[i], cuts[j]))
        assert same == (witnesses[i] == witnesses[j])
        assert same == any(c.isdisjoint(cuts[i]+cuts[j]) for c in full)
        assert len(set(cuts[i]) ^ set(cuts[j])) <= 2*d
    print("a M d", a, m, d, "full k-sets", len(full), "patterns", len(cuts))
    return groups, cuts, witnesses


def capacity(a, m, d):
    groups, cuts, witnesses = switches(a, m, d)
    # For each nonempty family take the forced ones from its unique cliques
    # and the forced zeros from its cuts. Their intersection must vary.
    best = [0] * (a*m*d+1)
    for mask in range(1, 1 << len(cuts)):
        selected = [i for i in range(len(cuts)) if mask >> i & 1]
        forced = set().union(*(witnesses[i] for i in selected))
        zeros = set().union(*(cuts[i] for i in selected))
        varying = forced & zeros
        b = len(varying)
        limits = [max(a, len(varying.intersection(g))) for g in groups]
        assert len(selected) <= prod(limits)
        assert len(selected) * d**d <= (a*d+b)**d
        # Select all common allowed edges plus the required ones in each case.
        # No further coordinates need vary in this box.
        choices = [witnesses[i] & zeros for i in selected]
        assert set.union(*choices) - set.intersection(*choices) == varying
        best[b] = max(best[b], len(selected))
    for b in range(len(best)):
        best[b] = max(best[:b+1])
        optimum = max(prod(max(a, t) for t in allocation)
                      for allocation in product(range(a*m+1), repeat=d)
                      if sum(allocation) <= b)
        assert best[b] == optimum
    print("nonempty families", (1 << len(cuts))-1, "maxima", best)


def endpoints():
    # x1 or (x2 and z_2) agrees with x1 on all low inputs and leaks high.
    def bad(x, t):
        return x[0] or (x[1] and t >= 2)

    words = list(product((0, 1), repeat=2))
    assert all(bad(x, 2-sum(x)) == x[0] for x in words)
    assert [x for x in words if bad(x, 3-sum(x)) != x[0]] == [(0, 1)]
    # At the first active weight the two terms of OR need different inputs.
    assert all(any(x) == (x[0] or x[1]) for x in words)
    assert all(any(sum(x) == 1 and not x[i] for x in words) for i in range(2))
    print("leak and distributed first layer reproduced")


if __name__ == "__main__":
    endpoints()
    capacity(2, 2, 2)
    capacity(1, 3, 2)
    switches(3, 3, 2)
