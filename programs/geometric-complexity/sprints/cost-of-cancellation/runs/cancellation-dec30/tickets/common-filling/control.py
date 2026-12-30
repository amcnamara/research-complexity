"""Fixed finite controls for ambient.md. No input instances or search interface."""
from collections import defaultdict
from itertools import combinations, product


def sphere():
    # The boundary of one 4-simplex. Label each triangle by its opposite pair.
    vertices = range(5)
    pairs = list(combinations(vertices, 2))
    triangles = [set(vertices) - set(p) for p in pairs]
    edges = [sum(1 << i for i, e in enumerate(pairs) if set(e) <= t) for t in triangles]
    chains = defaultdict(set)
    for f in range(1024):
        b = 0
        for j, row in enumerate(edges):
            if f >> j & 1:
                b ^= row
        chains[b].add(f)
    assert len(chains) == 64
    # The 16 cut vectors fixing the first tetrahedron.
    cuts = {}
    for s in range(0, 32, 2):
        cuts[s] = sum((((s >> i) ^ (s >> j)) & 1) << k
                      for k, (i, j) in enumerate(pairs))
    assert len(set(cuts.values())) == 16
    tests = mixed = 0
    for fiber in chains.values():
        ref = min(fiber)
        assert {ref ^ cut for cut in cuts.values()} == fiber
        # A specified, possibly nonminimal set of tetrahedra meeting ref.
        chosen = {i for k, (i, j) in enumerate(pairs) if ref >> k & 1}
        # Normalize on any chosen tetrahedron, or use the original table.
        base = min(chosen, default=0)
        group = defaultdict(list)
        for s, cut in cuts.items():
            norm = (s ^ 31) if s >> base & 1 else s
            key = tuple(norm >> i & 1 for i in sorted(chosen))
            group[key].append((norm, ref ^ cut))
        assert len(group) <= 1 << max(0, len(chosen)-1)
        for size in (0, 1, 2):
            for missing in combinations(range(10), size):
                mask = sum(1 << k for k in missing)
                allowed = [f for f in fiber if not f & mask]
                if not allowed:
                    continue
                costs = {f: f.bit_count() for f in allowed}
                spread = max(costs.values()) - min(costs.values())
                tests += 1
                mixed += bool(ref & mask)
                for candidates in group.values():
                    entries = {s: f for s, f in candidates if not f & mask}
                    if not entries:
                        continue
                    # A redundant normalization when ref is empty is harmless.
                    # Distinct nonconstant columns are the free potentials.
                    vec = {i: tuple(s >> i & 1 for s in entries) for i in vertices}
                    free = {v for v in vec.values() if len(set(v)) > 1}
                    assert len(entries) == 1 << len(free)
                    if free:
                        # Every pair of different tetrahedra shares a face here.
                        assert len(free)-1 <= spread
                        for k, (i, j) in enumerate(pairs):
                            if vec[i] != vec[j] and vec[i] in free and vec[j] in free:
                                assert not ((ref | mask) >> k & 1)
                    winners = {s for s, f in entries.items() if costs[f] == min(costs.values())}
                    for s, t in combinations(winners, 2):
                        assert s & t in winners and s | t in winners
                        assert entries[s] ^ entries[t] == entries[s & t] ^ entries[s | t]
                        assert entries[s] & entries[t] == entries[s & t] & entries[s | t]
    print("sphere cases", tests, "with forbidden reference triangles", mixed)


def simplex():
    words = list(product((0, 1), repeat=3))
    states = 0
    for present in product((0, 1), repeat=3):
        graph = [e for f, e in zip(present, combinations(range(3), 2)) if f]
        alpha = max(sum(x) for x in words if all(not (x[i] and x[j]) for i, j in graph))
        for mask in range(256):
            selected = [x for i, x in enumerate(words) if mask >> i & 1]
            if all(len({(x[i], x[j]) for x in selected}) <= 2 for i, j in graph):
                assert len(selected) <= 1 << alpha
                states += 1
    print("local two-state families", states)


def midpoint():
    # Check the closed-form integer and half-integer samples, including adverse errors.
    probes = 0
    for n in (4, 6, 8):
        for j in range(2**n-1):
            def score(twice_t, y):
                return 5*(twice_t*y-y*y)
            left = score(2*j, j)
            right = score(2*j+2, j+1)
            half = score(2*j+1, j)
            assert half == score(2*j+1, j+1)
            assert left+right-2*half == 5
            assert (left-1)+(right-1) > 2*(half+1)
            probes += 1
    print("strict gaps", probes)


if __name__ == "__main__":
    sphere()
    simplex()
    midpoint()
