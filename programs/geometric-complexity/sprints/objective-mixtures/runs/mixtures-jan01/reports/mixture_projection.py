"""Exact checks on the projection obstruction. No optimization oracle is used."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random


def pairs(xs):
    return list(combinations(xs, 2))


def reduce_row(row, piv):
    z = {i: Q(c) for i, c in enumerate(row) if c}
    coeff = {}
    while z and min(z) in piv:
        h = min(z)
        c = z[h]
        v, beta = piv[h]
        for i, x in v.items():
            z[i] = z.get(i, 0) - c*x
            if not z[i]:
                del z[i]
        for i, x in beta.items():
            coeff[i] = coeff.get(i, 0) + c*x
    return z, coeff


def basis(rows):
    piv = {}
    for j, row in enumerate(rows):
        z, beta = reduce_row(row, piv)
        if z:
            h = min(z)
            c = z[h]
            beta[j] = -1
            piv[h] = ({i: x/c for i, x in z.items()},
                      {i: -x/c for i, x in beta.items() if x})
    return piv


def control(r, n, p, q, seed, repeated=False, on_pin=False):
    rng = Random(seed)
    k = 3*r
    t = k-1-p
    edges = pairs(range(k))
    h = n-2
    pins = {h, h+1}
    words = range(1 << h)
    w = [[rng.randrange(-5, 6) for _ in range(p)] for _ in range(k)]
    if repeated:
        w = [[int(i == (h if on_pin else k-1-j)) for j in range(p)] for i in range(k)]
    extras = [[rng.randrange(-3, 4) for _ in edges] for _ in range(q)]
    masks = [set(s) for s in combinations(range(k), r)]

    def phi(a):
        out = [1] + [int(i in a) for i in range(k)]
        for i in range(k):
            out.extend(sum(w[j][l] for j in a) if i in a else 0 for l in range(p))
        out.extend(sum(c for c, (i, j) in zip(row, edges)
                       if i in a and j in a) for row in extras)
        return out

    def tight(a):
        return 1 <= len(pins & a) and len(a & set(range(n))) <= 2

    tight_rows = [a for a in masks if tight(a)]
    all_rows = [phi(a) for a in masks]
    tight_data = [phi(a) for a in tight_rows]
    full = len(basis(all_rows))
    free = len(edges)-full
    if not repeated:
        assert free == max(0, comb(t+1, 2)-k-q), (full, free)
    else:
        assert free >= comb(t+1, 2)-k-q
    features = [[int(i in a and j in a) for i, j in edges] for a in tight_rows]
    assert len(edges)-len(basis(features)) == 1+h+comb(h, 2)
    piv = basis(tight_data)
    if on_pin:
        assert len(piv) < full
        return len(tight_rows), full-len(piv)
    if free < comb(n, 2) and not repeated:
        return len(tight_rows), 0, 0, free
    assert len(piv) == full
    count = entries = 0
    disj = 0
    for code in words:
        s = code.bit_count()
        if s > r:
            continue
        a = {i for i in range(h) if code >> i & 1} | set(range(n, n+r-s))
        target = phi(a)
        rest, beta = reduce_row(target, piv)
        assert not rest and sum(beta.values()) == 1
        # Positive tight base adjusted by an explicit rational multiple.
        d = 1 + len(tight_data)*(1+max(map(abs, beta.values())))
        weight = [Q(1, len(tight_data))-beta.get(i, 0)/d
                  for i in range(len(tight_data))]
        assert min(weight) > 0 and sum(weight)+1/d == 1
        for l, x in enumerate(target):
            assert sum((weight[j]-Q(1, len(tight_data)))*row[l]
                       for j, row in enumerate(tight_data)) + x/d == 0
        for word in words:
            v = pins | {i for i in range(h) if word >> i & 1}
            assert all(len(z & v) in (1, 2) for z in tight_rows)
            assert len(a & v) == (code & word).bit_count()
            disj += int(not code & word)
            entries += 1
        count += 1
    assert disj == sum(comb(h, i)*2**(h-i) for i in range(min(r,h)+1))
    return len(tight_rows), count, entries, free


if __name__ == '__main__':
    fixtures = [(3, 6, 0, 0), (3, 6, 0, 12), (3, 6, 1, 4),
                (3, 5, 2, 2), (3, 4, 3, 0), (3, 3, 4, 0),
                (3, 3, 5, 0), (4, 8, 2, 0), (4, 6, 3, 1),
                (4, 5, 4, 0)]
    for i, args in enumerate(fixtures):
        print(args, control(*args, 137+i))
    # Nongeneric projection observing a single filler star.
    print("filler star",
          control(3, 6, 1, 0, 33, repeated=True))
    print("pin star, tight count and rank drop",
          control(3, 6, 1, 0, 33, repeated=True, on_pin=True))
