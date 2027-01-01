"""Exact fixtures of the low-rank mixture geometry in patterns.md."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial


def pivots(rows):
    # Column indices of a basis, with exact row operations.
    e = {}
    for row in rows:
        v = list(map(F, row))
        for j, old in e.items():
            v = [x-v[j]*y for x, y in zip(v, old, strict=True)]
        if any(v):
            j = next(i for i, x in enumerate(v) if x)
            e[j] = [x/v[j] for x in v]
    return tuple(e)


def coordinates(basis, d):
    # The entire list of binary vectors in this partial span.
    reduced = []
    for i, b in enumerate(basis):
        v = list(map(F, b)) + [F(i == h) for h in range(len(basis))]
        for j, old in reduced:
            v = [x-v[j]*y for x, y in zip(v, old, strict=True)]
        j = next(h for h in range(d) if v[h])
        reduced.append((j, [x/v[j] for x in v]))
    for bit in product((0, 1), repeat=d):
        v = list(map(F, bit)) + [F(0)]*len(basis)
        for j, old in reduced:
            v = [x-v[j]*y for x, y in zip(v, old, strict=True)]
        if not any(v[:d]):
            yield bit, tuple(-x for x in v[d:])


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def energy(s, t, count):
    return t*(1-s)+(s-t)*count + count*(count-1)//2


def check(masks, weights, count):
    k, h = len(masks[0]), len(masks)
    r = k//3
    assert all(sum(m) == r for m in masks)
    a = list(zip(*masks, strict=True))
    cols = pivots(a)
    d = len(cols)
    count[0] += 1
    count[1] += int(h > d)
    codes = [tuple(bit[j] for j in cols) for bit in a]
    # Explicit scalar readings for the finite fixtures only. The
    # simultaneous projection bound in the note is a hand argument.
    proj = [10**(22*i) for i in range(k)]
    M = [[dot(weights, [u*v for u, v in zip(ai, aj, strict=True)])
          for aj in a] for ai in a]
    vals = [dot(proj, row) for row in M]
    basis, centers, labels = [], [], []
    while True:
        choices = dict(coordinates(basis, d))
        scores = {b: dot(c, centers) for b, c in choices.items()}
        dist = [min(abs(x-v) for v in scores.values()) for x in vals]
        for i, v in enumerate(dist):
            assert (v == 0) == (codes[i] in choices)
        if max(dist) == 0:
            assert len(basis) == d
            break
        j, gap = max(enumerate(dist), key=lambda p: p[1])
        near = next(v for v in scores.values() if abs(v-vals[j]) == gap)
        centers.append(near + (gap if vals[j] > near else -gap))
        assert centers[-1] == vals[j]
        labels.append(j)
        basis.append(codes[j])
        count[2] += 1
    assert len(choices) == 2**d
    C = 1+d*factorial(d)
    xi = F(1)
    for bit, c in choices.items():
        evaluated = [dot(c, (atom[j] for j in labels)) for atom in masks]
        assert 1+sum(map(abs, c)) <= C
        for i in range(k):
            errors = [u-v for u, v in zip(a[i], evaluated, strict=True)]
            vector = [F(i == j) for j in range(k)]
            for j, x in zip(labels, c, strict=True):
                vector[j] -= x
            image = [dot(vector, row) for row in M]
            quad = dot(weights, [e*e for e in errors])
            assert quad == dot(vector, image)
            norm = max(map(abs, image))
            assert quad <= C*norm
            penalty = abs(vals[i]-scores[bit])
            assert penalty == abs(dot(image, proj))
            assert (penalty == 0) == (bit == codes[i])
            if norm:
                xi = min(xi, penalty/norm)
            predicted = [int(v >= F(1, 2)) for v in evaluated]
            paid = dot(weights, [abs(u-v) for u, v in zip(a[i], predicted, strict=True)])
            assert paid <= 4*quad
            assert 4*C*k/xi*penalty >= k*paid
            count[3] += 1
            count[4] += int(paid > 0)
            count[5] += int(any(v not in (0, 1) for v in evaluated))
    assert xi > 0


def replacement(count):
    for k in (2, 3):
        bits = list(product((0, 1), repeat=k))
        for a, b, v in product(bits, repeat=3):
            e = [abs(x-y) for x, y in zip(a, b, strict=True)]
            for s, t in product((0, 1), repeat=2):
                h = energy(s, t, dot(b, v))
                terms = [e[i]+(s-t)*(a[i]-b[i])*v[i] for i in range(k)]
                terms += [e[i]+e[j]+(a[i]*a[j]-b[i]*b[j])*v[i]*v[j]
                          for i, j in combinations(range(k), 2)]
                assert min(terms+[h]) >= 0
                assert h+sum(terms) == energy(s, t, dot(a, v))+k*sum(e)
                count[6] += 1


def main():
    count = [0]*7
    for r in (2, 3, 4):
        masks = [bits+tuple(1-v for v in bits)+(0,)*r
                 for bits in product((0, 1), repeat=r)]
        check(masks, [1]*len(masks), count)
        check(masks, [1 if j % 2 else 10**16+j for j in range(len(masks))], count)
    three = [tuple(int(i in pair) for i in range(6)) for pair in combinations(range(6), 2)]
    for indices in combinations(range(len(three)), 3):
        check([three[i] for i in indices], [1, 2, 10**15], count)
    replacement(count)
    assert count[5] > 0
    print("rows, dependent supports, stages, terminals, wrong, nonbinary, replacements", *count)


if __name__ == "__main__":
    main()
