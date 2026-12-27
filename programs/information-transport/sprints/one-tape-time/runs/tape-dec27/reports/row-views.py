"""Exact finite probability tests of the hour-two list argument.

There is no tape simulation here. Two requests, one list slot per unit
of budget and a small alphabet isolate the change of measure.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, isclose, log2

D = 13
K = 2


def rows():
    return product(range(D), repeat=K)


def views(case, a, b):
    # Order is first view, first request, second view, second request.
    if case == "causal":
        return [(0, a, F(1))]
    if case == "lookahead":
        return [(a, b, F(1))]
    if case == "early":
        return [(b, a, F(1))]
    if case == "mixed":
        return [(a, b, F(1, 3)), (0, a, F(2, 3))]
    raise ValueError(case)


def prefixes(law):
    p = defaultdict(F)
    for z, w in law.items():
        for i in range(len(z) + 1):
            p[z[:i]] += w
    return p


def causal(law):
    # Keep the conditional laws of each view. Resample each request.
    p = prefixes(law)
    tree = {(): F(1)}
    for i in range(2*K):
        children = {}
        for z, w in tree.items():
            for j in range(D):
                if i % 2:
                    prob = F(1, D)
                elif p[z]:
                    prob = p[z+(j,)] / p[z]
                else:
                    prob = F(j == 0)
                if prob:
                    children[z+(j,)] = w * prob
        tree = children
        assert sum(tree.values()) == 1
    return tree


def hits(z):
    # At price t the list contains the first t cyclic successors of v,
    # starting at v. One common budget accounts for all price vectors.
    return sum(1 + (z[i+1]-z[i]) % D for i in range(0, 2*K, 2)) <= 2*K


def mass(law):
    return sum((w for z, w in law.items() if hits(z)), F())


def term(x, y):
    return float(x) * log2(x/y) if x else 0.0


def check(case):
    p = defaultdict(F)
    for a, b in rows():
        for u, v, weight in views(case, a, b):
            p[u, a, v, b] += weight / D**K
    assert sum(p.values()) == 1
    q = causal(p)
    f, g = mass(p), mass(q)
    assert g <= F(comb(3*K, K), D**K)
    if case == "causal":
        assert p == q
    if case == "lookahead":
        assert f == 1 and g == F(6, D**2)
    r = prefixes(p)
    information = sum(float(w) * log2(D * r[z[:i+1]] / r[z[:i]])
                      for z, w in p.items() for i in range(1, 2*K, 2))
    assert isclose(information, sum(term(w, q[z]) for z, w in p.items()),
                   abs_tol=1e-10)
    assert information + 1e-10 >= term(f, g) + term(1-f, 1-g)
    if case == "early":
        # The second view alone conceals the second request given the
        # first request, but the earlier view has already disclosed it.
        assert isclose(information, log2(D))
    print(case, f, g, round(information, 6))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for example in ("causal", "lookahead", "mixed", "early"):
        check(example)
    # If the first request is repeated, the second prediction is free.
    # The independent-draw estimate fails for the single fixed price 1.
    assert F(1, D) > F(1, D**2)
