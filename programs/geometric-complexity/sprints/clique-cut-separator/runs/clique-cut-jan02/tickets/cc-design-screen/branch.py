"""Boundary and fixed-library checks for the screened child comparison."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb, lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[3]), str(HERE.parent/'cc-marginal-coupling')]
from controls import block_pairs, field_size, moments
from faces import Grid, clique, edge, g, pairs, total, trade
from coupling import corner


field_size = lru_cache(None)(field_size)


def signed(r, fields):
    assert len(fields) == comb(3*r, 2)
    assert all(x >= 0 and x.bit_length() <= field_size(r)
               for pq in fields.values() for x in pq)
    return {e: p-q for e, (p, q) in fields.items()}


def ell(r, y, S):
    return (Q(sum(y.values()), comb(r, 2))
            - Q(sum(z*((a in S)+(b in S)) for (a, b), z in y.items()), r-1)
            + sum(z for (a, b), z in y.items() if a in S and b in S))


def twins(r, fields):
    y = signed(r, fields)
    if min(y.values()) < 0:
        return 'entry'
    if not any(y.values()):
        return 'zero'
    groups = []
    for i in range(3*r):
        for group in groups:
            j = group[0]
            if all(y[edge(i, t)] == y[edge(j, t)] for t in range(3*r) if t not in (i, j)):
                group.append(i)
                break
        else:
            groups.append([i])
    assert len(groups) <= 6
    mass = Q(sum(y.values()), comb(r, 2))
    return min(ell(r, y, set().union(*(a[:n] for a, n in zip(groups, sizes)))) / mass
               for sizes in product(*(range(len(group)+1) for group in groups)))


def controls():
    def enc(z, shift):
        scale = lcm(*(v.denominator for v in z.values()))
        return {e: (int(scale*v)+shift, shift) for e, v in z.items()}

    laws = [{frozenset(2*i+v for i, v in enumerate(x)): Q(1, 4)
             for x in product((0, 1), repeat=3) if sum(x) % 2 == parity}
            for parity in (0, 1)]
    z, z1 = (moments(law, 9)[1] for law in laws)
    assert z == z1
    for shift in (0, 17):
        assert twins(3, enc(z, shift)) == 0
        zero = enc(dict.fromkeys(z, Q()), shift)
        assert twins(3, zero) == 'zero'
        zero[0, 1] = shift, shift+1
        assert twins(3, zero) == 'entry'
    good, bad, free = (block_pairs(t) for t in (Q(2), Q(3, 2), Q(5, 2)))
    cases = [(good, 0), (free, Q(1, 16))]
    for b in (0, 1, 37, 257, 2048):
        delta = Q(1, 1 << b)
        cases.append(([a+delta*(c-a) for a, c in zip(good, bad)], -delta/8))
    for weights, expected in cases:
        y = {(i, j): weights[(i >= 5)+(j >= 5)] for i, j in combinations(range(15), 2)}
        for shift in (0, 113):
            assert twins(5, enc(y, shift)) == expected
    return 2*len(cases)


def center(grid):
    """Count tight masks through each edge by nonfiller pattern only."""
    ans = {}
    for size in range(5):
        for A in combinations(range(grid.fill[0]), size):
            lo = hi = len(set(A) & set(grid.markers))
            for i in range(grid.m):
                counts = [len(set(A) & set(grid.ends[i, b])) for b in (0, 1)]
                lo += min(counts)
                hi += max(counts)
            if lo < 1 or hi > 2:
                continue
            for e in combinations([*A, *grid.fill], 2):
                n = sum(v in grid.fill for v in e)
                if size+n <= grid.r:
                    ans[e] = ans.get(e, 0)+comb(len(grid.fill)-n, grid.r-size-n)
    return ans


def restrict(m, value):
    """Read low-order coefficients, peel provable signs, keep half the margin."""
    c = value(set())
    a = {i: value({i})-c for i in range(m)}
    b = {(i, j): value({i, j})-c-a[i]-a[j] for i, j in combinations(a, 2)}
    fixed = {}
    while a:
        for i, slope in a.items():
            interactions = [b[edge(i, j)] for j in a if i != j]
            lo = slope+sum(min(0, v) for v in interactions)
            hi = slope+sum(max(0, v) for v in interactions)
            if lo >= 0 or hi <= 0:
                anchor = int(lo < 0)
                fixed[i] = anchor, (-hi if anchor else lo)/2
                c += a.pop(i)*anchor
                for j in a:
                    a[j] += anchor*b.pop(edge(i, j))
                break
        else:
            break
    return c, a, b, fixed


def margin(grid, H, y):
    assert min(y.values()) >= 0
    L = Q(sum(y.values()), sum(H.values()))
    assert 8*sum(map(abs, total((1, y), (-L, H)).values())) < L

    def value(A):
        S = set(grid.markers)
        for i in range(grid.m):
            S.update(grid.ends[i, int(i in A)])
        return ell(grid.r, y, S)

    return restrict(grid.m, value)


def coupling():
    # The reference generator enumerates tiny fixtures. The test uses only pairs.
    grid = Grid(5, [(1, 1)]*2, markers=3)
    H = center(grid)
    assert total((grid.B**14, H)) == grid.H
    delta = trade(*grid.markers[:2], *grid.fill[:2])
    count = 0
    for pin in product((-1, 0, 1), repeat=grid.m):
        Z = pairs(grid.padded(pin))
        for step in (-1, 0, 1):
            fields = corner(total((1, Z), (step, delta)), 18)
            y = signed(grid.r, fields)
            assert sum(y.values()) == sum(grid.H.values())
            assert all(sum(v for e, v in y.items() if i in e) ==
                       sum(v for e, v in grid.H.items() if i in e) for i in range(3*grid.r))
            if step == -1:
                assert sum((p ^ q).bit_count() for e, v in corner(Z, 18).items()
                           for p, q in zip(v, fields[e])) == 4
            c, a, b, fixes = margin(grid, H, y)
            assert not a and not b and c == step
            assert set(fixes) == set(range(grid.m))
            for i, choice in enumerate(pin):
                actual, kept = fixes[i]
                if choice < 0:
                    assert kept == 0
                else:
                    assert actual == choice and 2*kept == grid.B**11
            # Cross-check the analytic certificate on the four fixture choices.
            for x, S in grid.cuts.items():
                lower = sum(w for i, (v, w) in fixes.items() if x[i] != v)
                actual = ell(grid.r, y, S)
                assert actual == c+2*lower
                if c >= 0:
                    assert 0 <= c+lower <= actual
            count += 1
    return count
def library():
    """Decode support from center-plus-one-mask controls without orientation hints."""
    class Layout:
        r = 9
        m = 7
        markers = [0, 1]
        ends = {(i, b): [2+2*i+b] for i in range(7) for b in range(2)}
        fill = list(range(16, 27))

    grid = Layout()
    H = center(grid)
    assert len(H) == comb(27, 2)
    count = 0
    for A in combinations(range(grid.m), 4):
        mask = [grid.ends[i, 1][0] for i in A]+grid.fill[:grid.r-len(A)]
        y = total((2048, H), (1, clique(mask)))
        c, a, b, fixed = margin(grid, H, y)
        assert c == 1 and set(a) == set(A) and set(a.values()) == {-1}
        assert set(b.values()) == {1}
        assert all(v == (0, 0) for v in fixed.values())
        assert max(y.values()).bit_length() <= field_size(grid.r)
        count += 1
    return count


def rank(rows):
    basis = {}
    for row in rows:
        row = list(map(Q, row))
        for i in range(len(row)):
            x = row[i]
            if not x:
                continue
            if i not in basis:
                basis[i] = [y/x for y in row]
                break
            row = [y-x*z for y, z in zip(row, basis[i])]
    return len(basis)


def fibers():
    """Rank on one- and two-hit fibers after omitting one reveal."""
    count = 0
    for m in range(4, 9):
        for t in range(3, m+1):
            for skip in (None, 0, m-1):
                J = set(range(m))-{skip}
                A = J & set(range(t))
                # Only sparse outside choices are needed to fix a quadratic.
                def rows():
                    for i in (1, 2):
                        for hit in combinations(A, i):
                            for n in range(3):
                                for outside in combinations(J-A, n):
                                    S = set(hit+outside)
                                    yield ([1]+[j in S for j in J]
                                           +[u in S and v in S for u, v in combinations(J, 2)])

                assert rank(rows()) == len(J)+comb(len(J), 2)
                count += 1
    return count


if __name__ == '__main__':
    print('block encodings, fixed-mass controls, support tests, codimension tests')
    print(controls(), coupling(), library(), fibers())
