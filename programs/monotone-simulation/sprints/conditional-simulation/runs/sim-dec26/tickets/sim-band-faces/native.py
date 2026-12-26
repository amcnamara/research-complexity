"""Finite tests of the two-module restriction and its prices."""
from itertools import combinations, permutations
from math import comb


def controls(u, h, host, a, t, g):
    # Enumerate host matchings explicitly, pruning inessential edges.
    matchings = [set(enumerate(p)) for p in permutations(range(h))
                 if set(enumerate(p)) <= host]
    leaves = sorted(set.union(*matchings))
    assert h <= len(leaves) <= 3*h and g <= a*t
    ell = (u+1)//2
    k = max(ell, h+1)
    graph = [('n', i) for i in range(u)]
    fill_left = [('l', i) for i in range(k-ell)]
    selectors = [('s', i) for i in range(a)]
    panel = [('e', j, x, y) for j in range(t) for x, y in leaves]
    fill_right = [('r', i) for i in range(k-h-1)]
    vertices = graph + fill_left + selectors + panel + fill_right
    # Store the required variables for every possible edge.
    edges = {}
    bits = {}

    def wire(i, j, label=None):
        endpoints = frozenset((i, j))
        assert len(endpoints) == 2 and endpoints not in edges
        if label is not None:
            assert label not in bits
            bits[label] = 1 << len(bits)
        edges[endpoints] = bits.get(label, 0)

    for side, private in [(graph, fill_left), (selectors + panel, fill_right)]:
        for i, j in combinations(private, 2):
            wire(i, j)
        for i in private:
            for j in side:
                wire(i, j)
    for i, j in combinations(graph, 2):
        wire(i, j, (i[1], j[1]))
    for i, j in combinations(panel, 2):
        if i[1] == j[1] and i[2] != j[2] and i[3] != j[3]:
            wire(i, j)
    for i in selectors:
        for j in panel:
            block = i[1]*t + j[1]
            if block < g:
                wire(i, j, (block, j[2], j[3]))
    assert len(bits) == comb(u, 2) + g*len(leaves)

    # Strip the common clique using eitherModule. Exhaust every
    # remaining k-set, including cross-side and mixed-panel sets.
    possible = set()
    for subset in combinations(vertices, k):
        mask = 0
        for pair in combinations(subset, 2):
            req = edges.get(frozenset(pair))
            if req is None:
                break
            mask |= req
        else:
            possible.add(mask)
    expected = {sum(bits[p] for p in combinations(clique, 2))
                for clique in combinations(range(u), ell)}
    expected.update(sum(bits[b, x, y] for x, y in m)
                    for b in range(g) for m in matchings)
    # A large native clique can omit some private filler vertices.
    # It then contains one or more smaller certificates.
    minimal = {m for m in possible
               if not any(a != m and a & m == a for a in possible)}
    assert expected == minimal
    # Check labels independently from minimal certificate equality.
    def enabled(mask, needed):
        return mask & needed == needed

    def target(mask):
        native = any(all(mask & bits[p] for p in combinations(c, 2))
                     for c in combinations(range(u), ell))
        star = any(all(mask & bits[b, x, y] for x, y in m)
                   for b in range(g) for m in matchings)
        return native or star

    for mask in range(1 << len(bits)):
        assert any(enabled(mask, need) for need in possible) == target(mask)
    return comb(len(vertices), k), len(expected), len(possible)-len(minimal), 1 << len(bits)


def module_tests():
    one = {(0, 0)}
    two = {(0, 0), (0, 1), (1, 0), (1, 1)}
    tests = [(5, 1, one, 2, 2, 4), (4, 2, two, 2, 2, 3),
             (5, 2, two, 1, 2, 2), (3, 2, two - {(0, 1)}, 2, 2, 4),
             (6, 1, one, 2, 1, 2), (5, 2, two, 2, 1, 0),
             (4, 3, two | {(2, 2), (1, 2)}, 2, 1, 2)]
    return tuple(map(sum, zip(*(controls(*case) for case in tests))))


def padding_tests():
    counts = capped = 0
    for v in [*range(1024, 8193), 10000, 10001, 10**8-1, 10**8]:
        b = (v+1)//2
        q = comb(v, 2)
        u = a = v//128
        n = comb(u, 2)
        for h in sorted({1, v//768, v//384}):
            t = v//(384*h)
            for e in {h, 3*h}:
                ell = (u+1)//2
                k = max(ell, h+1)
                total = b-k+u+k-ell+a+t*e+k-h-1
                assert total <= b+u+a+t*e <= v
                high = comb(total, 2)
                low = comb(b-k, 2)
                spare = (v-total)*(b-2)
                assert high*3 <= q and (low+spare)*3 >= 2*q
                for width in [2, n, q//5]:
                    for block in [1, min(width//2, n+1)]:
                        g = min(a*t, (width-block)//e)
                        assert block + g*e <= width
                        assert g == a*t or block + (g+1)*e > width
                        counts += 1
                        capped += g == a*t
    return counts, capped


def tilings():
    count = better = worse = 0
    for u in range(6, 84):
        n = comb(u, 2)
        ell = (u+1)//2
        # Turan complement from the part sizes.
        q, r = divmod(u, ell-1)
        top = n - r*comb(q+1, 2) - (ell-1-r)*comb(q, 2)
        span = top-comb(ell, 2)+1
        assert 0 < span <= n
        for w in range(2, min(129, n)+1):
            raw = (span+w-1)//w
            for sub in {1, w//2, w-1, w}:
                j = (span+sub-1)//sub
                assert (j-1)*sub < span <= j*sub
                for m in {2, w+2, 2*w}:
                    lost = min(m-1, (w-sub)//3)
                    old, new = raw*m, j*(m-lost)
                    assert (new < old) == (j*lost > (j-raw)*m)
                    better += new < old
                    worse += new > old
                    count += 1
    return count, better, worse


if __name__ == "__main__":
    print("subsets, minimal, redundant, assignments", *module_tests())
    print("reserves, capacity binds", *padding_tests())
    print("comparisons, improvements, increases", *tilings())
