"""Witness the dimensions using exact row elimination on the host coordinates."""
from itertools import combinations, product
from math import gcd
from dictionary import Face, binary_reading
from test_dictionary import choices, config


def affine_dim(f, assignments):
    pivots = {}
    for singles in assignments:
        full = binary_reading(f.h, singles)
        v = {i: full[k] for i, k in enumerate(f.keep, 1) if full[k]}
        v[0] = 1
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = v
                break
            # Multiply by the pivot of the other row and subtract an integer
            # multiple. Removing a common factor preserves rational rank.
            p = pivots[i]
            a, b = p[i], v[i]
            w = {j: a*t for j, t in v.items()}
            for j, t in p.items():
                w[j] = w.get(j, 0) - b*t
            scale = gcd(*w.values()) or 1
            v = {j: t//scale for j, t in w.items() if t}
    return len(pivots)-1


def independent(f):
    """A base assignment and one change for each free coordinate class."""
    off = dict.fromkeys(f.I, 0)
    root, other = f.I[:2]
    exits = dict.fromkeys(f.J, root)
    yield config(f, off, exits)
    for j in f.J:
        for i in f.I[1:]:
            yield config(f, off, {**exits, j: i})
    for j, k in combinations(f.J, 2):
        yield config(f, off, {**exits, j: k, k: j})
    for i in f.I:
        yield config(f, {**off, i: 1}, exits)
    for i, k in f.C:
        yield config(f, {**off, i: 1, k: 1}, exits)
    for i, j in sorted(f.D):
        target = other if i == root else i
        yield config(f, {**off, i: 1}, {**exits, j: target})


if __name__ == "__main__":
    f = Face(4, [])
    ones = (p for k in range(3) for p in combinations(f.h['bits'], k))
    assert affine_dim(f, ({v: int(v in p) for v in f.h['bits']} for p in ones)) == 78
    print("full hull 4", 78)
    for n in [4, 6, 8]:
        f = Face(n, [])
        pm = affine_dim(f, (config(f, {}, mate) for mate in choices([], f.J)))
        g = Face(n, range(1, n+1))
        cor = affine_dim(g, (config(g, dict(zip(g.I, x)), {})
                             for x in product((0, 1), repeat=n)))
        assert pm == n*(n-3)//2 and cor == n*(n+1)//2
        print("n, matching, correlation", n, pm, cor)
    for d, expected in [(2, 219), (3, 223), (None, 289)]:
        I = range(1, 5)
        ports = None if d is None else {(i, 5+3*(i-1)+t) for i in I for t in range(d)}
        f = Face(22, I, ports)
        dim = affine_dim(f, independent(f))
        assert dim == len(f.take) - len(f.J) == expected
        print("mixed 22, ports, displayed, dimension", d or "all", len(f.keep), dim)
