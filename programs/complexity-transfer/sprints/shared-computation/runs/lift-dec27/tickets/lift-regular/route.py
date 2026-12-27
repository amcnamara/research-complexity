"""Finite checks of the structural maps in proof.md. No proof search."""

from collections import Counter
from itertools import combinations, product
from math import isqrt
from pathlib import Path
from runpy import run_path

WIDTH = run_path(str(Path(__file__).resolve().parents[1] / "lift-width" / "checks.py"))


def cubic_size(t, m):
    return t * (4*m**3 - 3*m) + 4*m*m - 2*m - 2


def build(source, m):
    # Vertex 0 is charged. Split the first edge at r, complement its first half.
    r = 2 * len(source) // 3
    a, b = source[0]
    assert a == 0 and {v for edge in source for v in edge} == set(range(r))
    edges = [(a, r)] + source[1:] + [(r, b)]
    star = [[] for _ in range(r+1)]
    for e, (u, v) in enumerate(edges):
        star[u].append(e)
        star[v].append(e)
    assert [len(s) for s in star] == [3]*r + [2]
    owner, adj, wires, tuples, ports = [], [], [], {}, {}

    def new(v):
        owner.append(v)
        adj.append([])
        return len(adj)-1

    # Every wire records the source channel and the leaf set activating it.
    def link(u, v, channel, leaves):
        i = len(wires)
        adj[u].append(i)
        adj[v].append(i)
        for z in (u, v):
            if z in ports:
                assert channel[0] not in ports[z]
                ports[z][channel[0]] = i
        wires.append((u, v, channel, frozenset(leaves)))

    def tree(v, channel, leaves):
        if len(leaves) == 1:
            return leaves[0]
        root = new(v)
        half = len(leaves)//2
        for part in (leaves[:half], leaves[half:]):
            link(root, tree(v, channel, part), channel, part)
        return root

    roots = {}
    for v, s in enumerate(star):
        labels = list(product(range(m), repeat=len(s)))
        for label in labels:
            z = new(v)
            tuples[v, label] = z
            ports[z] = {}
        for i, e in enumerate(s):
            for j in range(m):
                leaves = [tuples[v, label] for label in labels if label[i] == j]
                assert len(leaves) == m**(len(s)-1) >= 2
                roots[v, e, j] = (tree(v, (e, j), leaves), leaves)
    for e, (u, v) in enumerate(edges):
        for j in range(m):
            x, leaves = roots[u, e, j]
            y, _ = roots[v, e, j]
            link(x, y, (e, j), leaves)

    charge = new(r)
    leaves = [tuples[r, label] for label in product(range(m), repeat=2)]
    for part in (leaves[:1], leaves[1:2], leaves[2:]):
        link(charge, tree(r, (-1, 0), part), (-1, 0), part)
    assert len(adj) == cubic_size(r, m) and all(len(s) == 3 for s in adj)
    assert len({frozenset((u, v)) for u, v, _, _ in wires if u != v}) == len(wires)
    todo, seen = [0], {0}
    while todo:
        z = todo.pop()
        for i in adj[z]:
            u, v = wires[i][:2]
            w = u ^ v ^ z
            if w not in seen:
                todo.append(w)
                seen.add(w)
    assert len(seen) == len(adj)
    return star, owner, adj, wires, tuples, ports, charge


def check_rows(source, m, graph):
    star, owner, adj, wires, tuples, ports, charge = graph
    r = len(star)-1

    # Bit zero denotes the affine constant. Each other position is one
    # independent Bob cell. This compares all columns for each Alice row.
    def symbol(e, j):
        return 1 << (1 + (e % len(source))*m + j)

    tables = [(0, 1 if e == -1 else symbol(e, j) ^ (e == 0))
              for _, _, (e, j), _ in wires]
    def parity(word, z):
        i, j, h = adj[z]
        return word[i] ^ word[j] ^ word[h] ^ (z == charge)

    for row in product(range(m), repeat=len(source)):
        extended = row + (row[0],)
        active = {tuples[v, tuple(extended[e] for e in s)] for v, s in enumerate(star)}
        word = [table[not active.isdisjoint(leaves)]
                for table, (_, _, _, leaves) in zip(tables, wires)]
        if not any(row):
            assert all((w >> 1).bit_count() <= 1 for w in word)
            assert {w >> 1 for w in word if w >> 1} == {1 << (m*e) for e in range(len(row))}
        for z, v in enumerate(owner):
            defect = parity(word, z)
            if z in active and v != r:
                decoded = [word[ports[z][e]] ^ (e == 0) for e in star[v]]
                assert decoded == [symbol(e, extended[e]) for e in star[v]]
                assert defect == decoded[0] ^ decoded[1] ^ decoded[2] ^ (v == 0)
            else:
                assert defect == 0
        if not any(row):
            # Adverse control. Deleting the selected charge wire leaves a bad sink.
            wire, = (i for i in adj[charge] if word[i])
            broken = word.copy()
            broken[wire] = 0
            altered = {z for z in range(len(adj)) if parity(word, z) != parity(broken, z)}
            assert altered == set(wires[wire][:2])
            assert all(owner[z] == r and parity(broken, z) == 1 for z in altered)
    return m**len(source)


