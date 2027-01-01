"""Exact tests of the prescribed loss table, including hidden zero columns."""
from itertools import combinations, product
from math import gcd


def row(mask, slots):
    return [int(s <= mask) for s in slots]


def loss(a, word):
    s, t, v = word
    j = len(a & v)
    return t*(1-s)+(s-t)*j+j*(j-1)//2


def rank(rows):
    """Row rank over the rationals, with integer arithmetic."""
    basis = {}
    for vector in rows:
        w = list(vector)
        for i, x in sorted(basis.items()):
            if w[i]:
                w = [x[i]*a-w[i]*b for a, b in zip(w, x, strict=True)]
        if any(w):
            g = gcd(*w)
            basis[next(i for i, v in enumerate(w) if v)] = [v//g for v in w]
    return len(basis)


def layer(r):
    n, k = 12*r, 3*r
    masks = list(map(frozenset, combinations(range(k), r)))
    slots = list(map(frozenset, combinations(range(k), min(r, 2))))
    d = len(slots)
    assert rank(row(a, slots) for a in masks) == d
    scale = max(1, r*(r-1))
    U = 1 << ((n+2)**2-1).bit_length()
    H = 2*d*U
    columns = []
    for mode, size in product(product(range(2), repeat=2), range(k+1)):
        s, t = mode
        for members in combinations(range(k), size):
            v = frozenset(members)
            word = (s, t, v)
            if r == 1:
                b = [loss(a, word) for a in masks]
            else:
                b = [2*t*(1-s)+r*(s-t)*len(e & v)+scale*int(e <= v) for e in slots]
            assert sum(map(abs, b)) <= H
            by_slot = dict(zip(slots, b, strict=True))
            for a in masks:
                y = loss(a, word)
                assert y >= 0
                assert scale*y == sum(by_slot[frozenset(p)]
                                      for p in combinations(a, min(r, 2)))
            columns.append((word, b))
    if r <= 2:
        assert len(masks) == d
    print("r, rank, words, pure entries", r, d, len(columns), len(masks)*len(columns))
    return masks, slots, columns, scale, 2*(8*H+1)


def split(masks, slots):
    side = frozenset(range(4))
    cross = [a for a in masks if 0 < len(a & side) < 3]
    assert all(any(e <= a for a in cross) for e in slots)
    for a in masks:
        y = loss(a, (0, 1, side))
        assert y == int(a not in cross) == loss(a, (0, 1, frozenset(range(4, 9))))
    assert {loss(a, (0, 1, side)) for a in masks if a not in cross} == {1}
    print("crossing triples, all pair coordinates positive", len(cross))


def marks(masks, slots):
    pairs = [frozenset([2*i, 2*i+1]) for i in range(4)]
    base = [a for a in masks if any(e <= a for e in pairs)]
    assert len(base) == 28
    old = [row(a, slots) for a in base]
    counts = list(map(sum, zip(*old, strict=True)))
    assert min(counts) == 1 and max(counts) == 7 and rank(old) == 25
    marked = []
    for bits in product(range(2), repeat=4):
        indices = [i+int(bits[i] != bits[i+1]) for i in (0, 2)]
        word = (0, 1, frozenset(2*i+bits[i] for i in range(4)))
        a = frozenset([8]+[2*i+1-bits[i] for i in indices])
        assert a not in base and loss(a, word) == 1
        assert all(loss(b, word) == 0 for b in base)
        marked.append((a, word))
    assert len(set(a for a, _ in marked)) == 16
    sets = [{j for j, (_, y) in enumerate(marked) if loss(a, y)} for a, _ in marked]
    assert all(len(s) == 4 for s in sets)
    for (i, s), (j, t) in combinations(enumerate(sets), 2):
        assert i in s and j in t and not (j in s and i in t)
        assert s-t and t-s
    for den in (2, 10**40, 2**300):
        # Numerators of mixtures (1-1/den)*center + e_a/den over 28*den.
        def mixed(a):
            return [(den-1)*s+28*x for s, x in zip(counts, row(a, slots), strict=True)]
        assert rank(mixed(a) for a in base) == 25
        assert all(min(mixed(a)) > 0 for a in masks)
        assert rank(mixed(a) for a in masks) == 36
    print("base, base rank, incompatible marks, regional lower bound", len(base),
          rank(old), len(marked), rank(old)+len(marked))
    return base, counts, marked


def rays(base, counts, marked, slots, columns, scale, C):
    # Affine test segments center+t*(e_A-e_B). No external graph is simulated.
    # On 0 <= t <= 1/(28*C) the two scales are 1/4 and 7t.
    bmask = frozenset((0, 1, 8))
    assert bmask in base
    q1, q2 = 7, 2*C
    checked = wrong_sign = 0
    for a, _ in marked:
        move = [x-y for x, y in zip(row(a, slots), row(bmask, slots), strict=True)]
        assert max(map(abs, move)) == 1
        v1 = counts
        v2 = [q2*t for t in move]
        for p, q in ((0, 1), (1, 3), (1, 1), (1, 10**30)):
            # t=p/(28*C*q), all row quantities multiplied by the denominator.
            den = 28*C*q
            w = [C*q*x+p*y for x, y in zip(counts, move, strict=True)]
            a1, a2 = den//4, 7*p
            assert max(w) == a1 and min(w) > 0 and a1 >= C*a2
            r1 = [q1*x-a1*y for x, y in zip(w, v1, strict=True)]
            assert max(map(abs, r1)) == a2
            assert all(q2*x == a2*y for x, y in zip(r1, v2, strict=True))
        for word, b in columns:
            x = sum(i*j for i, j in zip(b, v1, strict=True))
            y = sum(i*j for i, j in zip(b, v2, strict=True))
            z = y+C*q2*x
            assert min(x, z) >= 0
            assert x == scale*sum(loss(m, word) for m in base)
            wrong_sign += int(y+C*x < 0)
            for p, q in ((0, 1), (1, 3), (1, 1), (1, 10**30)):
                a1, a2 = 7*C*q, 7*p
                direct = C*q*x + scale*p*(loss(a, word)-loss(bmask, word))
                assert q1*q2*direct == (a1-C*a2)*q2*x + a2*z
                checked += 1
    assert wrong_sign > 0
    print("directions, entries, failures dropping the second multiplier",
          len(marked), checked, wrong_sign)


if __name__ == "__main__":
    layer(1)
    layer(2)
    masks, slots, columns, scale, C = layer(3)
    split(masks, slots)
    base, counts, marked = marks(masks, slots)
    rays(base, counts, marked, slots, columns, scale, C)
