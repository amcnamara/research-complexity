"""Exact payments, active readings and invertibility on first-prefix panel words."""
from fractions import Fraction as F
from itertools import product

p, r, q, t = 3, 3, 2, 2
eta = F(1, 8*p)
B = [[(1-eta)*(l == k) + eta/r for l in range(r)] for k in range(r)]
inv = [[(F(l == k) - eta/r)/(1-eta) for l in range(r)] for k in range(r)]
X = [[F(1) for j in range(q)] for a in range(p)]
Y = [[1+F(a+1+j, 12) for j in range(q)] for a in range(p)]


def panel_price(tags, w, selector, i, l, j):
    # Each selector other than the desired one already loses at the earlier step.
    loss = F(100*(selector != i))
    if l is None:  # d_1 at its prescribed prefix
        return loss
    # Ordinary prefix one. All other items off, all tags at least one.
    A = sum(max(0, w[0][u]-sum(w[v][u] for v in range(tags[l*q+u])))
            for u in range(q))
    if j is None:
        return loss + A
    return loss + A + sum(w[v][j] for v in range(tags[l*q+j])) - w[0][j]


def panel_column(i, l, j):
    z = {('selector', i): F(1)}
    if l is not None and j is not None:
        z['unit', l, j] = z['shared', j] = F(1)
        for k in range(r):
            z['dense', k, j] = B[k][l]
    return z


def rows(tags, w, selector):
    core = {('selector', i): F(100*(selector != i)) for i in range(t)}
    direct, shared, dense = [core.copy() for _ in range(3)]
    for j in range(q):
        a = [sum((w[v][j] for v in range(1, tags[l*q+j])), F(0)) for l in range(r)]
        mean = sum(a)/r
        shared['shared', j] = min(a)
        for k in range(r):
            direct['unit', k, j] = a[k]
            shared['unit', k, j] = a[k]-min(a)
            if min(a) > 0:
                price = (a[k]-eta*mean)/(1-eta)
                assert price > 0 and B[k][k]*price >= (1-3*p*eta)*a[k]
                dense['dense', k, j] = price
            else:
                dense['unit', k, j] = a[k]
    return direct, shared, dense


def main():
    for k, l in product(range(r), repeat=2):
        assert sum(inv[k][i]*B[i][l] for i in range(r)) == int(k == l)
        assert all(x > 0 for x in B[k]) and sum(B[k]) == sum(inv[k]) == 1
    columns = {(i, l, j): panel_column(i, l, j)
               for i, l, j in product(range(t), [None, *range(r)], [None, *range(q)])}
    flips = {}
    for i, l, j in product(range(t), range(r), range(q)):
        points = [columns[i, a, b] for a, b in ((l,j), (l,None), (None,j), (None,None))]
        flips[i, l, j] = {s: x for s in set.union(*(set(z) for z in points))
                          if (x := sum(a*z.get(s, 0) for a, z in zip((1,-1,-1,1), points)))}
        assert ('selector', i) not in flips[i, l, j]
    payments = mixed = double = crossed = 0
    load = [0]*q
    for tags in product(range(1, p+1), repeat=r*q):
        for i in range(t):
            profiles = [rows(tags, w, i) for w in (X, Y)]
            for w, profile in zip((X, Y), profiles):
                for row in profile:
                    assert all(x >= 0 for x in row.values())
                    for cell, z in columns.items():
                        value = sum(row.get(s, 0)*v for s, v in z.items())
                        assert value == panel_price(tags, w, i, *cell)
                        assert value or not any(row.get(s, 0) for s in z)
                        payments += 1
            for j in range(q):
                eligible = min(tags[l*q+j] for l in range(r)) >= 2
                for l in range(r):
                    slot = ('shared', j)
                    z = flips[i, l, j]
                    if eligible:
                        load[j] += 1
                    for w, (_, shared, dense) in zip((X, Y), profiles):
                        a = panel_price(tags, w, i, i, l, j)
                        assert (shared[slot] > 0) == eligible
                        for row in shared, dense:
                            assert sum(row.get(s,0)*v for s,v in z.items()) == a
                            mixed += 1
                        if eligible:
                            assert all(dense['dense', k, j]*z['dense', k, j] > 0 for k in range(r))
                            assert not dense.get(('unit', l, j))
                    if eligible and tags[l*q+j] == min(tags[k*q+j] for k in range(r)):
                        assert all(profile[1][slot] == panel_price(tags, w, i, i, l, j)
                                   for w, profile in zip((X,Y), profiles))
                        double += 1
                    elif not eligible and tags[l*q+j] != 1:
                        assert profiles[0][1][slot] == 0 < panel_price(tags, X, i, i, l, j)
                        crossed += 1
    assert load == [t*r*(p-1)**r*p**(r*(q-1))]*q
    print("panel columns, payments, mixed values", len(columns), payments, mixed)
    print("full payments at both rows, zero despite loss", double, crossed)
    print("load per dense slot", [F(x, p**(r*q)) for x in load])


if __name__ == '__main__':
    main()
