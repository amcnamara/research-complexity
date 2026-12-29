"""Lift the PL data of box.py. Check presentations without a Smith form library."""

from fractions import Fraction as Q
from itertools import permutations, product
from math import lcm

from box import check, identify, mesh, topology

SHEETS = tuple(range(5))


def inverse(p):
    return tuple(p.index(i) for i in SHEETS)


def even(p):
    return sum(b < a for i, a in enumerate(p) for b in p[i+1:]) % 2 == 0


def moved(p):
    return sum(i != j for i, j in enumerate(p))


def add(a, b, u=1, v=1):
    return [[u*x + v*y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def unit(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def lifted(ps, hits):
    """Entry by entry from actual sheet locations of the two oriented patches."""
    labels = list(product(range(len(ps)), SHEETS))
    out = [[0 for _ in labels] for _ in labels]
    for surface, arc, point, sign in hits:
        left = [(a, identify(surface, point, ps[a], i)) for a, i in labels]
        right = [(b, identify(arc, point, ps[b], j)) for b, j in labels]
        for row, x in enumerate(left):
            for col, y in enumerate(right):
                if x == y:
                    out[row][col] += sign
    return out


def orders(a):
    """Find the least multiplier taking each basis vector into the column lattice."""
    n = len(a)
    b = [list(map(Q, x+y)) for x, y in zip(a, unit(n))]
    for i in range(n):
        k = next(r for r in range(i, n) if b[r][i])
        b[i], b[k] = b[k], b[i]
        b[i] = [v / b[i][i] for v in b[i]]
        for k in range(n):
            if k != i and b[k][i]:
                b[k] = [x-b[k][i]*y for x, y in zip(b[k], b[i])]
    assert [row[:n] for row in b] == unit(n)
    return [lcm(*(row[j].denominator for row in b)) for j in range(n, 2*n)]


def rank11(columns):
    """Rank of a list of vectors over the field with 11 elements."""
    basis = {}
    for column in columns:
        v = [x % 11 for x in column]
        for i in range(len(v)):
            if v[i] and i not in basis:
                basis[i] = [(x * pow(v[i], -1, 11)) % 11 for x in v]
                break
            if v[i]:
                v = [(x-v[i]*y) % 11 for x, y in zip(v, basis[i])]
    return len(basis)


def predicted(p):
    return [1 if p[i] == i else 121 for i in SHEETS]


def block(ps, mu, parallel):
    mer = lifted(ps, mu)
    wide = lifted(ps, parallel)
    assert mer == unit(len(mer))
    # Correct from the downstairs diagram. Use the cap columns in the
    # provisional basis, independently of the claimed preferred matrix.
    k = sum(event[-1] for event in parallel)
    assert k == -2 and (1-30*k)*1 - 30*(-k) == 1
    raw = add(mer, wide, 1-30*k, 30)
    ix = list(product(range(len(ps)), SHEETS))
    for r, (a, i) in enumerate(ix):
        for c, (b, j) in enumerate(ix):
            val = 2*(i == j) - (ps[a][i] == j) - (ps[a][j] == i)
            assert raw[r][c] == (r == c) + 30*(a == b)*val
        assert sum(raw[r]) == 1
    return raw


def verify():
    hits = check()
    inner = [(i, tri) for i, k, tri in mesh() if k]
    outer = [(i, tri) for i, k, tri in mesh() if not k]
    cache, admissible = {}, []
    for p in permutations(SHEETS):
        for i in SHEETS:
            topology(inner, 1, 1, p, i)
            topology(outer, 0, 2, p, i)
        a = block([p], *hits)
        cache[p] = a
        assert block([inverse(p)], *hits) == a
        actual = orders(a)
        if even(p):
            # Values a preferred longitude can take in S5 have 30th power 1.
            for i in SHEETS:
                j = i
                for _ in range(30):
                    j = p[j]
                assert j == i
            if moved(p) in (0, 4):
                admissible.append(p)
                assert actual == predicted(p)
    assert len(cache) == 120 and len(admissible) == 16
    print("120 permutations, 600 lifted disks and annuli, 16 admissible values")

    for p, r in product(admissible, repeat=2):
        a = block([p, r], *hits)
        assert orders(a) == predicted(p) + predicted(r)
        relations = list(zip(*a))
        base = rank11(relations)
        e = unit(10)
        gains = [rank11(relations+e[j:j+5])-base for j in (0, 5)]
        assert gains == [moved(p)//2, moved(r)//2]
        assert sum(gains) == 10-base
        # Independently reverse the second sheet frame and exchange the marks.
        rev = tuple(reversed(SHEETS))
        r2 = tuple(rev[r[rev[i]]] for i in SHEETS)
        ix = [5+j for j in rev] + list(SHEETS)
        assert [[a[i][j] for j in ix] for i in ix] == block([r2, p], *hits)
    print("256 pairs, mixed entries, rebasings, exact orders and mod-11 ranks")

    p = next(v for v in admissible if moved(v) == 4)
    ident = unit(5)
    one = cache[p]
    # Four adverse controls for framing, orientation and the old scalar test.
    uncorrected = add(ident, lifted([p], hits[1]), 1, 30)
    fixed = next(i for i in SHEETS if p[i] == i)
    assert orders(uncorrected)[fixed] == 59
    assert sorted(orders(add(ident, one, 2, -1))) == [1]+[119]*4
    assert orders(add(ident, add(one, one, 1, -1))) == [1]*5
    assert sorted(orders(add(one, ident, 2, -1))) == [1]+[241]*4
    assert sorted(orders(block([p, p], *hits))) == [1]*2+[121]*8
    # Old torsion Z/1331 and one completely zero-linking filling, represented
    # by five meridian relations. The old order-121 subgroup dies mod 11.
    augmented = [row + [0]*6 for row in one] + [[0]*5+row for row in unit(6)]
    augmented[5][5] = 1331
    assert orders(augmented) == predicted(p) + [1331] + [1]*5
    rels = list(zip(*augmented))
    assert rank11(rels + [[11*u for u in unit(11)[5]]]) == rank11(rels)
    assert rank11(rels + unit(11)[:5]) == rank11(rels) + 2
    print("adverse orders 59, 119, 1, 241 vs 121, old 11-power torsion checked")


if __name__ == "__main__":
    verify()
