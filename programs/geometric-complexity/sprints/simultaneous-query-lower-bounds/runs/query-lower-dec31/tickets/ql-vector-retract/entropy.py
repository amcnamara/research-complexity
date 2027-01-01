"""Finite cell test using exact scalar coefficients, including extreme scaling."""
from collections import defaultdict
from itertools import product

from retention import rank


def check(scale):
    u = 7
    words = list(product([-1, 1], repeat=u))
    # Outside a hyperplane except for one stray word.
    special = words[32]
    assert special[0] != special[1]
    tags = [(int(x[0] != x[1] and x != special) * scale,
             x[2]*int(x[3] == x[4])) for x in words]
    # (coefficients on x, coefficients on two tags).
    z = (0,)*u
    delta = (1, -1) + (0,)*(u-2)
    e = (0, 0, 1) + (0,)*(u-3)
    forms = [(z, (1, 0)), (z, (0, 1)), (delta, (0, 0)),
             (e, (0, -1)), (e, (1, -1)), (delta, (1, 1)),
             (z, (1, -2)), (tuple(2*t for t in e), (0, -2))]

    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))

    assert rank([x+t for x, t in zip(words, tags)]) == u+2
    vals = {}
    cells = defaultdict(list)
    for x, t in zip(words, tags):
        T = tuple(int(b != 0) for b in t)
        rows, J = [], []
        for i, (v, w) in enumerate(forms):
            vals[x, i] = dot(x, v) + dot(t, w)
            c = tuple(a*b for a, b in zip(T, w))
            if not vals[x, i] and rank(rows+[c]) > len(J):
                J.append(i)
                rows.append(c)
        cells[T, tuple(J)].append(x)

    def span(values):
        # The coefficient test uses rank directly. When in the span
        # the proxy value on the cell equals the observed value.
        return rank(values)

    visits = deficit = 0
    forced = [0]*len(forms)
    leaves = 0
    for (T, J), xs in cells.items():
        cs = [tuple(a*b for a, b in zip(T, w)) for _, w in forms]
        base = [cs[j] for j in J]
        for i, c in enumerate(cs):
            if span(base+[c]) > len(base):
                assert all(vals[x, i] for x in xs)
            else:
                # A single linear function on the words of this cell.
                assert rank([x+(vals[x, i],) for x in xs]) == rank(xs)
        stack = [xs]
        while stack:
            part = stack.pop()
            for i in range(len(forms)):
                rare = [x for x in part if vals[x, i]]
                if 0 < 16*len(rare) < len(part):
                    heavy = [x for x in part if not vals[x, i]]
                    assert rank(heavy) < rank(part)
                    visits += len(part)
                    stack.extend([rare, heavy])
                    break
            else:
                leaves += 1
                deficit += len(part)*(u-rank(part))
                for i in range(len(forms)):
                    if any(vals[x, i] for x in part):
                        forced[i] += len(part)
    assert 16*deficit >= 15*visits > 0
    assert all(c <= 16*sum(bool(vals[x, i]) for x in words) for i, c in enumerate(forced))
    # Integer counts certify the codimension inequality via a product.
    N = len(words)
    assert 2**(7*deficit) * prod_sizes(cells)**15 <= N**(15*N)
    return len(cells), leaves, visits, deficit


def prod_sizes(cells):
    out = 1
    for xs in cells.values():
        out *= len(xs)**len(xs)
    return out


if __name__ == "__main__":
    for scale in (1, 7, 10**30):
        print("scale", scale, "cells, leaves, visits, deficiency", *check(scale))
