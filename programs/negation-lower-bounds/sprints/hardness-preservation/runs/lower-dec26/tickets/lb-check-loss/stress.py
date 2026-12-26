"""Independent controls for (10) through (14). All counts are exact."""

from itertools import combinations
from math import comb


def parameters(m):
    n = 7 * m
    g = comb(n, 2).bit_length()
    M = m - (m - g) % 2
    a = (M - g) // 2
    assert a >= 0 and M == 2 * a + g
    return n, g, M, a


def bridge(i):
    return 4*i+1, 4*i+2


def make(m, active, lower):
    edges = {(2*i, 2*i+1) for i in range(2*m)}
    edges |= {bridge(i) for i in active}
    edges |= {(i, i+1) for i in range(4*m, 7*m-1)}
    if lower:
        edges.add((4*m, 7*m-1))
    return frozenset(edges)


def check_graph(m, chosen, lower):
    """Exhibit a permutation from the canonical template and check cycles."""
    n, g, M, a = parameters(m)
    active = chosen if lower else set(range(M)) - chosen
    a_side = a if lower else a + g
    canonical = make(m, range(a_side), lower)
    graph = make(m, active, lower)
    assert len(graph) == 5*m + a_side - int(not lower)
    order = sorted(active) + sorted(set(range(m)) - active)
    pi = [4*i + t for i in order for t in range(4)] + list(range(4*m, n))
    assert sorted(pi) == list(range(n))
    assert {(pi[x], pi[y]) for x, y in canonical} == graph
    # In a degree-two graph every cyclic component is a cycle.
    nbrs = [set() for _ in range(n)]
    for x, y in graph:
        nbrs[x].add(y)
        nbrs[y].add(x)
    assert max(map(len, nbrs)) == 2
    cycles = 0
    left = set(range(n))
    while left:
        stack = [left.pop()]
        vertices = degree_sum = 0
        while stack:
            w = stack.pop()
            vertices += 1
            degree_sum += len(nbrs[w])
            for v in nbrs[w]:
                if v in left:
                    stack.append(v)
                    left.remove(v)
        cyclic = degree_sum == 2 * vertices
        if cyclic:
            cycles += 1
            assert lower and vertices == 3*m
        else:
            assert degree_sum == 2 * (vertices-1)
    assert cycles == int(lower)
    return graph


def incidences(m):
    _, g, M, a = parameters(m)
    U = frozenset(range(M))
    ends = [frozenset(s) for s in combinations(U, a)]
    X = {s: check_graph(m, s, True) for s in ends}
    Y = {h: check_graph(m, h, False) for h in ends}
    rows, cols = ({s: set() for s in ends} for _ in range(2))
    for s, x in X.items():
        for h, y in Y.items():
            if s & h:
                continue
            assert x - y == {(4*m, 7*m-1)}
            assert y - x == {bridge(i) for i in U - s - h}
            rows[s].add(y - x)
            cols[h].add(y - x)
    # Verify distinct sets of reverse differences, not just total degree.
    degree = comb(a+g, g)
    assert all(len(rows[s]) == len(cols[s]) == degree for s in ends)
    return degree * len(ends)


def test_site(m):
    """A targeted site can meet the loss, window and ceiling exactly.
    All choices of marked edges are fixed before tracing any input.
    This checks a local inequality and does not assert a one-site cover.
    """
    n, g, _, a = parameters(m)
    x = make(m, range(a), True)
    f = (4*m, n-1)
    # Use a fixed disjoint pair of endpoint a-sets: leftmost present
    # and rightmost absent. The same site applies to arbitrary inputs.
    y = make(m, range(a+g), False)
    assert x-y == {f}
    W = sorted(y-x)
    assert len(W) == g
    # An identity site can reply with a lossless encoding of its input.
    # First history bit enables this site, second selects upper mode.
    # With mode zero read the third field, otherwise read the fourth.

    def trace(z):
        if z == x:
            return True, False, z, frozenset()
        if z == y:
            return True, True, x, z
        return False, False, z, frozenset()

    hx, hy = trace(x), trace(y)
    assert all(low <= high for low, high in zip(hx, hy))
    assert hx[2] == x and hy[3] == y
    total = 0
    for b in range(1, g):
        for c in range(g-b):
            needed = g-b-c
            r = (needed+1)//2
            add = set(W[:r])
            omit = set(W[r:needed])
            guarded = set(sorted(x & y)[:b-1])
            mode = W[needed]

            def propose(z, hist):
                enabled, upper = hist[:2]
                if not enabled:
                    return frozenset()
                out = (z - omit) | add
                if not upper:
                    out = out - {mode}
                if f not in z:
                    out = out - guarded
                return out

            u, v = propose(x, hx), propose(y, hy)
            assert x <= u and v <= y and len(v) == len(u)+c
            assert propose(y, hx) < v
            frozen = propose(x-{f}, hx)
            assert frozen <= v and len(u-frozen) == len(u-v) == b
            assert len(u-propose(x-{f}, trace(x-{f}))) > b
            left, right = u-x, y-v
            assert len(left)+len(right) <= g-1+b
            assert len((y-x) & left) == r and len((y-x) & right) == needed-r
            assert (y-x) - (left | right) == v-u
            total += 1
    return total


def test_counts(m):
    """Exact hypergeometric tail versus the two counting bounds."""
    n, g, _, a = parameters(m)
    v = a+g
    assert 14*v >= n and 2**g <= n*n
    trials = effective = 0
    for b in range(1, g):
        D = g-1+b
        ell = min(v, D)
        for c in range(g-b):
            r = (g-b-c+1)//2
            actual = sum(comb(ell, i)*comb(v-ell, g-i) for i in range(r, g+1))
            union = comb(D, r) * comb(v-r, a)
            assert actual <= union
            rhs = comb(v, g) * comb(D, r) * g**r
            assert union * v**r <= rhs
            assert 1 <= r <= g and comb(D, r) <= (2*(g-1))**r
            trials += 1
            effective += v**r > 2*comb(D, r)*g**r
    return trials, effective


if __name__ == "__main__":
    print("labelled incidences", sum(incidences(m) for m in range(13, 20)))
    print("saturated local comparisons", sum(test_site(m) for m in (15, 18, 19, 257)))
    sizes = (*range(13, 20), 97, 257, 1024, 65536, 10**6, 2**20, 2**32)
    counts = [test_counts(m) for m in sizes]
    print("exact tails / nontrivial bounds", sum(t for t, _ in counts),
          sum(e for _, e in counts))
