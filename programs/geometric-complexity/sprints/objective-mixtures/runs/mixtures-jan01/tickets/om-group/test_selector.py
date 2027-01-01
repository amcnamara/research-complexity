"""Finite checks on nonnegative products for the sparse grouped estimate."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def subs(s):
    for h in range(len(s)+1):
        yield from map(frozenset, combinations(s, h))


def mean(values):
    values = list(values)
    return sum(values, F(0))/len(values)


def tests(q, dense):
    labels = frozenset(range(q))
    e = F(1, 4) if dense else F(1)
    m = {(i, y): 1-e*(i in y) for i in labels for y in subs(labels)}
    # Mix the row indicators with a strictly positive constant part.
    f = {(i, z): F((q-1)*(i == z)+1 if dense else i == z)
         for i, z in product(labels, repeat=2)}
    g = {(y, z): ((m[z, y]-sum(m[i, y] for i in labels)/(2*q-1))/(q-1)
                 if dense else m[z, y]) for z in labels for y in subs(labels)}
    assert min(g.values()) >= 0
    for (i, y), val in m.items():
        assert sum(f[i, z]*g[y, z] for z in labels) == val

    norm = q*2**(q-1)
    mass = inv_size = inv_row = gap = plus = move = column = F(0)
    cells = 0
    for r, z in product(subs(labels), labels):
        a = sum((f[i, z] for i in r), F(0))
        if not a:
            continue
        b0 = mean(g[y, z] for y in subs(labels-r))
        for j in labels-r:
            if b0:
                off = mean(g[y, z] for y in subs((labels-r)-{j}))
                column += a*b0*2*(off/(2*b0)-F(1, 2))**2/norm
        for i in r:
            cells += 1
            b1 = mean(g[y | {i}, z] for y in subs(labels-r))
            u = f[i, z]/a
            w = f[i, z]*b0/norm
            gap += f[i, z]*(b0-b1)/norm
            if w:
                x = max(F(0), 1-b1/b0)
                mass += w
                inv_size += w/len(r)
                inv_row += w/(len(r)*u)
                plus += w*x
                move += w*(1-u)*x**2/(8*u)
    assert mass == 1 and inv_row <= 1
    assert inv_size == F(2**q-1, norm)
    assert e == gap <= plus and column >= move
    if dense:
        assert plus > gap and move > 0
    return cells


def coupled():
    # Two blocks of size two. The row factors are not tensor products.
    letters = (0, 1)
    rows = list(product(letters, repeat=2))
    cols = list(product(subs(letters), repeat=2))
    m = {(a, b): F(1)-sum((i in y for i, y in zip(a, b)), F(0))/8
         for a in rows for b in cols}
    f = {(a, z): 1+3*(a == z) for a in rows for z in rows}
    g = {(b, z): (m[z, b]-sum(m[a, b] for a in rows)/7)/3
         for b in cols for z in rows}
    assert min(g.values()) > 0
    n = 0
    for r in subs(letters):
        if not r:
            continue
        for i, y in product(letters, subs(letters)):
            value = sum(mean(f[(i, j), z] for j in r)*
                        mean(g[(y, b), z] for b in subs(set(letters)-r))
                        for z in rows)
            assert value == 1-F(i in y, 8)
            n += 1
    return n


def upper():
    # On one-hit cells the charge depends only on whether the selected
    # subcollection includes the unique hitting block.
    for h in range(1, 13):
        for s in range(h+1):
            groups = list(combinations(range(h), s))
            assert len(groups) == comb(h, s)
            for i in range(h):
                assert mean(int(i not in g) for g in groups) == 1-F(s, h)


if __name__ == "__main__":
    print("position / factor checks", sum(tests(q, d) for q in range(2, 9) for d in (0, 1)))
    print("coupled restrictions", coupled())
    upper()
    print("upper example passed")
