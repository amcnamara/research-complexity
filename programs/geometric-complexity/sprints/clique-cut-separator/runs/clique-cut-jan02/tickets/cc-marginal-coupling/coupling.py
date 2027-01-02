"""Simultaneous signed witnesses, exact common columns and both roundings."""
from fractions import Fraction as F
from itertools import combinations, product
from faces import Basis, Grid, g, clique, pairs, total, trade


def swap(D, a, b, f, h):
    assert {f, h} <= D and not {a, b} & D
    law = {D: 1, (D-{f}) | {a}: -1, (D-{h}) | {b}: -1,
           (D-{h, f}) | {a, b}: 1}
    assert pairs(law) == trade(a, b, f, h)
    return law


def corner(Z, fill, visible=None):
    """A common low-bit field encoding, including the possible unit trade."""
    out = {}
    for e, z in Z.items():
        assert int(z) == z and z > 0
        if visible is not None and e not in visible:
            # An unobserved entry only needs a legitimate encoding.
            out[e] = (int(z), 0)
            continue
        rem = int(z) % 32
        assert rem in (0, 1, 31)
        out[e] = int(z)+fill+(rem == 31), fill+(rem == 31)
        assert out[e][0] - out[e][1] == z
    return out


def check(inspect=None):
    grid = Grid(5, [(1, 1)]*2, markers=3)
    m, r, b = grid.m, grid.r, grid.B
    rows = list(grid.cuts)
    columns = {
        u: frozenset([grid.ends[i, 1][0] for i, v in enumerate(u) if v]
                     + grid.fill[:r-sum(u)]) for u in rows}
    a0, a1, a2 = grid.markers
    f0, f1, f2 = grid.fill[:3]
    initial = (a0, a1, f0, f1)
    hidden_change = (a0, a2, f1, f2)
    delta = trade(*initial)
    other = trade(*hidden_change)
    t = b**6
    c, eps = F(1, t), F(1, b**3)
    diff = eps-c
    Q = {}
    checked = rounded = made = 0
    for x, s in grid.cuts.items():
        q = grid.padded(x)
        Z = pairs(q)
        bad = total((1, Z), (-1, delta))
        assert sum((z ^ w).bit_count() for e, v in corner(Z, 18).items()
                   for z, w in zip(v, corner(bad, 18)[e])) == 4
        if inspect:
            inspect(grid, Z, True)
            inspect(grid, total((1, Z), (1, delta)), True)
            inspect(grid, bad, False)
        for y, D in columns.items():
            if D & s:
                continue
            law = total((1, q), (-1, swap(D, *initial)))
            assert pairs(law) == bad
            assert sum(v*g(len(A & s)) for A, v in law.items()) == -1
            assert {A for A, v in law.items() if v < 0} == {D}
            Q[x, y] = law, bad
            if inspect:
                for A in columns.values():
                    if len(A & s) == 1:
                        for step in (2, 4, 6, 128):
                            inspect(grid, total((1, bad), (step, clique(D)),
                                                (-step, clique(A))), True)

    for pin in product((-1, 0, 1), repeat=m):
        J = [i for i, v in enumerate(pin) if v < 0]
        if not J:
            continue
        h = len(J)
        partial = grid.padded(pin)
        basis = Basis(partial, len(grid.H)-1-h*(h+1)//2)
        observed = set(grid.H)-set(other)
        for i in J:
            for v in (0, 1):
                observed -= set(grid.unit(i, v))
        quad = {(i, j): trade(grid.ends[i, 1][0], grid.ends[j, 1][0], f1, f2)
                for i, j in combinations(J, 2)}
        for u in quad.values():
            observed -= set(u)
        assert set(delta) & observed
        compatible = [x for x in rows if all(i in J or x[i] == pin[i] for i in range(m))]
        P = {}
        for z, A in columns.items():
            if any(s == v == 1 for s, v in zip(pin, z)):
                continue
            terms = [i for i in J if z[i]]
            T = total((1, other), *((-1, grid.unit(i, 1)) for i in terms),
                      *((1, quad[i, j]) for i, j in combinations(terms, 2)))
            correction = total((-1, delta), (1, other), (4*t, T), (-4*t, clique(A)))
            law = total((1, partial), (4*t, {A: 1}), (1, basis.represent(correction)))
            assert min(law.values()) > 0 and law[A] >= 4*t
            assert set(law) - {A} <= set(partial)
            Z = pairs(law)
            assert Z == total((1, pairs(partial)), (-1, delta), (1, other), (4*t, T))
            if inspect:
                inspect(grid, Z, True)
            P[z] = law, Z
            made += 1
        for x in compatible:
            for y, D in columns.items():
                if (x, y) not in Q:
                    continue
                q, bad = Q[x, y]
                pd, Zd = P[y]
                for z, (pa, Za) in P.items():
                    if any(z[i] != y[i] for i in range(m) if i not in J):
                        continue
                    if len(columns[z] & grid.cuts[x]) != 1:
                        continue
                    trial = total((1+diff, q), (c, pd), (-eps, pa))
                    move = swap(D, *hidden_change)
                    aligned = []
                    for nu in (0, 1):
                        v = total((1, trial), (diff-nu, move))
                        assert min(v.values()) > 0 and sum(v.values()) == sum(q.values())
                        Z = pairs(v)
                        for fill in (0, 18, 30):
                            bits = corner(bad, fill)
                            for target in (Z, Zd, Za):
                                seen = corner(target, fill, observed)
                                assert all(bits[e] == seen[e] for e in observed)
                        if inspect:
                            inspect(grid, Z, True)
                        aligned.append(v)
                        rounded += 1
                    assert total((1-diff, aligned[0]), (diff, aligned[1])) == trial
                    checked += 1
    return len(Q), made, checked, rounded


if __name__ == "__main__":
    print("signed points, common columns, comparisons, integral repairs", check())
