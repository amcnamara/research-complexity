"""Finite controls for j20-sensors.md. Run with Python 3.13 and NumPy."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from functools import reduce

import numpy as np


def distance(a, b):
    return np.abs(np.linalg.eigvalsh(a - b)).sum() / 2


def states(i):
    angle = (i+1) * 0.24
    vector = np.array([np.cos(angle), np.sin(angle)])
    a = np.diag([0.92, 0.08])
    b = 0.76 * np.outer(vector, vector) + 0.12 * np.eye(2)
    assert np.linalg.norm(a @ b - b @ a) > 0.01
    return a, b


def quantum(n):
    pairs = [states(i) for i in range(n)]
    ds = [distance(a, b) for a, b in pairs]
    priors = []
    for a, b in pairs:
        _, vecs = np.linalg.eigh(b - a)
        v = vecs[:, -1]
        priors.append([v @ mat @ v for mat in (a, b)])
    sigma = np.zeros((2, 2**n, 2**n))
    checks = 0
    for bits in product(range(2), repeat=n):
        k = sum(bits)
        sigma[k % 2] += reduce(np.kron, [pair[x] for pair, x in zip(pairs, bits)]) / 2**(n-1)
        for j in range(n+1):
            z = np.exp(2j * np.pi * j / (n+1))
            expected = 0j
            for readings in product(range(2), repeat=n):
                probability = prod(p[x] if t else 1-p[x] for p, x, t in zip(priors, bits, readings))
                g = prod(1 + (z-1)*(t-p[0])/d for p, t, d in zip(priors, readings, ds))
                assert abs(g) <= prod(ds)**-2 + 1e-8
                expected += probability*g
                checks += 1
            assert abs(expected-z**k) < 1e-9
    assert abs(distance(*sigma) - prod(ds)) < 1e-10
    return checks


def flagged(n):
    p = F(1, 3)
    switches = list(product((0, 1), repeat=n))
    independent = sum(prod(row) * p**sum(row) * (1-p)**(n-sum(row)) for row in switches)
    assert independent == p**n
    assert p*prod([1]*n) + (1-p)*prod([0]*n) == p
    outputs = [{}, {}]
    for bits in switches:
        record = outputs[sum(bits) % 2]
        for f in (0, 1):
            y = (bits[0] ^ f, *bits[1:])
            record[y] = record.get(y, 0) + 1
    assert outputs[0] == outputs[1]


def columns():
    checked = 0
    for n in (16, 24, 36, 60):
        for a, b in product(range(1, n), repeat=2):
            indices = range(max(0, a+b-n), min(a, b)+1)
            central = [j for j in indices if 12*min(j, a-j, b-j, n-a-b+j) > n]
            if not central:
                continue
            for num, den in [(1, 9), (1, 1), (3, 1), (25, 2)]:
                u = {j: comb(a, j)*comb(n-a, b-j)*num**j*den**(n-j) for j in indices}
                assert all(u[j]**2 >= u[j-1]*u[j+1] for j in indices[1:-1])
                assert abs(sum((-1)**j*u[j] for j in central)) <= 2*max(u[j] for j in central)
                checked += 1
    return checked


if __name__ == "__main__":
    total = sum(quantum(n) for n in range(1, 6))
    for size in range(1, 11):
        flagged(size)
    print(f"{total} quantum summands, 10 flag sizes, {columns()} exact columns")
