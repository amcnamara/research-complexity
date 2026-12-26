"""Private assignments for a sign-dependent pair of share trees.
No proof search. The input consists of all eight clauses on three bits.
"""
from collections import Counter
from itertools import product


def true(lit, assignment):
    return (lit > 0) == (abs(lit) in assignment)


def check(rows, n):
    assert len({frozenset(c) for c, _ in rows}) == len(rows)
    for i, (clause, witness) in enumerate(rows):
        assert len({abs(l) for l in clause}) == 3
        assert [j for j, (c, _) in enumerate(rows)
                if not any(true(l, witness) for l in c)] == [i]
    counts = Counter(abs(l) for c, _ in rows for l in c)
    assert set(counts) == set(range(1, n+1))
    assert min(counts.values()) >= 2 and max(counts.values()) == 4
    print("bits", n, "private witnesses", len(rows), "occurrence histogram", dict(Counter(counts.values())))
    return counts


def run():
    n = 3

    def fresh():
        nonlocal n
        n += 1
        return n

    groups, local, edges = {}, {}, []

    def tree(cases):
        p = fresh()
        if len(cases) == 1:
            return p, {p}, {cases[0]: p}
        left = cases[:len(cases)//2]
        right = cases[len(left):]
        u, us, ul = tree(left)
        v, vs, vl = tree(right)
        # For each broken edge choose a parent value and a flipped subtree.
        edges.extend([(p, u, cases[0], 1, us), (u, v, cases[0], 0, us),
                      (v, p, right[0], 0, vs)])
        return p, {p} | us | vs, {**ul, **vl}

    base = list(product(range(2), repeat=3))
    for i in range(3):
        for val in (0, 1):
            for side in (0, 1):
                key = i, val, side
                start = len(edges)
                groups[key] = tree([x for x in base if x[i] == val])
                for j in range(start, len(edges)):
                    local[j] = key
    occ = {(x, i): fresh() for x in base for i in range(3)}
    enfs = [[fresh() for _ in range(5)] for _ in edges]

    def witness(x, altered=None, offset=0, parity_flip=0, toggle=frozenset()):
        w = {i+1 for i in range(3) if x[i]}
        for key, (_, nodes, _) in groups.items():
            i, v, side = key
            l, r = 0, x[i]
            if altered == (i, v):
                l, r = offset, offset ^ x[i] ^ parity_flip
            if (l, r)[side]:
                w |= nodes
        w ^= toggle
        for (y, i), r in occ.items():
            leaves = [groups[i, y[i], b][2][y] for b in (0, 1)]
            if (leaves[0] in w) ^ (leaves[1] in w):
                w.add(r)
        for block in enfs:
            w.update(block)
        return w

    def forbid(x, b):
        return -x if b else x

    rows = []
    for x in base:
        rows.append((tuple(forbid(occ[x, i], x[i]) for i in range(3)), witness(x)))
        for i, v in enumerate(x):
            for l in (0, 1):
                a, b = [groups[i, v, side][2][x] for side in (0, 1)]
                row = (forbid(a, l), forbid(b, l ^ v), forbid(occ[x, i], 1-v))
                w = witness(x, (i, v), l) ^ {occ[x, i]}
                rows.append((row, w))

    for i in range(3):
        for v, l in product(range(2), repeat=2):
            a, b = [groups[i, v, side][0] for side in (0, 1)]
            row = (forbid(i+1, v), forbid(a, l), forbid(b, 1 ^ l ^ v))
            x = next(z for z in base if z[i] == v)
            rows.append((row, witness(x, (i, v), l, 1)))

    for j, (u, v, x, value, toggle) in enumerate(edges):
        i, val, side = local[j]
        w = witness(x, (i, val), value ^ (side*val), toggle=toggle)
        t, a, b, c, d = enfs[j]
        rows.append(((-u, v, -t), w))
        forcing = [(t, a, -b), (a, b, -c), (b, c, -d), (b, c, d),
                   (t, -a, -d), (t, -a, d)]
        for row, mask in zip(forcing, ("0100", "0010", "0001", "0000", "1011", "1010")):
            y = w - set(enfs[j])
            y.update(z for z, bit in zip((a, b, c, d), mask) if bit == "1")
            rows.append((row, y))
    counts = check(rows, n)

    # UNARY's indispensable replacements. All witnesses for unaffected rows
    # get the literal substitution on the two new bits.
    for var, count in counts.items():
        for _ in range(4-count):
            idx = next(i for i, (c, _) in enumerate(rows) if var in map(abs, c))
            old, private = rows.pop(idx)
            x = var if var in old else -var
            y, z = (l for l in old if l != x)
            a, b = fresh(), fresh()
            for _, w in rows:
                if true(x, w):
                    w.add(a)
                if true(y, w):
                    w.add(b)
            for j, l in enumerate((z, y, x, x)):
                u, v = divmod(j, 2)
                row = (forbid(a, u), forbid(b, v), l)
                w = private | {q for q, bit in ((a, u), (b, v)) if bit}
                rows.append((row, w))
    assert set(check(rows, n).values()) == {4}


if __name__ == "__main__":
    run()
