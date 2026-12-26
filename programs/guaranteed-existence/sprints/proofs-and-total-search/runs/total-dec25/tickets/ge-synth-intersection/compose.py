"""Finite GKRS all-sinks composition and pebbling cutoff checks."""
from itertools import product
from math import comb


def protocol(g, reports):
    """One input. g contains strictly descending true PLS edges or None.

    The PPADS root is 0, vertices are 0..k-1. Reports are raw successors
    followed by raw predecessors. Indices and slots start at zero.
    """
    n, k = len(g), len(reports)//2
    assert k >= 2
    s, p = reports[:k], reports[k:]
    bad = p[s[0]] != 0 or s[p[0]] == 0

    def forward(i):
        if bad:
            return None if i == 0 else i-1
        return s[i]-1 if p[s[i]] == i else None

    def backward(j):
        if bad:
            return j+1
        return p[j+1] if s[p[j+1]] == j+1 else None

    w = (n+1)*(k-1)
    root = (0, w, n*(k-1))

    def local(v, r, i):
        if r == w:
            u, j = divmod(i, k-1)
            before = (u, k-1, j) if u < n and g[u] == v else None
        else:
            j = backward(i) if i < k-1 else i+1
            before = (v, r+1, j) if j is not None else None
        if r == k-1:
            after = (g[v], w, v*(k-1)+i) if g[v] is not None else None
        else:
            j = forward(i) if i < k else i-1
            after = (v, r-1, j) if j is not None else None
        return before, after, (w+1)*v+r

    # Realize absent proposals by the vertex's own name.
    rows = {}
    for v in range(n):
        for r in range(k-1, w+1):
            for i in range(r):
                u = (v, r, i)
                prior, later, level = local(*u)
                rows[u] = prior or u, later or u, level
    assert len(rows) <= n*w*w and rows[root][0] == root
    actual_sinks = set()
    for u, (x, y, lev) in rows.items():
        if x != u:
            assert rows[x][1] == u and rows[x][2] > lev
        if y != u:
            assert rows[y][0] == u and lev > rows[y][2]
        else:
            v, r, i = u
            if r == k-1:
                assert g[v] is None
            elif i == 0:
                assert bad
            else:
                assert i < k and p[s[i]] != i
            actual_sinks.add(u)
    assert actual_sinks
    return bad, len(rows), sum(rows[u][0] == u for u in actual_sinks)


def composition(n, k):
    tests = exceptional = isolates = 0
    for g in product(*[[None] + list(range(i)) for i in range(n)]):
        for pointers in product(range(k), repeat=2*k):
            bad, size, iso = protocol(g, pointers)
            tests += 1
            exceptional += bad
            isolates += iso > 0
    return tests, exceptional, size, isolates


def pyramid(p):
    # Intervals of size 1..p. Look at every reversible configuration
    # reached from the empty set using strictly fewer than p pebbles.
    intervals = [(i, i+r) for r in range(p) for i in range(p-r)]
    index = {v: i for i, v in enumerate(intervals)}
    req = [0 if i == j else (1 << index[i, j-1]) | (1 << index[i+1, j])
           for i, j in intervals]
    reached = {0}
    stack = [0]
    while stack:
        state = stack.pop()
        for i, mask in enumerate(req):
            if state & mask == mask:
                other = state ^ (1 << i)
                if other.bit_count() < p and other not in reached:
                    reached.add(other)
                    stack.append(other)
    top = 1 << index[0, p-1]
    assert not any(t & top for t in reached)
    return len(reached)


if __name__ == "__main__":
    for n, k in [(1, 2), (3, 3), (4, 3)]:
        print("n,k,cases,bad roots,vertices,cases with isolated output", n, k, *composition(n, k))
    for p in range(2, 7):
        N = 3*(p-1)*(2*p-1) + p*(p+1)//2
        m = 64*p
        print("p,reachable", p, pyramid(p))
        assert m**p > (1 << p) * comb(N, p)
