"""Tests of the one-NOT correspondence on binary gates and the K5 promise."""

from itertools import combinations, product


def binary_rules():
    # For a parent rectangle, keep the two child values on each row and
    # column. Check every pair of nonempty sets of such values.
    patterns = list(product((0, 1), repeat=2))
    collections = [patterns_subset for size in range(1, 5)
                   for patterns_subset in combinations(patterns, size)]
    covered = 0
    for rows, cols in product(collections, repeat=2):
        if not all(any(a[i] and not b[i] for i in range(2)) for a in rows for b in cols):
            continue
        covered += 1
        full = [i for i in range(2) if all(a[i] for a in rows)]
        if len(full) == 2:
            gate = all
        elif len(full) == 1:
            def gate(bits):
                return bits[full[0]]
        else:
            gate = any
        assert all(gate(a) for a in rows)
        assert not any(gate(b) for b in cols)
    print("binary combinations, covered:", len(collections) ** 2, covered)

    # Merging just two pairs without the cross product demands contradictory
    # values at the same child tuple. Even an arbitrary binary rule fails.
    diagonal = [((1, 1), (1, 0)), ((1, 0), (0, 0))]
    assert all(any(x and not y for x, y in zip(a, b)) for a, b in diagonal)
    assert diagonal[0][1] == diagonal[1][0]

    # h = x0 AND x1 feeds g = h OR x2 and the continuation h OR NOT(g).
    cube = list(product((0, 1), repeat=3))
    signals = [tuple(raw) for raw in zip(*cube)]
    for i, j, op in [(0, 1, all), (3, 2, any), (4, 4, None), (3, 5, any)]:
        signals.append(tuple(
            op((a, b)) if op else not a for a, b in zip(signals[i], signals[j])
        ))
    # A finite promise with no comparable opposite values in the wrong order.
    # All other values of the circuit are immaterial.
    pos = {0b110, 0b010}
    neg = {0b001, 0b101}
    domain = pos | neg
    assert all(signals[-1][a] for a in pos)
    assert not any(signals[-1][b] for b in neg)
    rect = [{(a, b) for a in domain for b in domain if s[a] and not s[b]}
            for s in signals]
    assert rect[6] == set(product(pos, neg))
    assert rect[6] <= rect[3] | rect[5]
    assert rect[5] == {(b, a) for a, b in rect[4]}
    assert rect[4] <= rect[3] | rect[2]
    assert rect[3] <= rect[0] | rect[1]
    print("shared binary node and transpose checked on all ordered promise pairs")


def k5():
    vertices = range(5)
    edges = list(combinations(vertices, 2))
    stars = [[i for i, e in enumerate(edges) if v in e] for v in vertices]
    ports = list(product(vertices, range(16)))

    def row(addresses):
        return frozenset((v, sum(((addresses >> e) & 1) << j
                                  for j, e in enumerate(stars[v]))) for v in vertices)

    def support(port):
        v, a = port
        return {(e, a >> i & 1) for i, e in enumerate(stars[v])}

    rows = [row(a) for a in range(1 << len(edges))]
    r, s = rows[0], rows[-1]
    u = (r - {(0, 0)}) | {(0, 1), (0, 2), (0, 3)}
    a_set = r | u
    b_set = set(ports) - a_set
    assert r <= a_set and s <= b_set

    def signals(x):
        g = bool(x & a_set and x & b_set)
        d = len(x) >= 5 and any(z <= x for z in rows)
        h, j = d and g, d or g or (u <= x)
        return g, h, j, h or (j and not g)

    assert all(signals(x)[-1] for x in rows)
    assert signals(u) == (False, False, True, True)
    assert signals(u | {(0, 15)}) == (True, False, True, False)
    # Three corners force the fourth equation for every column by XOR.
    assert support((0, 1)) ^ support((0, 2)) ^ support((0, 3)) == support((0, 0))
    assert all(not ((support(p) & support(q)) == support(p)) for p, q in combinations(ports, 2))

    tested = 0
    for charge in range(32):
        if charge.bit_count() % 2 != 1:
            continue
        for p in ports:
            x = r if p in b_set else s
            anchor = min(x)
            y = {p, anchor}
            assert y - x == {p}
            # Construct one column using a private cell in each equation.
            table = set()
            for label, other in [(p, anchor), (anchor, p)]:
                if (charge >> label[0]) & 1:
                    table.add(min(support(label) - support(other)))
            assert all(len(support(t) & table) % 2 == ((charge >> t[0]) & 1) for t in y)
            assert signals(x) == (False, False, True, True)
            assert signals(y) == (True, False, True, False)
            assert not signals(y - {p})[0]
            assert signals(x & y)[1:3] == (False, False)
            assert signals(x | y)[1:3] == (True, True)
            tested += 1
    print("K5 rows, ports, charge and sole-reversal pairs:", len(rows), len(ports), tested)

    # Realize all directed graphs without loops on four exceptional pairs.
    labels = sorted(set(ports) - r)[:4]
    arcs = list((i, j) for i in range(4) for j in range(4) if i != j)
    for mask in range(1 << len(arcs)):
        edge = {a for t, a in enumerate(arcs) if mask >> t & 1}
        x = [r | {labels[i] for i in range(4) if (i, j) in edge} for j in range(4)]
        y = [{p} for p in labels]
        assert all((y[i] <= x[j]) == ((i, j) in edge) for i, j in product(range(4), repeat=2))
    print("directed cross patterns:", 1 << len(arcs))


if __name__ == "__main__":
    binary_rules()
    k5()
