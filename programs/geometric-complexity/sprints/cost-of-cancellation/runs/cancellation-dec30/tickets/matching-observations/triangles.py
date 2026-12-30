"""One edge per input price for the two-port matching control. No optimizer.

Run without arguments for finite tests, or with a multiple of four to
print [coordinates, [], vertex_count, [u,v,list_of_input_indices] triples].
Indices start at zero. Uses the old generator for its independent tests.
"""
from collections import Counter
from itertools import combinations, product
from math import comb, isqrt
from pathlib import Path
import json
import sys


def build(m, n):
    assert m >= 2 and n >= 2 * m and n % 2 == 0
    labels = ([("x", i) for i in range(m)]
              + [("p", j, k) for j, k in combinations(range(n), 2)]
              + [("y", j, i) for j in range(n) for i in range(m)]
              + [("z", i, t) for i in range(m) for t in range(2)])
    pos = {name: i for i, name in enumerate(labels)}
    order, edges = n, {}

    def new(k):
        nonlocal order
        order += k
        return range(order - k, order)

    def edge(u, v, name=None):
        pair = tuple(sorted((u, v)))
        assert u != v and pair not in edges
        edges[pair] = () if name is None else (pos[name],)

    def slots(u, count):
        path = [u, *new(2 * count - 2)]
        for v, w in zip(path, path[1:]):
            edge(v, w)
        return path[::2]

    outlets = new(n + m)
    for j, k in combinations(range(n), 2):
        edge(j, k, ("p", j, k))
    for j in range(n):
        opts = [i for i in range(m) if j // 2 != i]
        p = 1 + isqrt(len(opts) - 1)
        q = (len(opts) + p - 1) // p
        left, right = slots(j, p), slots(outlets[j], q)
        for l, i in enumerate(opts):
            edge(left[l % p], right[l // p], ("y", j, i))

    def triangle(mark=None):
        u, v, w = new(3)
        edge(u, v, mark)
        edge(v, w)
        edge(w, u)
        return u, v, w

    def boundary(corner, outside, label=None):
        (mid,) = new(1)
        edge(corner, mid)
        edge(mid, outside, label)

    for i in range(m):
        s, x, a = triangle(("z", i, 0))
        t, y, b = triangle(("z", i, 1))
        c, d, h = triangle()
        edge(a, c)
        edge(b, d)
        u, v = new(2)
        edge(x, u)
        edge(u, v, ("x", i))
        edge(v, y)
        boundary(s, 2 * i, ("y", 2 * i, i))
        boundary(t, 2 * i + 1, ("y", 2 * i + 1, i))
        boundary(h, outlets[n + i])

    prev = None
    for o in outlets:
        l, r = new(2)
        edge(o, l)
        edge(o, r)
        edge(l, r)
        if prev is not None:
            edge(prev, l)
        prev = r

    def extra(k):
        p = 1 + isqrt(k - 1)
        return 2 * (p + (k + p - 1) // p - 2)

    j = 2 * m * extra(m - 1) + (n - 2 * m) * extra(m)
    assert order == 4 * n + 17 * m + j
    assert len(edges) == comb(n, 2) + n * m - 2 * m + j + 20 * m + 4 * (n + m) - 1
    assert sorted(k for wire in edges.values() for k in wire) == list(range(len(labels)))
    return labels, [], order, edges


def tests():
    old = Path(__file__).resolve().parents[5] / "cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control"
    sys.path.insert(0, str(old))
    import control

    for m in (4, 8, 32, 64):
        labels, _, v, edges = build(m, 9 * m // 2)
        print("size", m, len(labels), v, len(edges))
    for n in (4, 6):
        m = 2
        graph = build(m, n)
        labels, _, v, edges = graph
        baseline = control.build(m, n, wires=True)
        assert labels == baseline[0]
        expected = Counter(tuple(int(a in config) for a in labels)
                           for config in control.original(m, n))
        matchings = control.fibers(graph)
        assert matchings == expected and set(expected.values()) == {1}
        print("bijection", n, v, len(edges), matchings.total())
        if n != 4:
            continue
        augmented = control.fibers(baseline)
        assert augmented == Counter(tuple(a+b for a, b in zip(x[:m], w)) + x[m:]
                                    for x in expected for w in product(range(2), repeat=m))
        # Expose all actual pairs, fix both bits to zero, then test the
        # first nonconstant prefix pair in row 1 (one-based). All optimal
        # decorations are zero here. Also check the score after masking.
        for sign in (-1, 0, 1):
            prices = [(-1 if key[0] == "x" else
                       2 + sign * (key == ("p", 0, 1)) if key[0] == "p"
                       else 0) for key in labels]
            winners = set()
            for domain in (matchings, augmented):
                scores = {x: sum(a*b for a, b in zip(prices, x)) for x in domain}
                best = max(scores.values())
                won = {tuple(k[1:] for k, b in zip(labels, x) if b and k[0] == "p")
                       for x in scores if scores[x] == best}
                assert sum(domain[x] for x in scores if scores[x] == best) == len(won)
                if winners:
                    assert won == winners
                winners = won
            avoid = {((0, 2), (1, 3)), ((0, 3), (1, 2))}
            take = {((0, 1), (2, 3))}
            assert winners == (avoid if sign < 0 else take if sign > 0 else avoid | take)
            print("prefix sign", sign, sorted(winners))


if __name__ == "__main__":
    if len(sys.argv) == 1:
        tests()
    else:
        m = int(sys.argv[1])
        assert m > 0 and m % 4 == 0
        names, gates, order, edges = build(m, 9*m//2)
        print(json.dumps([names, gates, order, [(u, v, ids) for (u, v), ids in edges.items()]]))
