"""Check all K4 pairs at q=2, plus the planted changes at larger alphabets."""
from itertools import combinations, product


vertices = range(4)
edges = tuple(combinations(vertices, 2))
# At each vertex order the star with the designated incidence last.
out = tuple(edges.index(tuple(sorted((i, (i + 1) % 4)))) for i in vertices)
star = tuple(tuple(j for j, e in enumerate(edges) if i in e and j != out[i])
             + (out[i],) for i in vertices)
assert len(set(out)) == len(out) == 4
sides = tuple(tuple((v, star[v].index(j)) for v in e) for j, e in enumerate(edges))
charges = [b for b in product((0, 1), repeat=4) if sum(b) % 2]


def endpoint_tables(q, y, charge):
    """Bob alone. Rows of the returned table satisfy the local charge."""
    return tuple(tuple((x, z, c ^ x ^ z) for x in y[a] for z in y[b])
                 for (a, b, _), c in zip(star, charge))


def all_pairs():
    q = 2
    cases = 0
    rows = [(r, tuple(q * r[a] + r[b] for a, b, _ in star))
            for r in product(range(q), repeat=6)]
    for c in charges:
        for y in product(product((0, 1), repeat=q), repeat=6):
            table = endpoint_tables(q, y, c)
            assert all(sum(t) % 2 == c[v] for v in vertices for t in table[v])
            for r, x in rows:
                z = [b[a] for a, b in zip(r, y)]
                wanted = {out[v] for v, (i, j, k) in enumerate(star)
                          if z[i] ^ z[j] ^ z[k] ^ c[v]}
                got = {e for e, ((u, i), (v, j)) in enumerate(sides)
                       if table[u][x[u]][i] != table[v][x[v]][j]}
                assert wanted == got and got
                cases += 1
    return cases


def planted_changes(q):
    tests = 0
    for v in vertices:
        c = tuple(int(i == v) for i in vertices)
        (a, i), (b, j) = sides[out[v]]
        base = [(0,) * q] * 6
        tab = endpoint_tables(q, base, c)
        for e in star[v]:
            for k in range(q):
                y = base.copy()
                y[e] = tuple(int(h == k) for h in range(q))
                alt = endpoint_tables(q, y, c)
                for tr in product(range(q), repeat=3):
                    r = dict(zip(star[v], tr))
                    x = [q * r.get(f, 0) + r.get(g, 0) for f, g, _ in star]
                    left = tab[a][x[a]][i] ^ alt[a][x[a]][i]
                    right = tab[b][x[b]][j] ^ alt[b][x[b]][j]
                    assert left ^ right == (r[e] == k)
                    tests += 1
    return tests


if __name__ == "__main__":
    print("K4 full pairs including charges", all_pairs())
    print("planted changes", [(q, planted_changes(q)) for q in (2, 3, 7)])
    # If both endpoints repair the same edge, an odd singleton defect
    # at either one creates that same disagreement. Keep charge at vertex 0.
    shared = edges.index((0, 1))
    outcomes = []
    for original in (0, 1):
        z = [original if j == shared else 0 for j in range(6)]
        defects = {v for v, (i, j, k) in enumerate(star)
                   if z[i] ^ z[j] ^ z[k] ^ (v == 0)}
        # Both endpoints omit the shared bit. Their other bits are zero.
        repaired = tuple((v == 0) ^ (sum(z[e] for e in star[v] if e != shared) % 2)
                         for v in (0, 1))
        assert repaired == (1, 0)
        outcomes.append(defects)
    assert outcomes == [{0}, {1}]
    print("colliding repairs, possible source answers", outcomes)
