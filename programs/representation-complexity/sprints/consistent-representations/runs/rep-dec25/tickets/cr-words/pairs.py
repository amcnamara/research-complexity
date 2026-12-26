"""Explicit sparse signed trains and their ordered self-products on small inputs."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

from check import ONE, answer, shears
from directions import tables, weighted


def features(t, n, data, before, after):
    """At the selected time read a rational vector times one square root."""
    a, u, _, w, d, c, slack = data
    p, _ = before
    nxt, _ = after
    old = [(F(0), *(F(j == k)/p[j] if p[j] else F(0) for k in range(len(p))))
           for j in range(len(p))]
    new = [(F(0), *(x/(u*nxt[i]) if nxt[i] else F(0) for x in a[i]))
           for i in range(len(nxt))]
    unit = (F(1), *(F(0) for _ in p))

    def diff(x, y):
        return tuple(i-j for i, j in zip(x, y, strict=True))

    yield unit, slack/2
    for i, y in enumerate(new):
        yield y, d[i]/2
        for j, x in enumerate(old):
            yield diff(x, y), w[i][j]/2
    for j, x in enumerate(old):
        yield diff(unit, x), c[j]/2
    if t == n-1:
        yield new[0], u*nxt[0]/2


def matrix(t, n, before, after, data, chosen, slot):
    """Emit input coordinate, output coordinate, multiplier, radicand."""
    a, u, v, *_ = data
    if t < chosen:
        yield 0, 0, F(1), u
        for i, row in enumerate(a):
            for j, entry in enumerate(row):
                yield 1+j, 1+i, entry/u, u
    elif t == chosen:
        vec, h = list(features(t, n, data, before, after))[slot]
        for j, coeff in enumerate(vec):
            yield j, 0, coeff, h
    else:
        yield 0, 0, F(1), v


def signed(edges, chosen, slot):
    """One link carries the singleton table coeff * sqrt(h) on x, zero elsewhere."""
    n = len(edges)
    levels = []
    live = {None}
    for t, level in enumerate(edges):
        links = []
        for (x, before), choices in level.items():
            for after, data in choices:
                for j, i, coeff, h in matrix(t, n, before, after, data, chosen, slot):
                    src = None if t == 0 else (before, j)
                    dst = None if t == n-1 else (after, i)
                    if coeff and h and src in live:
                        links.append((src, dst, x, coeff, h))
        if not links:
            # Use an explicitly zero full-scope train for an empty output.
            return [[(None, None, 0, F(0), F(1))] for _ in edges]
        levels.append(links)
        live = {link[1] for link in links}
    return levels


def square(levels):
    """Expand all ordered pairs, including pairs with a zero singleton product."""
    result = []
    for links in levels:
        level = []
        for s, d, x, c, h in links:
            for r, e, y, b, k in links:
                level.append(((s, r), (d, e), x if y == x else None, c*b, h*k))
        result.append(level)
    return result


def run(levels, word, boundary):
    # With a fixed prefix and destination label, both label histories are
    # forced, also for the product. All incoming radicals must agree.
    values = {boundary: (F(1), F(1))}
    for layer, bit in zip(levels, word, strict=True):
        out = {}
        for src, dst, x, c, h in layer:
            if x == bit and src in values:
                a, root = values[src]
                old, previous = out.get(dst, (F(0), root*h))
                assert previous == root*h
                out[dst] = old+a*c, previous
        values = out
    return values.get(boundary, (F(0), F(1)))


def exact_root(h):
    s = F(isqrt(h.numerator), isqrt(h.denominator))
    assert s*s == h
    return s


def cost(levels):
    return len(levels[0])+3*sum(map(len, levels[1:]))


def test(name, layers):
    n = len(layers)
    edges = tables(layers)[1]
    words = list(product(range(2), repeat=n))
    totals = {word: F(0) for word in words}
    terms = amps = compiled = negative = 0
    for t, pair in enumerate(layers):
        # One slack, rows, columns, pairs and the final output when due.
        a = pair[0]
        for slot in range((len(a)+1)*(len(a[0])+1)+int(t == n-1)):
            signed_levels = signed(edges, t, slot)
            explicit = square(signed_levels)
            terms += 1
            amps += cost(signed_levels)
            compiled += 1+cost(explicit)
            for word in words:
                c, h = run(signed_levels, word, None)
                d, k = run(explicit, word, (None, None))
                negative += int(c < 0 and h > 0)
                value = d*exact_root(k)
                assert value == c*c*h
                totals[word] += value
    for word in words:
        assert totals[word] == answer(layers, word)
    print(name, n, len(words), terms, amps, compiled, negative)
    return negative


if __name__ == "__main__":
    print("source bits words terms amplitude_edges compiled_edges negative_values")
    count = 0
    for length in (3, 4, 5):
        count += test("shears", shears(length))
        count += test("weighted", weighted(length))
    count += test("sparse", [
        (((F(1),), (F(0),)), ((F(0),), (F(1),))),
        (((F(2), F(0)), (F(1), F(5))), ((F(0), F(0)), (F(0), F(0)))),
        (((F(3), F(0)),), ((F(1), F(7)),))
    ])
    assert count > 0
