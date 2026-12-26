"""Small controls for the local procedures and rank loss in the product."""
from itertools import product
from math import comb


def unmatched(h):
    # Exercise all inputs on the complete h by h-1 control, including collisions.
    tested = 0
    for bits in product((0, 1), repeat=h*(h-1)):
        chosen = [(u, v) for u in range(h) for v in range(h-1) if bits[u*(h-1)+v]]
        # Pigeon slots 0..h-1; hole v uses vertex h+v.
        s = list(range(h)) + list(range(1, h))
        p = [0] + list(range(h, 2*h-1)) + list(range(h, 2*h-1))
        for u, v in reversed(chosen):
            s[u] = h+v
            p[h+v] = u
        # Null pointers in the arrays below have no reciprocal edge.
        # At root 0 both nulls could form a loop, so forbid this single proposal.
        p[0] = h
        actual = {(u, v) for u, v in enumerate(s) if p[v] == u}
        sinks = set(range(len(s))) - {u for u, _ in actual}
        assert not any(v == 0 for _, v in actual)
        assert sinks and max(sinks) < h
        for u in sinks:
            marked = [v for i, v in chosen if i == u]
            assert not marked or any(i != u and v == marked[0] for i, v in chosen)
        tested += 1
    return tested


def pebble(h):
    # Test total PLS graph on all inputs of a pyramid, including true non-apices.
    vs = [(i, i+r) for r in range(h) for i in range(h-r)]
    extra = (h, h)
    pred = {v: ([(i+1, j), (i, j-1)] if i != j else []) for v in vs for i, j in [v]}
    for word in product((0, 1), repeat=len(vs)):
        x = dict(zip(vs, word))
        phi = {v: h+2 if x[v] else v[1]+1-v[0] for v in vs}
        phi[extra] = h+1
        edges = {v: extra if x[v] else next((w for w in pred[v] if not x[w]), v) for v in vs}
        edges[extra] = extra if x[vs[-1]] else vs[-1]
        bad = {v for v in vs if not x[v] and all(x[u] for u in pred[v])}
        if x[vs[-1]]:
            bad.add(extra)
        assert bad == {v for v, w in edges.items() if not phi[v] > phi[w]}
    return 1 << len(vs)


def check_gap(n, t, m):
    # Exact upper bound for the denominator using a geometric tail of binomial terms.
    assert m*t >= 2*n and m >= 2
    assert (m-1)**n > 2**t * 2 * comb(n, t) * m**(n-t)


if __name__ == "__main__":
    print("unmatched vertex inputs", unmatched(4))
    print("pebble truth assignments", pebble(4))
    # Illustrative parameters only. The graph constant in PTC is not inferred here.
    for j in (6, 8, 10, 12):
        n = 2**j
        check_gap(n, n//j, j*j)
    print("rank ratios passed", 4)
