"""Print the two-port perfect matching graph, or check small fibers.

A label is a tuple of indices of the score coordinates to sum. The empty
tuple has weight zero. In folded mode a single index can name a max gate.
Vertex and score indices start at zero.
"""

from collections import Counter
from itertools import combinations, product
from math import comb, isqrt
from random import Random


def build(m, n, folded=False, wires=False):
    """Use consecutive ports (2i, 2i+1). Permuting rows gives any fixed list."""
    assert m >= 2 and n >= 2 * m and n % 2 == 0
    coords = (
        [("x", i) for i in range(m)]
        + [("p", j, k) for j, k in combinations(range(n), 2)]
        + [("y", j, i) for j in range(n) for i in range(m)]
        + [("z", i, t) for i in range(m) for t in range(2)]
    )
    pos = {key: j for j, key in enumerate(coords)}
    maxima = []
    edges = {}
    order = n

    def new(k):
        nonlocal order
        order += k
        return range(order - k, order)

    def edge(u, v, w=()):
        key = (min(u, v), max(u, v))
        assert u != v and key not in edges
        edges[key] = w

    def slots(u, s):
        chain = [u, *new(2 * s - 2)]
        for a, b in zip(chain, chain[1:]):
            edge(a, b)
        return chain[::2]

    def menu(u, v, labels):
        # One simple crossing edge per alternative. Splitting a sum puts
        # each summand on an odd edge of the crossing path.
        k = len(labels)
        a = isqrt(k - 1) + 1
        left = slots(u, a)
        right = slots(v, (k + a - 1) // a)
        for j, label in enumerate(labels):
            first, r = left[j % a], right[j // a]
            if wires and len(label) > 1:
                for term in label[:-1]:
                    p, q = new(2)
                    edge(first, p, (term,))
                    edge(p, q)
                    first = q
                label = label[-1:]
            edge(first, r, label)

    for j, k in combinations(range(n), 2):
        edge(j, k, (pos["p", j, k],))
    outlets = new(n + m)
    for j in range(n):
        options = [pos["y", j, i] for i in range(m) if j >= 2 * m or j // 2 != i]
        if folded:
            maxima.append(options)
            edge(j, outlets[j], (len(coords) + j,))
        else:
            menu(j, outlets[j], [(z,) for z in options])

    for i in range(m):
        c = pos["x", i]
        y = [pos["y", 2 * i + t, i] for t in range(2)]
        z = [pos["z", i, t] for t in range(2)]
        ports = new(2)
        for t, port in enumerate(ports):
            (mid,) = new(1)
            edge(2 * i + t, mid)
            menu(mid, port, [(), (c,)])
            menu(port, outlets[n + i], [(y[t],), (y[t], c, z[t])])
        menu(
            *ports,
            [
                tuple(y) + (c,) * w + ((c, *z) if x else ())
                for x, w in product(range(2), repeat=2)
            ],
        )

    prev = None
    for d in outlets:
        first, r = new(2)
        for a, b in ((d, first), (first, r), (d, r)):
            edge(a, b)
        if prev is not None:
            edge(prev, first)
        prev = r
    extra = 0
    if not folded:
        for k, count in [(m - 1, 2 * m), (m, n - 2 * m)]:
            a = isqrt(k - 1) + 1
            extra += count * 2 * (a + (k + a - 1) // a - 2)
    free = n if folded else n * m - 2 * m
    assert order == 4 * n + 19 * m + extra + 32 * m * wires
    assert (
        len(edges)
        == comb(n, 2) + free + 26 * m + 4 * (n + m) - 1 + extra + 32 * m * wires
    )
    if wires:
        assert max(map(len, edges.values())) == 1
    return coords, maxima, order, edges


def fibers(graph):
    """Tiny graph check only. Enumerate actual perfect matchings by vertex."""
    coords, gates, order, edges = graph
    adj = [0] * order
    for i, j in edges:
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    counts = Counter()
    vector = [0] * (len(coords) + len(gates))

    def visit(mask):
        if not mask:
            counts[tuple(vector)] += 1
            return
        scan = mask
        best = order + 1
        while scan:
            b = scan & -scan
            scan ^= b
            i = b.bit_length() - 1
            neighbors = adj[i] & mask
            degree = neighbors.bit_count()
            if degree < best:
                v, choices, best = i, neighbors, degree
                if degree <= 1:
                    break
        while choices:
            b = choices & -choices
            choices ^= b
            u = b.bit_length() - 1
            label = edges[min(u, v), max(u, v)]
            for j in label:
                vector[j] += 1
            visit(mask ^ (1 << v) ^ b)
            for j in label:
                vector[j] -= 1

    visit((1 << order) - 1)
    return counts


def original(m, n):
    """Independent enumeration on the original rows, before augmentation."""

    def rows(remaining):
        if not remaining:
            yield ()
            return
        j = min(remaining)
        for rest in rows(remaining - {j}):
            for i in range(m):
                yield (("y", j, i), *rest)
        for k in sorted(remaining - {j}):
            for rest in rows(remaining - {j, k}):
                yield (("p", j, k), *rest)

    for selections in rows(set(range(n))):
        for x in product(range(2), repeat=m):
            yield (
                set(selections)
                | {("x", i) for i in range(m) if x[i]}
                | {
                    ("z", i, t)
                    for i in range(m)
                    for t in range(2)
                    if x[i] and ("y", 2 * i + t, i) in selections
                }
            )


def check_fibers(m, n, wires, folded):
    graph = build(m, n, folded, wires)
    coords, gates, order, edges = graph
    expected = set()
    states = []
    for choice in original(m, n):
        row = [int(key in choice) for key in coords]
        states.append(tuple(row))
        for gate in gates:
            row.append(sum(row[i] for i in gate))
            for i in gate:
                row[i] = 0
        expected.add(tuple(row))
    expanded = Counter(
        tuple(a + b for a, b in zip(row[:m], w)) + row[m:]
        for row in expected
        for w in product(range(2), repeat=m)
    )
    actual = fibers(graph)
    assert expanded == actual
    print(
        f"{m=} {n=} {wires=} {folded=} V={order}, E={len(edges)}, "
        f"{len(states)} originals, {actual.total()} full matchings"
    )
    return coords, gates, actual, states


def score_tests(unfolded, folded):
    coords, _, full, originals = unfolded
    _, gates, small, _ = folded
    rng = Random(414)

    def dot(u, v):
        return sum(a * b for a, b in zip(u, v, strict=True))

    def optimum(table, w):
        values = {v: dot(v, w) for v in table}
        top = max(values.values())
        return top, {v for v, s in values.items() if s == top}

    signs = set()
    for trial in range(261):
        if trial < 5:
            # delta=-1 and a true pair tied with both exits, then +/- 1.
            w = {p: 0 for p in coords}
            if trial:
                w["z", 0, 0], w["z", 0, 1] = 1, -1
                w["y", 0, 0] = w["y", 1, 0] = 10
                w["p", 0, 1] = [0, 20, 19, 21, 20][trial]
                if trial == 4:
                    w["z", 0, 1], w["x", 0] = 1, -1
        else:
            cap = 2 if trial < 253 else 2**128
            w = {p: rng.randint(-cap, cap) for p in coords}
        c, a, b = w["x", 0], w["z", 0, 0], w["z", 0, 1]
        delta = max(0, c + a + b) - max(0, c + a) - max(0, c + b) + max(0, c)
        signs.add((delta > 0) - (delta < 0))
        price = list(w.values())
        ans, ties = optimum(originals, price)
        if trial in (1, 2, 3):
            assert ans == max(20, w["p", 0, 1])
            assert {v[coords.index(("p", 0, 1))] for v in ties} == (
                {0, 1} if trial == 1 else {int(trial == 3)}
            )
        bonus = sum(max(0, c) for c in price[:2])
        for table, exits in [(full, []), (small, gates)]:
            gate_price = [max(price[i] for i in g) for g in exits]
            val, top = optimum(table, price + gate_price)
            assert val == ans + bonus
            # Expand all tied choices in the folded menus.
            preimages = set()
            for v in top:
                used = [
                    [i for i in g if price[i] == gate_price[j]]
                    for j, g in enumerate(exits)
                    if v[len(price) + j]
                ]
                for selected in product(*used):
                    u = list(v[: len(price)])
                    for i in selected:
                        u[i] += 1
                    preimages.add(tuple(u))
            assert preimages == {
                (v[0] + p, v[1] + q, *v[2:])
                for v in ties
                for p, q in product(range(2), repeat=2)
                if p * price[0] + q * price[1] == bonus
            }
    assert signs == {-1, 0, 1}
    print("261 scores, all original ties in both variants, all signs")


def checks():
    full = check_fibers(2, 4, False, False)
    leaner = check_fibers(2, 4, True, True)
    score_tests(full, leaner)
    for folded in [False, True]:
        check_fibers(2, 6, False, folded)
    for m in [4, 8, 32, 64]:
        for folded, wires in product([False, True], repeat=2):
            build(m, 9 * m // 2, folded, wires)
    print("All four graph sizes and simple edges checked at m=4,8,32,64")


if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", type=int, metavar="M")
    parser.add_argument("--folded", action="store_true")
    parser.add_argument("--wires", action="store_true")
    args = parser.parse_args()
    if args.emit is None:
        checks()
    elif args.emit <= 0 or args.emit % 4:
        parser.error("M must be a positive multiple of four")
    else:
        m = args.emit
        coords, gates, order, edges = build(m, 9 * m // 2, args.folded, args.wires)
        print(
            json.dumps(
                dict(
                    inputs=coords,
                    maxima=gates,
                    vertices=order,
                    edges=[[u, v, w] for (u, v), w in edges.items()],
                    subtract_max_with_zero=list(range(m)),
                )
            )
        )
