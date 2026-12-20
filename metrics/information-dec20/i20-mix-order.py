"""Finite stress checks for the product lemma in i20-mix-order.md.

Two blocks, overlapping binary witnesses, zero mass off the witnesses,
and arbitrary factors seeing all visible cells outside one common color.
Run with python3.13 -B. Only the standard library is required.
"""
from cmath import exp as cexp, sinh as csinh
from itertools import product
from math import cos, cosh, exp, fsum, log, sinh, sqrt
from random import Random


def normalize(raw):
    total = fsum(raw.values())
    return {x: a / total for x, a in raw.items()}


def sample(d, rng):
    # Witnesses (0,1) and (1,2) in color zero. Split their common mass
    # equally, then allocate the largest permitted amount on each face.
    words = list(product(range(4), *([range(2)] * (d - 1))))
    p = normalize({x: rng.uniform(0.4, 2) if x[0] != 3 or sum(x) % 2 else 0
                   for x in words})
    witnesses = []
    for start in (0, 1):
        face = [x for x in words if start <= x[0] <= start + 1]
        s = min(p[x] / (2 if x[0] == 1 else 1) for x in face)
        delta = abs(fsum((-1)**(sum(x) - start) * log(p[x]) for x in face))
        witnesses.append((s, delta))
    for x in words:
        assert sum(s for j, (s, _) in enumerate(witnesses)
                   if j <= x[0] <= j + 1) <= p[x] + 1e-15
    return p, witnesses


def missing_color(law, d, rng, with_zeros=False):
    potentials = {}
    raw = {}
    for x, y in law:
        energy = 0
        for j in range(d):
            key = j, x[:j] + x[j+1:], y[:j] + y[j+1:]
            if key not in potentials:
                potentials[key] = rng.uniform(-3, 3)
            energy += potentials[key]
        raw[x, y] = 0 if with_zeros and x[0] == y[0] else exp(energy)
    return normalize(raw)


def trial(d, rng):
    left, w1 = sample(d, rng)
    right, w2 = sample(d, rng)
    p = {(x, y): a*b for x, a in left.items() for y, b in right.items()}
    q = missing_color(p, d, rng)
    r = missing_color(p, d, rng, with_zeros=True)
    witnesses = w1 + w2
    count = 2**d
    k = fsum(s * (1 - 1/cosh(delta/2)) for s, delta in witnesses) / (2*count)
    active = [(a, log(q[x]/a)) for x, a in p.items() if a]

    def test(z):
        a = sum(m * cexp(z * t) for m, t in active)
        h = sum(s/count * (1-z - csinh((1-z)*delta)/sinh(delta))
                for s, delta in witnesses if delta)
        assert abs(a * cexp(h)) <= 1 + 1e-11
        if z.real == 0:
            l = sum(s/count * (1 - cos(z.imag*delta)) for s, delta in witnesses)
            assert abs(h.real-l) < 1e-11
        if z == .5:
            assert abs(h-k) < 1e-11

    for re in (0, .25, .5, .875, 1):
        for im in (-5, -.7, 0, .01, 2.3):
            test(complex(re, im))
    for u in (q, r):
        assert fsum(sqrt(a*u[x]) for x, a in p.items()) <= exp(-k) + 1e-11
    weight = .27
    mix = {x: weight*q[x] + (1-weight)*r[x] for x in p}
    overlap = fsum(min(a, mix[x]) for x, a in p.items())
    affinity = fsum(sqrt(a*mix[x]) for x, a in p.items())
    assert overlap <= affinity + 1e-11
    assert affinity <= (sqrt(weight)+sqrt(1-weight))*exp(-k) + 1e-11


if __name__ == "__main__":
    random = Random(2312)
    for order in range(2, 7):
        for _ in range(4):
            trial(order, random)
    print("20 products, 500 strip evaluations, 40 component and 20 mixture checks passed")
