"""Verify all answers of a small genuine reduction before and after normalization."""

from itertools import product

M = 3
V = range(4)
J = range(M)
ROWS = list(product(J, repeat=4))
COLUMNS = range(1 << (4*M))
FULL = (1 << len(COLUMNS)) - 1  # One bit per full Bob input.


def cell(y, e, j):
    return (y >> (e*M+j)) & 1


def vector(f):
    return sum(int(f(y)) << y for y in COLUMNS)


def selected(x, y):
    return tuple(cell(y, e, x[e]) for e in V)


def defects(z):
    return {v for v in V if z[v-1] ^ z[v] ^ (v == 0)}


def build():
    decoder, edges = [], []

    def vertex(v):
        decoder.append(v)
        return len(decoder)-1

    def edge(a, b, support, selectors, L, common=0):
        edges.append((a, b, support, frozenset(selectors), L, common))

    ports = {(v, i, j): vertex(v) for v, i, j in product(V, J, J)}
    active = {key: {x for x in ROWS if x[v-1] == i and x[v] == j}
              for key in ports for v, i, j in [key]}

    def tree(v, keys, support, L):
        if len(keys) == 1:
            return ports[keys[0]], active[keys[0]]
        w = vertex(v)
        rows = set()
        for half in (keys[:len(keys)//2], keys[len(keys)//2:]):
            child, on = tree(v, half, support, L)
            assert not rows & on
            rows.update(on)
            edge(w, child, support, on, L)
        return w, rows

    # Address j of source edge e from e to e+1.
    for e, j in product(V, J):
        v = (e+1) % 4
        L = vector(lambda y: cell(y, e, j))
        a, s = tree(e, [(e, i, j) for i in J], (e,), L)
        b, t = tree(v, [(v, j, i) for i in J], (e,), L)
        assert s == t
        edge(a, b, (e,), s, L)
    root, all_rows = tree(0, [(0, i, j) for i, j in product(J, repeat=2)], (), FULL)
    assert all_rows == set(ROWS)

    # The added leaf can take a defect at port (2,0,0) exactly when
    # the two selected bits are (1,0). The common term toggles even
    # off this row, but only when every row has source defect 2.
    key = (2, 0, 0)
    nonlinear = vector(lambda y: cell(y, 1, 0) and not cell(y, 2, 0))
    special = (len(COLUMNS) - 1) ^ (7 << 6)
    dense = 1 << special
    edge(ports[key], vertex(2), (1, 2), active[key], nonlinear, dense)
    return decoder, edges, root


def verify():
    decoder, edges, root = build()
    stars = [[] for _ in decoder]
    assert len({frozenset((a, b)) for a, b, *_ in edges}) == len(edges)
    for i, (a, b, *_) in enumerate(edges):
        assert a != b
        stars[a].append(i)
        stars[b].append(i)
    assert max(map(len, stars)) <= 3
    seen = {root}
    for _ in decoder:
        for a, b, *_ in edges:
            if a in seen or b in seen:
                seen.update([a, b])
    assert len(seen) == len(decoder)

    forbidden = {e: set() for e in V}
    for e in V:
        parts = list(range(len(decoder)))
        for a, b, support, *_ in edges:
            if e in support:
                forbidden[e].update([decoder[a], decoder[b]])
                i, j = parts[a], parts[b]
                assert i != j
                parts = [j if r == i else r for r in parts]
    for a, b, support, *_ in edges:
        assert set(V) - set().union(*(forbidden[e] for e in support))
        if len(support) == 2:
            # Removing 1 and 2 isolates source vertex 2.
            assert decoder[a] == decoder[b] == 2

    # Represent the two words with sole defects 0 and 1 on a common Y*.
    ystar = 1 << 1
    assert [defects(selected((j,)*4, ystar)) for j in (0, 1)] == [{0}, {1}]

    # Calculate b from (4) for every local input. Non-joint tables with
    # no admissible pattern can use the default value zero.
    offsets = []
    for _, _, support, on, L, common in edges:
        c = int(sum((j,)*4 in on for j in J) >= 2)
        vals = {}
        for local in product(range(8), repeat=len(support)):
            y = sum(a << (3*e) for a, e in zip(local, support))
            choices = set()
            for x in ROWS:
                if len(support) == 2 and cell(y, 1, x[1]) != cell(y, 2, x[2]):
                    continue
                flat = sum(7 * cell(y, e, x[e]) << (3*e) for e in support)
                s = int(x in on)
                choices.add((s & ((L >> y) & 1)) ^ ((s ^ c) & ((L >> flat) & 1)))
            assert len(choices) <= 1
            vals[local] = next(iter(choices), 0)
        b = vector(lambda y: vals[tuple((y >> (3*e)) & 7 for e in support)])
        mask = ((b ^ common) >> ystar) & 1
        offsets.append(b ^ (FULL if mask else 0))

    changed = hits_old = hits_new = 0
    for x in ROWS:
        values = [vector(lambda y: cell(y, e, x[e])) for e in V]
        allowed = [values[v-1] ^ values[v] ^ (FULL if v == 0 else 0) for v in V]
        diff = 0
        for w, star in enumerate(stars):
            old = new = FULL if w == root else 0
            for h in star:
                _, _, _, on, L, B = edges[h]
                a = L if x in on else 0
                old ^= B ^ a
                new ^= offsets[h] ^ a
            assert ((old | new) & ~allowed[decoder[w]]) == 0
            diff |= old ^ new
            hits_old += old.bit_count()
            hits_new += new.bit_count()
        changed += diff.bit_count()
    assert changed == len(ROWS)
    print("vertices, edges, pairs, changed pairs, old and new valid defects",
          len(decoder), len(edges), len(ROWS)*len(COLUMNS), changed, hits_old, hits_new)


if __name__ == "__main__":
    verify()
