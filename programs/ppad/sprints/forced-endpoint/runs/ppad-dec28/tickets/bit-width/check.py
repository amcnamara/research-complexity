"""Finite checks for the fixed examples in width.md and selectors.md."""
from fractions import Fraction
from itertools import product


def bits(n):
    return product((0, 1), repeat=n)


def apply(tables, w):
    return tuple(table[tuple(w[i] for i in names)] for names, table in tables)


def gate(names, fn):
    table = {x: fn(*x) for x in bits(len(names))}
    for j in range(len(names)):
        assert any(value != table[x[:j] + (1 - x[j],) + x[j + 1:]]
                   for x, value in table.items())
    return names, table


def const(b):
    return gate((), lambda: b)


def copy(i):
    return gate((i,), lambda x: x)


def audit(label, k, succ, pred, expected, colour):
    """Compare every pair of proposals with a separately specified matching."""
    m = len(succ)
    assert m == len(pred)
    assert max(len(g[0]) for g in succ + pred) == k
    zero = (0,) * m
    assert apply(pred, zero) == zero
    assert expected[zero] == apply(succ, zero) != zero
    incoming = {v: u for u, v in expected.items()}
    assert len(expected) == len(incoming)
    assert expected.keys().isdisjoint(incoming.keys())
    assert {w[0] for w in (expected.keys() | incoming.keys()) - {zero}} == {colour}
    for w in bits(m):
        v, u = apply(succ, w), apply(pred, w)
        assert (v if apply(pred, v) == w else None) == expected.get(w)
        assert (u if apply(succ, u) == w else None) == incoming.get(w)
    print(f"{label}: {2**m} strings, {len(expected)} edges, colour {colour}")


CYCLE = ((0, 1), (1, 2), (2, 3), (3, 0))


def copies():
    succ = [const(0), const(1)] + [copy(i) for i in range(2, 7)]
    pred = [const(0), const(0)] + [copy(i) for i in range(2, 7)]
    for i, j in CYCLE:
        succ.append(copy(3 + j))
        pred.append(copy(3 + i))
    expected = {}
    for d in (0, 1):
        for a in bits(4):
            u = (0, 0, d) + a + tuple(a[i] for i, _ in CYCLE)
            v = (0, 1, d) + a + tuple(a[j] for _, j in CYCLE)
            expected[u] = v
    audit("one-input cycle", 1, succ, pred, expected, 0)
    audit("red boundary", 1, [const(1), const(1), copy(0)],
          [copy(2), const(0), const(0)],
          {(0, 0, 0): (1, 1, 0), (1, 0, 0): (1, 1, 1)}, 1)


def selectors(b):
    # Path on three centres, with nonconstant h and inactive invalid bits
    # among the enumerated strings. Blocks are c,t,h,a,d,z,f,g.
    edges = ((0, 1), (1, 2))
    h, a, d, z, f, g = 2, 5, 8, 10, 12, 14
    both = lambda i, j: gate((i, j), lambda x, y: x & y)
    succ = [const(b), const(1)] + [copy(i) for i in range(h, f)]
    succ += [gate((d + e, a + i), lambda x, y: (1 - x) & y)
             for e, (i, _) in enumerate(edges)]
    succ += [both(d + e, a + j) for e, (_, j) in enumerate(edges)]
    pred = [copy(h) if b else const(0), const(0)]
    pred += [copy(h + i) for i in (0, 0, 1)]
    pred += [both(h + i, a + i) for i in range(3)]
    pred += [both(h + i, d + e) for e, (i, _) in enumerate(edges)]
    pred += [gate((f + e, g + e), lambda x, y: x | y) for e in range(2)]
    pred += [const(0)] * 4
    assert len(succ) == len(pred) == 16 and z == d + len(edges)
    expected = {(0,) * 16: (b, 1) + (0,) * 14}
    for x in bits(3):
        for sel in bits(2):
            values = tuple(x[edge[sel[e]]] for e, edge in enumerate(edges))
            payload = (1,) * 3 + x + sel + values
            u = (b, 0) + payload + (0,) * 4
            aux = tuple(values[e] if sel[e] == side else 0
                        for side in (0, 1) for e in range(2))
            expected[u] = (b, 1) + payload + aux
    audit("two-input path", 2, succ, pred, expected, b)


def cuts():
    # The eight leaves are four centres and four edge copies.
    # Every unordered nontrivial cut exactly once. Pin all 16 selector words.
    checked = 0
    for rest in bits(7):
        side = (0,) + rest
        if not any(side):
            continue
        stars = {i for e, pair in enumerate(CYCLE) for i in pair
                 if side[i] != side[4 + e]}
        moment = 0
        for sel in bits(4):
            index = tuple(pair[sel[e]] for e, pair in enumerate(CYCLE))
            split = {i for e, i in enumerate(index) if side[i] != side[4 + e]}
            # Check the support blocks by projecting the actual words.
            blocks = {}
            for a in bits(4):
                w = a + tuple(a[i] for i in index)
                row, col = (tuple(w[j] for j in range(8) if side[j] == t)
                            for t in (0, 1))
                key = tuple(a[i] for i in sorted(split))
                blocks.setdefault(key, set()).add((row, col))
            assert len(blocks) == 2 ** len(split)
            rows, cols = set(), set()
            for cells in blocks.values():
                rr, cc = map(set, zip(*cells))
                assert rows.isdisjoint(rr) and cols.isdisjoint(cc)
                assert len(rr) * len(cc) == len(cells) == 2 ** (4 - len(split))
                rows.update(rr)
                cols.update(cc)
            moment += Fraction(1, len(blocks))
            checked += 1
        assert moment / 16 <= Fraction(3, 4) ** len(stars)
    assert checked == 127 * 16
    print(f"cycle: {checked} cut/selector pairs, all block and moment checks passed")


if __name__ == "__main__":
    copies()
    selectors(0)
    selectors(1)
    cuts()
