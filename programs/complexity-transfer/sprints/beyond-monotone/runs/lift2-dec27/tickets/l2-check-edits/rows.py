"""Small independent tests for the four row promises. Standard library only."""

from collections import Counter
from functools import cache
from itertools import combinations, product

ALL = (1 << 16) - 1


@cache
def equation(normal, rhs=0):
    return sum(1 << x for x in range(16) if (normal & x).bit_count() % 2 == rhs)


PLANES = {equation(a, b) for a in range(1, 16) for b in range(2)}


def erasures(row, n):
    ones = [1 << x for x in range(16) if row >> x & 1]
    for removed in combinations(ones, n):
        yield row ^ sum(removed)


def row_tests():
    # Intersection of all containing hyperplanes is the affine closure.
    closure = []
    types = Counter()
    for w in range(ALL + 1):
        hull = ALL
        containing = 0
        for h in PLANES:
            if not w & ~h:
                hull &= h
                containing += 1
        closure.append(hull)
        if w.bit_count() <= 2:
            assert hull == w
        if w.bit_count() == 3:
            assert hull.bit_count() == 4
        if w.bit_count() >= 5:
            assert containing <= 1
            types["plane" if containing else "free"] += 1
    for original in PLANES | {0, ALL}:
        for n in range(4):
            for w in erasures(original, n):
                assert closure[w] == original
    borders = {h & j for h, j in combinations(PLANES, 2) if h & j}
    assert all(w.bit_count() == 4 and closure[w] == w for w in borders)
    assert borders == {w for h in PLANES for w in erasures(h, 4)
                       if closure[w] != h}
    assert len(borders) == 140
    print("All 65536 rows,", dict(types), "dense,", len(borders), "ambiguous fours")

    # Two candidate ports imply common extension, three need not.
    for mask in range(1 << 4):
        choices = [s for s in range(4) if mask >> s & 1]
        if all(a & b for a, b in product(choices, repeat=2)):
            assert any(all(c & bit for c in choices) for bit in (1, 2))
    assert (3 & 5) and (5 & 6) and (6 & 3) and not (3 & 5 & 6)


def triangle():
    # Three external labels plus the internal cycle in cyclic order.
    signatures = Counter()
    for out in product(range(2), repeat=3):
        for cycle in product(range(2), repeat=3):
            if all(cycle[i - 1] + cycle[i] + out[i] == 2 for i in range(3)):
                signatures[out] += 1
    assert signatures == {s: 1 for s in product(range(2), repeat=3) if sum(s) % 2 == 0}
    print("Nonzero even triples on each triangle give", dict(signatures))


def deletion_tests():
    # Cases for the separate construction. First coordinates carry the guest.
    costs = Counter()

    def check(kind, word, normal, rhs=0):
        source = equation(normal, rhs)
        assert word & ~source == 0
        count = (source ^ word).bit_count()
        assert count <= 4
        costs[kind, count] += 1

    for normal in (3, 5, 6):
        check("equality", equation(3) & equation(5), normal)
    for d in (2, 3):
        data = (1 << d) - 1
        for spare in range(1 << d, 16, 1 << d):
            for signal in range(2):
                for rhs in range(2):
                    if rhs and not signal:
                        continue
                    check("fork/path", equation(data, rhs) & equation(spare),
                          data * signal + spare, rhs)
    for spare in range(2, 16, 2):
        for enabled, signal in ((0, 0), (0, 1), (1, 0)):
            check("switch", equation(spare) & (ALL if enabled else equation(1)),
                  signal + spare)
    for spare in range(16):
        check("unused", equation(spare), spare)
    # Zero derivative on all four wires would spoil the four-deletion budget.
    assert (equation(0) ^ equation(7)).bit_count() == 8
    print("Deletion cases by type and cost", dict(costs))


# A mixed fixture for the two reachability rails. Bit positions within each
# row are ordered by increasing neighbor. All statements are for K5 only.
V = range(5)
EDGES = list(combinations(V, 2))
ADJ = [[u for u in V if u != v] for v in V]


def local(w, u):
    return sum(((w >> EDGES.index(tuple(sorted((u, v))))) & 1) << j
               for j, v in enumerate(ADJ[u]))


def dense_fixture(words):
    if 0 in words:
        return False
    if min(x.bit_count() for x in words) < 5:
        return True
    labels = [[(m, b) for m in range(1, 16) for b in range(2)
               if not (w & ~equation(m, b))] for w in words]
    assert all(len(row) <= 1 for row in labels)
    # Multiple possible literal values at free rows are both enabled.
    m = [row[0][0] if row else 0 for row in labels]
    b = [row[0][1] if row else 0 for row in labels]
    on = [{v for j, v in enumerate(ADJ[u]) if not labels[u] or m[u] >> j & 1}
          for u in V]
    off = [{v for j, v in enumerate(ADJ[u]) if not labels[u] or not m[u] >> j & 1}
           for u in V]
    flexible = {u for u in V if not labels[u] or any(u in off[v] for v in on[u])}
    reach = [{u} for u in V]
    missing = [set(V) - {u} for u in V]
    for _ in range(4):
        reach = [{u}.union(*(reach[v] for v in on[u])) for u in V]
        missing = [set(ADJ[u]).intersection(*(missing[v] for v in ADJ[u]
                                              if v not in off[u])) for u in V]
    for u in V:
        if reach[u] & flexible:
            continue
        assert reach[u].isdisjoint(missing[u]) and reach[u] | missing[u] == set(V)
        assert all(labels[v] for v in reach[u])
        if sum(b[v] for v in reach[u]) % 2:
            return False
    return True


def mixed_tests():
    # A triangle component and two full rows, with every global edge address.
    cycle = sum(1 << i for i, (u, v) in enumerate(EDGES) if v <= 2)
    masks = [local(cycle, u) for u in V]
    # Fix one erased subset per count. Every odd XOR of right sides
    # is realizable with one fixed odd public charge on the connected host.
    cases = 0
    for offsets in range(8):
        if offsets.bit_count() % 2 == 0:
            continue
        bob = [equation(m, offsets >> u & 1) for u, m in enumerate(masks)]
        for n in product(range(4), repeat=5):
            words = [next(erasures(h, k)) for h, k in zip(bob, n)]
            assert not dense_fixture(words)
            cases += 1
    assert not dense_fixture([0] + [ALL] * 4)
    for w in range(1 << len(EDGES)):
        ports = [local(w, u) for u in V]
        for structure in (masks, [1, 2, 4, 8, 0]):
            rows = [equation(m, (m & x).bit_count() % 2) for x, m in zip(ports, structure)]
            assert dense_fixture(rows)
            rows[w % 5] = 1 << ports[w % 5]
            assert dense_fixture(rows)
    print("Mixed K5 fixtures:", cases, "negative deletions,", 1024, "address words")


if __name__ == "__main__":
    row_tests()
    triangle()
    deletion_tests()
    mixed_tests()
