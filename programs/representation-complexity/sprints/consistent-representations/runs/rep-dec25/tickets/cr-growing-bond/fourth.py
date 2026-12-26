"""Exact small controls for fourth.md, using rational squared contributions."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random


def grid(m):
    rows = [sum(1 << (i*m+j) for j in range(m)) for i in range(m)]
    cols = [sum(1 << (i*m+j) for i in range(m)) for j in range(m)]
    return rows, cols


def sign(u):
    return 1 - 2*(u.bit_count() % 2)


def sumq(v):
    return sum((p*x*x for p, x in v.values()), F(0))


def compile_case(masks, word, coords, shape, full):
    """Orthogonal projection by conditional means in disjoint mask classes.

    Each state stores its prior mass and the signed conditional mean.
    The square of its normalized coordinate is mass times mean squared.
    At the root project onto the supplied sign instead of class indicators.
    """
    cover = sum(1 << i for i in coords)
    if len(coords) == 1:
        v = {0: (F(1, 2), F(1)), cover: (F(1, 2), F(sign(word & cover)))}
        return v, [F(1)-sumq(v)**2]
    d = len(coords)//2 if shape == 'balanced' else 1
    left, la = compile_case(masks, word, coords[:d], shape, full)
    right, lb = compile_case(masks, word, coords[d:], shape, full)
    a, b = sumq(left), sumq(right)
    classes = defaultdict(list)
    allowed = {t & cover for t in masks}
    for i, (p, x) in left.items():
        for j, (q, y) in right.items():
            t = None if i is None or j is None else i | j
            if cover == full:
                k, s = 0, (-1 if t in masks else 1)
            else:
                k, s = (t if t in allowed else None), 1
            classes[k].append((p*q, s*x*y))
    v, loss = {}, []
    for k, vals in classes.items():
        p = sum(w for w, _ in vals)
        z = sum(w*x for w, x in vals)/p
        v[k] = p, z
        loss.extend(w*(x-z)**2 for w, x in vals)
    c = sumq(v)
    assert sum(loss) == a*b-c and sum(p for p, _ in v.values()) == 1
    concat = [w*x*x for vals in classes.values() for w, x in vals]
    concat.extend(p*z*z for p, z in v.values())
    slots = la + [a*a*d for d in lb] + [u*z for u in loss for z in concat]
    assert sum(slots) == 1-c*c
    return v, slots


def check_tree(m, shape):
    n = m*m
    masks = set(sum(grid(m), []))
    full = 2**n - 1
    for x in range(2**n):
        v, slots = compile_case(masks, x, list(range(n)), shape, full)
        s = v[0][1]
        target = sum((t in masks) == (sign(x & t) < 0) for t in range(2**n))
        value = (2*(1+s)**2+(1-s*s)**2+sum(slots))/4
        assert value*2**(n-1) == target
        assert value == 1+int(x == 0)-F(2, 2**n)*sum(sign(t & x) for t in masks)
    print(shape, m, 'words', 2**n, 'root slots', len(slots)+2)


def splits():
    rng = Random(492)
    tries = signs = 0
    for m in (32, 48, 64):
        rows, cols = grid(m)
        full = 2**(m*m)-1
        for trial in range(42):
            if trial == 0:
                u = sum(rows[:m//2])
            elif trial == 1:
                u = sum(cols[:m//2])
            else:
                size = rng.randint((m*m+2)//3, 2*m*m//3)
                u = sum(1 << i for i in rng.sample(range(m*m), size))
            assert m*m <= 3*u.bit_count() <= 2*m*m
            good = max(([a for a in side if 2 <= (a & u).bit_count() <= m-2]
                        for side in (rows, cols)), key=len)
            assert len(good)*8 >= m
            ext = [a & (full ^ u) for a in rows+cols]
            seen = 0
            for a in good:
                assert seen & (a & u) == 0
                seen |= a & u
                assert ext.count(a & (full ^ u)) == 1
                signs += 1
            tries += 1
    print('balanced cuts', tries, 'isolated signs', signs)


if __name__ == '__main__':
    for k, mode in product((2, 3), ('balanced', 'comb')):
        check_tree(k, mode)
    splits()