def check_cnf(graph, extra):
    star, owner, adj, wires, _, ports, charge = graph
    n = len(wires)
    seen, uses, degree = set(), Counter(), Counter()

    def add(clause, expected=None):
        key = frozenset(clause)
        assert len(set(map(abs, key))) == 3 and key not in seen
        seen.add(key)
        degree.update(map(abs, key))
        pulled = {((abs(x)+3)//4) * (1 if x > 0 else -1) for x in key if abs(x) <= 4*n}
        if expected is None:
            assert any(x > 4*n for x in key) or any(-x in pulled for x in pulled)
        else:
            assert pulled == expected

    def copy(i, b):
        t = 4*i + uses[i]//2 + 1
        uses[i] += 1
        return -t if b else t

    decoded = Counter()
    for z, s in enumerate(adj):
        v = owner[z]
        for bits in product((0, 1), repeat=3):
            if sum(bits) % 2 == (z == charge):
                continue
            pattern = dict(zip(s, bits))
            add([copy(i, b) for i, b in pattern.items()],
                {(i+1)*(1-2*b) for i, b in pattern.items()})
            if z in ports and v < len(star)-1:
                old = tuple(pattern[ports[z][e]] ^ (e == 0) for e in star[v])
                assert sum(old) % 2 != (v == 0)
                decoded[v, old] += 1
    assert len(decoded) == 4*(len(star)-1)
    assert uses == {i: 8 for i in range(n)}
    fillers = []
    for i in range(4*n):
        t = 4*n + 5*i + 1
        nxt = i+2 if i % 4 != 3 else i-2
        for clause in WIDTH["enforcer"](i+1, nxt, *range(t, t+5)):
            add(clause)
        fillers.append(t+3)
    for i in range(0, len(fillers), 3):
        add(fillers[i:i+3])
    assert extra % 3 == 0 and extra >= 6
    p = extra//3
    for i, j, h in product(range(p), range(2), range(2)):
        add((24*n+1+i, 24*n+1+p+(i+j) % p, 24*n+1+2*p+(i+h) % p))
    total = 24*n + extra
    assert total == 36*len(adj) + extra and 3*len(seen) == 4*total
    assert degree == {i: 4 for i in range(1, total+1)}
    return total, len(seen)


def lengths(m):
    a, b = 288*(4*m**3 - 3*m), 36*(4*m*m - 2*m - 2)
    spacing = 100000*m**3
    for k in (1, 2, 3, 17, 1000):
        assert 36*cubic_size(8*k*k, m) == a*k*k + b
        for n in (a*k*k+b+6, a*(k+1)**2+b+3):
            assert n % 3 == 0 and isqrt((n-b-6)//a) == k
            assert 6 <= n - a*k*k - b and n < (4*a+b+6)*k*k
        for q in (k*spacing, (k+1)*spacing-1):
            for n in (288*q*q+6, 288*(q+1)**2+3):
                assert isqrt((n-6)//288) == q and q//spacing == k
                assert n <= 576*q*q and q < 2*spacing*k


if __name__ == "__main__":
    WIDTH["check_wire"]()
    for name, base, m, pad in (("K4", list(combinations(range(4), 2)), 2, 6),
                               ("K4", list(combinations(range(4), 2)), 3, 9),
                               ("H1", WIDTH["cubic"](1), 2, 6)):
        g = build(base, m)
        rows = check_rows(base, m, g)
        print(name, "m", m, "rows", rows, "V", len(g[2]), "E", len(g[3]),
              "padded variables/clauses", check_cnf(g, pad))
    for alphabet in (2, 3, 1 << 32784):
        lengths(alphabet)
    print("length endpoints passed including the fixed lifting alphabet")
