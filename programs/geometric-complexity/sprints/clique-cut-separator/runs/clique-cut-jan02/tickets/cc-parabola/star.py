"""Check the clique-pair star construction over exact rationals, including zero fields."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import comb, factorial


@cache
def field_size(r):
    d = comb(3 * r, 2)
    h = factorial(d) << (3 * r * (d - 1))
    four_log = (((8 * h) ** (4 * d) << (d * (d + 1))) - 1).bit_length()
    u = 1 << ((four_log + 3) // 4)
    return d * (4 * h * u + 1).bit_length()


def edge(i, j):
    return min(i, j), max(i, j)


def actual_edges(r, weights):
    """Expand every averaged clique into its uniform mask law."""
    y = Counter()
    for outside, weight in weights.items():
        old_size = r - len(outside)
        part = Q(weight, comb(r, old_size))
        for old in combinations(range(r), old_size):
            for e in combinations(sorted(old + outside), 2):
                y[e] += part
    return y


def construction(r, graph, selected):
    c = r
    leaves = range(r + 1, 3 * r - 1)
    n, t = len(leaves), len(selected)
    p = Q(2 * (r - 2), r - 1)
    h = 4 * r**4 + (4 * t) % r
    a = Q((h + p * t) * comb(r - 1, 2) + (r * n - 2 * t) * comb(r - 2, 2)
          + r * len(graph) * comb(r - 3, 2), comb(r, 2))
    lam = a - ((a.numerator - 1) // a.denominator)
    assert 0 < lam <= 1 <= p
    w = Counter({(): -lam, (c,): h})
    for i in leaves:
        w[i,] = p * int(i in selected)
        w[c, i] = r - 2 * int(i in selected)
    for i, j in graph:
        w[c, i, j] += r
    y = actual_edges(r, w)
    assert all(v.denominator == 1 and v >= 0 for v in y.values())
    return y, w, lam


def check(r, graph):
    c = r
    leaves = range(r + 1, 3 * r - 1)
    fields = {}
    good = bad = 0
    for bits in product((0, 1), repeat=len(leaves)):
        sel = {i for i, b in zip(leaves, bits) if b}
        y, w, lam = construction(r, graph, sel)
        # Encode the varying spoke differences by the bit of weight two.
        code = {}
        for i, j in combinations(range(3 * r), 2):
            v = int(y[i, j])
            if i == c and j in leaves:
                top = 1 << (r * (1 + len(graph))).bit_length()
                low = v - 2 * int(j not in sel)
                f, g = top + v - low, top - low
                assert ((f >> 1) & 1) == int(j not in sel)
                code[i, j] = f & ~2, g
            else:
                f, g = v + 17, 17
                code[i, j] = f, g
            assert 0 <= min(f, g) <= max(f, g) < 1 << field_size(r)
            assert f - g == v
        assert fields.setdefault(len(sel), code) == code

        # One mask recovered without the graph or a decomposition.
        recovered = {i for i in range(3*r) if i != c
                     and y[edge(c, i)] <= r * (1 + 2*r*r)
                     and y[edge(c, i)] % r == r - 2}
        assert sel == recovered
        hit = next(((i, j) for i, j in graph if {i, j} <= sel), None)
        if hit:
            i, j = hit
            for key in ((), (c, i), (c, j), (i, j)):
                w[key] += lam
            for key in ((i,), (j,), (c,), (c, i, j)):
                w[key] -= lam
            assert min(w.values()) >= 0 and actual_edges(r, w) == y
            good += 1
        else:
            s = recovered | {c}
            loss = (sum(y.values()) / comb(r, 2)
                    - sum(v * ((i in s) + (j in s)) for (i, j), v in y.items()) / (r - 1)
                    + sum(v for (i, j), v in y.items() if i in s and j in s))
            assert loss == -lam
            bad += 1
    return good, bad


if __name__ == "__main__":
    for r, edges in [(3, [(4, 5), (4, 5), (5, 7)]),
                     (4, [(5, 6), (6, 7), (7, 8), (9, 10), (5, 8)]),
                     (5, [(i, j) for i in range(6, 10) for j in range(10, 14)])]:
        print(r, "genuine, forbidden", check(r, edges))
