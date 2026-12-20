"""Exact integer tests for the two lists. Every tensor is tiny and fully expanded."""
from itertools import product
from math import prod
from random import Random


def words(n):
    return list(product(range(2), repeat=n))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def add(table, keys):
    return tuple(map(sum, zip(*(table[x] for x in keys))))


def edge(b, u):
    return 2*b+u


def choices(k):
    return list(product(range(4), repeat=k))


def tests(k):
    return product([(x,) for x in range(4)] + [(x, y) for x in range(2) for y in range(2, 4)],
                   repeat=k)


def permute(i, j, s):
    return tuple(edge(b, y if b else x) for b, x, y in zip(s, i, j))


def basis(k, height):
    return {x: tuple(height*int(all(c < 2 for c in x) and x == w or
                               all(c >= 2 for c in x) and tuple(c-2 for c in x) == w)
                     for w in words(k)) for x in choices(k)}


def verify(k, near):
    bits, table = words(k), choices(k)
    n = 2**k
    height = 2**(k*k+2) if near else 1
    target = basis(k, height)
    rng = Random(7131+k)
    bad = [x for x in table if len({a//2 for a in x}) > 1]
    if near:
        # Independent last coordinate, one invalid path and its complement.
        evidence = {bad[0], tuple(a ^ 2 for a in bad[0])}
        coeff = {x: target[x]+(int(x in evidence),) for x in table}
    else:
        # Signed two-complex-coordinate output on all monomials.
        coeff = {x: tuple(rng.randint(-2, 2) for _ in range(4)) for x in table}
    errors = {}
    total, largest = {1: 0, 2: 0}, {1: 0, 2: 0}
    for probe in tests(k):
        # Expand without normalizing. At unit probes divide by 2^pairs.
        tv = add(target, product(*probe))
        v = add(coeff, product(*probe))
        err = dot(v, v)-dot(tv, tv)
        errors[probe] = err
        pairs = sum(len(t) == 2 for t in probe)
        for gamma in [1, 2]:
            cost = abs(err)*gamma**(k-pairs)
            total[gamma] += cost
            largest[gamma] = max(largest[gamma], cost)
        if near:
            assert abs(err)*2**(k*k) <= height**2
    gram_abs, mixed_abs, leak_abs, worst = 0, 0, 0, 0
    for i, j in product(bits, repeat=2):
        j2 = tuple(c+2 for c in j)
        gram = dot(coeff[i], coeff[j2]) - height**2*(i == j)
        # Polarization of the actual error table, separately from coefficient sum.
        mixed = sum(errors[t]*(-1)**sum(len(a) == 1 for a in t)
                    for t in product(*[[(x,), (y,), (x, y)] for x, y in zip(i, j2)]))
        leak = 0
        for s in bits[1:-1]:
            a, b = permute(i, j, s), permute(i, j, tuple(1-x for x in s))
            assert len({x//2 for x in a}) == len({y//2 for y in b}) == 2
            leak += dot(coeff[a], coeff[b])
        assert mixed == 2*gram + leak
        gram_abs += abs(gram)
        mixed_abs += abs(mixed)
        leak_abs += abs(leak)
        worst = max(worst, abs(gram))
    if near:
        assert leak_abs > 0
    for g in [1, 2]:
        assert g**k * max(gram_abs, mixed_abs, leak_abs) <= n*total[g]
        assert 2*worst*g**k <= ((2+g)**k+n-2)*largest[g]
        if not near:
            assert (n-4)*height**2 <= gram_abs
    return len(errors), n*n


def two_products(k):
    # x[0], x[1] are real and imaginary, each in {0,1}.
    mass = 0
    for t in tests(k):
        zs = []
        for b in range(2):
            u, v = 1, 0
            for a in t:
                x, y = int(edge(b, 0) in a), int(edge(b, 1) in a)
                u, v = u*x-v*y, u*y+v*x
            zs.append((u, v))
        surrogate = sum(dot(z, z) for z in zs)
        overlap = prod(sum((x in a and x+2 in a) for x in range(2)) for a in t)
        target = 2*overlap + sum(prod(sum((x//2 == b) for x in a) for a in t)
                                 for b in range(2))
        assert target - surrogate == 2*overlap
        mass += (target-surrogate)*2**sum(len(a) == 1 for a in t)
    assert mass == 2*2**k


if __name__ == "__main__":
    records = [verify(k, near) for k in range(2, 6) for near in (False, True)]
    for k in range(2, 6):
        two_products(k)
    for k in range(3, 65):
        assert 2**k*(4**k+2**k-2) < 2*2**(k*k)
    print("Probe tuples, mixed coefficients:", tuple(map(sum, zip(*records))))
    print("Two normalizations, both-invalid leakage, four matching-order controls, 62 budgets passed")
