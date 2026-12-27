"""Controls for separated edges, unary size costs and the sparse obstruction."""
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-synth-degree"))
from local import graph, balls, signatures


def space(g, x, q):
    live = {u for u in g if g[u]}
    far = live - balls(g, {x}, q-2)
    first = live - balls(g, {x}, q-1)
    return bool(first), all(far - g[u] - {u} for u in g)


def more(g, copies, padding, isolates):
    live = [v for v in g if g[v]]
    h = {i: set(row) for i, row in g.items()}
    for _ in range(copies-1):
        names = {x: len(h)+i for i, x in enumerate(live)}
        h.update({names[x]: {names[y] for y in g[x]} for x in live})
    assert padding == 0 or padding >= 2
    if padding % 2:
        i = len(h)
        h.update({i: {i+1}, i+1: {i, i+2}, i+2: {i+1}})
        padding -= 3
    for _ in range(padding//2):
        i = len(h)
        h.update({i: {i+1}, i+1: {i}})
    for _ in range(isolates):
        h[len(h)] = set()
    return h


def same(g, h, x, q):
    # First quantification can choose any row, then q-1 refinements remain.
    a, b = signatures(g, h, {x}, q-1)
    return set(a.values()) == set(b.values())


def exhaustive():
    rows = safe = extras = 0
    # Every simple graph up to six vertices modulo choosing vertex 0 as
    # the root. Relabelling handles any other choice of distinguished point.
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            g = graph(n, [e for j, e in enumerate(pairs) if mask >> j & 1])
            h = more(g, 1, 4, 0)
            for q in (2, 3, 4):
                rows += 1
                if not all(space(g, 0, q)):
                    continue
                safe += 1
                assert same(g, h, 0, q)
                if n <= 5:
                    ext = more(h, 3, 5, 3 if sum(not v for v in g.values()) >= 3 else 0)
                    assert same(h, ext, 0, q)
                    extras += 1
    print("guarded root tests, both clauses met, repeated-copy checks", rows, safe, extras)
    # On the disjoint union of a rooted isolate and a clique there is a
    # far vertex but no external live nonneighbor at a clique vertex.
    g = graph(5, combinations(range(1, 5), 2))
    assert space(g, 0, 3) == (True, False)
    assert not same(g, more(g, 1, 4, 0), 0, 3)
    # At the center of a subdivided star, all live points are within two.
    # There are still enough leaves outside radius one for every reply.
    g = graph(7, [(0, i) for i in range(1, 4)]+[(i, i+3) for i in range(1, 4)])
    assert space(g, 0, 3) == (False, True)
    assert not same(g, more(g, 1, 4, 0), 0, 3)


def volume(q, d):
    return 1+d*sum((d-1)**i for i in range(q-1))


def examples():
    rows = 0
    for r, b in product(range(1, 5), range(2, 5)):
        words = list(product(range(b), repeat=r))
        edges = [(i, j) for i, j in combinations(range(len(words)), 2)
                 if sum(a != c for a, c in zip(words[i], words[j])) == 1]
        k = b**r
        if k < 4:
            continue
        g = graph(k+3, edges)
        d = r*(b-1)
        n = 1 << (k-1)
        assert n >= 2*k and n.bit_length() == k and d <= k
        assert k <= volume(r+1, d)
        assert all(len(g[x]) == d and len(balls(g, {x}, r)) == k for x in range(k))
        assert not same(g, more(g, 1, 4, 0), 0, r+1)
        rows += 1
    print("Hamming examples", rows)


def costs():
    trials = 0
    for q in range(3, 14):
        j = 3
        while True:
            # Entire block k in [2^(j-1),2^j), so bit_length(k)=j.
            k = 1 << (j-1)
            b = sum(j**i for i in range(q+2))
            ok = (b*b <= k and b+j+2 <= k and 2*(q+1)*3 <= j)
            trials += 1
            if ok:
                break
            j += 1
        assert (j+1)**(2*(q+1)) < 2*j**(2*(q+1))
        print("q, sufficient bit length of k", q, j)
    print("cost probes", trials)


if __name__ == "__main__":
    exhaustive()
    examples()
    costs()
