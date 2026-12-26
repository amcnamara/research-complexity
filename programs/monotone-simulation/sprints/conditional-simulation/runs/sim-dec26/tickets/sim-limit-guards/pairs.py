"""Small exact controls for pairs.md. Run with Python 3, without -O."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import comb


def choose2(n):
    return comb(n, 2)


@lru_cache(maxsize=None)
def maximum(v, w):
    if v < 2:
        assert w == 0
        return 0
    options = []
    if w <= choose2(v - 1):
        options.append(maximum(v - 1, w))
    if w >= v - 1:
        r = w - v + 1
        options.append(maximum(v - 1, r) + choose2(v - 1) + 2*r)
    return max(options)


def minimum(v, w):
    q, t = divmod(2*w, v)
    return v*choose2(q) + t*q


def counts(v, edges):
    degrees = [0]*v
    for i, j in edges:
        degrees[i] += 1
        degrees[j] += 1
    return len(edges), sum(map(choose2, degrees))


def scores(v, p, w, wedges):
    n = choose2(v)
    adj = v*choose2(v-1)
    dis = choose2(n) - adj
    r = Q(adj, choose2(n))
    assert r == Q(4, v+1)
    x = Q(w, n)
    j, l = Q(wedges, adj), Q(choose2(w) - wedges, dis)
    u = Q(choose2(w), choose2(n))
    assert u == r*j + (1-r)*l
    g = p*j + (1-p)*l
    assert g + p*(2*x-j) + (1-p)*(2*x-l) == 2*x
    if p >= r:
        a = (p-r)/(1-r)
        helper, flat = a*(2*x-j), (1-a)*u + 2*a*x
    else:
        a = (r-p)/(1-r)
        helper, flat = a*j, (1+a)*u
    assert helper >= 0 and g + helper == flat
    return g, helper, flat


def exhaustive(v):
    edges = list(combinations(range(v), 2))
    n = len(edges)
    layers = []
    for w in range(n+1):
        layer = set()
        for graph in combinations(edges, w):
            _, wedges = counts(v, graph)
            # Direct edge-pair count independent of the degree formula.
            assert wedges == sum(len(set(e+f)) == 3 for e, f in combinations(graph, 2))
            layer.add(wedges)
        assert (min(layer), max(layer)) == (minimum(v, w), maximum(v, w))
        layers.append(layer)
    r = Q(4, v+1)
    adj = v*choose2(v-1)
    for p in (Q(0), r/2, r, (1+r)/2, Q(1)):
        raw = []
        for w, layer in enumerate(layers):
            gs = {scores(v, p, w, a)[0] for a in layer}
            raw.append(gs)
            slope = abs(p-r)*(Q(1, adj)+Q(1, choose2(n)-adj))
            assert max(gs)-min(gs) == slope*(maximum(v, w)-minimum(v, w))
        for i in range(n+1):
            for h in range(i, n+1):
                union = set.union(*raw[i:h+1])
                assert max(union)-min(union) == max(raw[h])-min(raw[i])
    return 2**n


def witnesses(v):
    edges = set(combinations(range(v), 2))
    n = len(edges)
    r = Q(4, v+1)
    tests = 0
    for t in range(1, v//2+1):
        matching = {(2*i, 2*i+1) for i in range(t)}
        remote = sorted(combinations(range(2*t, v), 2))
        for p in (Q(0), r/2, r, (1+r)/2, Q(1)):
            base = edges - matching - set(remote) if p >= r else set()
            for k in sorted({0, len(remote)//2, len(remote)}):
                low = base | set(remote[:k])
                high = low | matching
                g, s, f = scores(v, p, *counts(v, low))
                G, S, F = scores(v, p, *counts(v, high))
                assert len(high) == len(low)+t and s == S
                assert G-g == F-f <= Q(2*t, n)
                tests += 1
    return tests


if __name__ == "__main__":
    print("labelled graphs", sum(map(exhaustive, range(4, 7))))
    print("comparable witnesses", sum(map(witnesses, range(4, 33))))
