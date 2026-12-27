"""Check only the explicit one-transition restriction, including the two turns.
Rows are addressed in the dense input order of language.md. Count symbolically
over the integers so that extra completions would be visible.
"""
from collections import Counter
from itertools import product


def check(n):
    cells = list(product(range(n), repeat=2))
    near = {}
    base = {}
    size = 0
    for v in cells:
        y, x = v
        # Sorted neighbors give the incident edge order at a fixed vertex.
        near[v] = [u for u in ((y-1, x), (y, x-1), (y, x+1), (y+1, x))
                   if min(u) >= 0 and max(u) < n]
        base[v] = size
        size += n ** len(near[v])
    assert size == 4*n**2 + 4*(n-2)*n**3 + (n-2)**2*n**4
    tables = {v: {} for v in cells}
    switches = set()
    used = set()

    def put(v, values, variable=False):
        assert set(values) <= set(near[v])
        row = tuple(values.get(u, 0) for u in near[v])
        i = 0
        for z in row:
            assert 0 <= z < n
            i = n*i + z
        addr = base[v] + i
        assert addr < size and addr not in used
        used.add(addr)
        if variable:
            switches.add(addr)
        tables[v][row] = (addr,) if variable else ()

    path = []
    centers = set()
    for j in range(n//3):
        y = 3*j + 1
        xs = range(n) if j % 2 == 0 else reversed(range(n))
        if path:
            end = path[-1][1]
            path.extend(((y-2, end), (y-1, end)))
        path.extend((y, x) for x in xs)
        centers.update((y, 3*i + 2) for i in range((n-2)//3))
    assert len(path) == len(set(path))
    prev = dict(zip(path[1:], path))
    nxt = dict(zip(path, path[1:]))
    high = range(2, n)
    put(path[0], {path[1]: 0})
    put(path[-1], {path[-2]: 1})
    for v in path[1:-1]:
        for phase in (0, 1):
            put(v, {prev[v]: phase, nxt[v]: phase})

    leaves = set()
    stars = set()
    for c in centers:
        assert len(near[c]) == 4
        star = {c, *near[c]}
        assert stars.isdisjoint(star)
        stars.update(star)
        a, b = prev[c], nxt[c]
        for h in high:
            put(a, {prev[a]: 0, c: h})
            put(b, {c: h, nxt[b]: 1})
        for leaf in set(near[c]) - {a, b}:
            assert leaf not in path
            leaves.add(leaf)
            for h in (0, *high):
                put(leaf, {c: h})
        for labels in product(high, repeat=4):
            put(c, dict(zip(near[c], labels)), variable=True)
    for v in set(cells) - set(path) - leaves:
        put(v, {})

    # Every link outside the path and its single-edge attachments is pinned.
    edges = {frozenset(e) for e in nxt.items()}
    edges.update(frozenset((c, v)) for c in centers for v in near[c])
    assert len(edges) == len(path) - 1 + len(leaves)
    for v in cells:
        for row in tables[v]:
            assert all(z == 0 or frozenset((v, u)) in edges
                       for u, z in zip(near[v], row))
    # A path row has exactly one matching row on each attached leaf.
    # Each key stores a path label and the list of switch addresses used.
    terms = Counter({(None, ()): 1})
    for v in path:
        after = Counter()
        for row, monomial in tables[v].items():
            vals = dict(zip(near[v], row))
            for u in set(near[v]) & leaves:
                if frozenset((v, u)) in edges:
                    assert sum(t[near[u].index(v)] == vals[u] for t in tables[u]) == 1
            incoming = vals.get(prev.get(v))
            outgoing = vals.get(nxt.get(v))
            for (p, ids), coeff in terms.items():
                if incoming == p:
                    after[outgoing, ids + monomial] += coeff
        terms = after
    assert len(switches) == (n//3)*((n-2)//3)*(n-2)**4
    assert terms == Counter((None, (a,)) for a in switches)
    print(f"side {n}, {size} bits, {len(centers)} centers, "
          f"{len(terms)} distinct terms, each one switch with coefficient one")


if __name__ == "__main__":
    check(5)
    check(8)
