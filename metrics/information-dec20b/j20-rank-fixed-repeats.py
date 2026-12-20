"""Rational controls for tuple simulation, local precision and the triangle lift."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, factorial, prod


def lagrange(nodes):
    for u in nodes:
        c = [F(1)]
        for v in nodes:
            if u != v:
                c = [(x-v*y)/(u-v) for x, y in zip([F(0)] + c, c + [F(0)])]
        yield c


@cache
def weights(k, J, j):
    h = F(J, 128*k)
    nodes = [h * F(i*i, J*J) for i in range(J+1)]
    w = [(t, c[j]) for t, c in zip(nodes, lagrange(nodes)) if c[j]]
    assert sum(abs(v) for _, v in w) <= 3*(256*k*J)**j
    for l in range(J+1):
        assert sum(v*t**l for t, v in w) == int(j == l)
    return w


@cache
def quadrature(k, j):
    b = F(1, 2**(j-1))
    grid = [F(i, 4*k) for i in range(k+1)]
    out = [(F(1, 2**i), b**i) for i in range(1, 5*k+1)]
    for t, c in zip(grid, lagrange(grid)):
        val = F(0)
        for l, u in enumerate(c):
            r = b / 2**l
            val += u*r**(5*k+1)/(1-r)
        out.append((t, val))
    assert sum(abs(x) for _, x in out) <= 2
    for l in range(k+1):
        assert 1 + sum(x*t**l*(1-2**(j-1+l)) for t, x in out) == 0
    return out


@cache
def lift(k, J, j):
    # Atom coefficients indexed by (main branch probability, atom probability).
    out = defaultdict(F)
    for u, x in weights(k, J, j):
        out[1, u] += x
    for t, c in quadrature(k, j):
        def add(T, U, coeff):
            assert 0 <= U <= T <= F(1, 2)
            out[T, U] += c*coeff
            out[2*T, 2*U] -= c*coeff/2
        if t == F(1, 2):
            for u, x in weights(k, J, j):
                add(t, u, x)
        else:
            for l in range(j+1):
                for x, a in weights(k, J, l):
                    for y, b in weights(k, J, j-l):
                        add(t+x+y, x, a*b*(-1)**(j-l))
    out = {key: v for key, v in out.items() if v}
    assert sum(out.values()) == sum(v*(1-t) for (t, u), v in out.items()) == 0
    main = defaultdict(F)
    for (t, u), v in out.items():
        if t:
            main[u/t] += t*v
    assert {x: y for x, y in main.items() if y} == dict(weights(k, J, j))
    assert sum(map(abs, out.values())) <= 40*(j+1)*(256*k*J)**j
    total = F(0)
    for a in range(k+1):
        for b in range(k-a+1):
            y = sum(v*(1-t)**(k-a-b)*(t-u)**a*u**b for (t, u), v in out.items())
            total += abs(y)*comb(k, a)*comb(k-a, b)
    if J == k:
        assert total == 0
    else:
        assert 0 < total <= 40*(j+1)*(256*k*J)**j*F(1, 2**J)
    return out


def atoms(rows, k, d):
    """Each row is a tuple of conditional label laws after the next letter."""
    for j in range(2, k+1):
        for l in range(1, j+1):
            mult = F((-1)**(j-l+1)*comb(j, l)*l**j, factorial(j))*d**j
            for r in product(rows, repeat=l):
                z = tuple(sum(a[i] for a, p in r)/l for i in range(len(rows[0][0])))
                yield j, z, mult*prod(p for a, p in r)


def mix(x, y, u):
    return tuple((1-u)*a + u*b for a, b in zip(x, y))


def fixed_tree(d, k=3):
    # One input bit, two labels and an erasure. Nonuniform signal on both inputs.
    e = [(F(1)-p, p, F(0)) for p in (F(0), F(1))]
    erase = (F(0), F(0), F(1))
    b = (F(1, 7), F(4, 5))
    paths = [[(e[i], (1-p, p)[i]) for i in range(2)] for p in b]
    strat = [(tuple(a/2 for a in x+y), u*v) for (x, u), (y, v) in product(*paths)]
    parent = [(j, z, a) for j, z, a in atoms(strat, k, d)]
    er = tuple(x/2 for x in erase*2)
    signed = defaultdict(F)
    for j, z, a in parent:
        for u, c in weights(k, k, j):
            signed[mix(er, z, u)] += c*a
    for i in range(2):
        # Force a genuine discrepancy between consuming parent atoms and
        # the new local atoms by using an average of two draws for the latter.
        doubled = [(mix(z, z2, F(1, 2)), a*b2)
                   for (z, a), (z2, b2) in product(paths[i], repeat=2)]
        gamma = [(j, z, a/2) for j, z, a in atoms(doubled, k, d)]
        gamma += [(j, tuple(2*x for x in z[3*i:3*i+3]), -a/2) for j, z, a in parent]
        for j, z, a in gamma:
            for (t, u), c in lift(k, k, j).items():
                main = tuple((t-u)*x + u*y for x, y in zip(erase, z))
                alt = tuple((1-t)*x for x in erase)
                signed[alt+main if i else main+alt] += a*c
    signed = {x: a for x, a in signed.items() if a}
    assert sum(signed.values()) == 0 and len(signed) > 100
    exact = tuple(y/2 for p in b for y in (1-p, p, F(0)))
    cells = 0
    for off, size in ((0, 6), (0, 3), (3, 3)):
        mass = F(size, 6)
        aa, bb = (tuple(x/mass for x in r[off:off+size]) for r in (er, exact))
        observed = defaultdict(F)
        for z, a in signed.items():
            r = z[off:off+size]
            prob = sum(r)
            if prob:
                for ix in product([i for i, y in enumerate(r) if y], repeat=k):
                    observed[ix] += a*prod(r[i] for i in ix)/prob**(k-1)
        cc = mix(aa, bb, d)
        for ix in product(range(size), repeat=k):
            value = (1-k*d)*prod(aa[i] for i in ix)
            value += d*sum(prod((bb if h == l else aa)[i] for h, i in enumerate(ix))
                           for l in range(k))
            assert mass*prod(cc[i] for i in ix) + observed[ix] == mass*value
            cells += 1
    return len(signed), cells


def chebyshev(k, m):
    coeff = [F(sum((-1)**l*comb(2*m, 2*l)*comb(k-m, j-l)
                   for l in range(max(0, j-k+m), min(m, j)+1)), comb(k, j))
             for j in range(k+1)]
    if 2*m <= k:
        assert max(map(abs, coeff)) <= (k+1)*3**((m*m+k-1)//k)
    for d in (F(1), F(1, 2**30)):
        s = min(d/2, F(1, 8*m*m))
        def value(p):
            return sum(v*comb(k, j)*p**j*(1-p)**(k-j) for j, v in enumerate(coeff))
        assert 1 - 2*value(s) + value(2*s) >= m**4*s*s/2


if __name__ == "__main__":
    n = 0
    for k in range(2, 15):
        for j in range(2, k+1):
            weights(k, k, j)
            quadrature(k, j)
            n += 1
    print("coefficient and quadrature rules", n)
    print("triangle atom counts", [len(lift(*x)) for x in
          ((2, 2, 2), (3, 3, 2), (3, 3, 3), (5, 5, 4), (8, 3, 2), (11, 4, 3))])
    print("signed atoms and full triple cells", fixed_tree(F(1, 2**28)))
    values = {(k, m) for k in range(2, 81) for m in (2, max(2, k//2), k)}
    for k, m in sorted(values):
        chebyshev(k, m)
    print("endpoint comparisons", 2*len(values))
