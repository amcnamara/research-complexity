"""Independent state-enumeration check of cut Grams and signed recursion."""
from fractions import Fraction as R
from itertools import combinations, product
from math import comb, sqrt

import numpy as np

states = [(0, 0)] + list(product(range(1, 5), (-1, 1)))
letters = [1, 2, 3, *combinations((1, 2, 3), 2), "stop"]


def matrices(p):
    mat = {x: np.zeros((9, 9)) for x in letters}
    for i in (1, 2, 3):
        mat[i][0, 0] = 1/3
    for s, (i, z) in enumerate(states[1:], start=1):
        if i == 4:
            mat["stop"][s, s] = 1
            continue
        mat[i][s, s] = 1-p
        for j in (1, 2, 3):
            if i != j:
                edge = tuple(sorted((i, j)))
                mat[edge][s, states.index((4, z if i < j else -z))] = p/2
    assert np.allclose(sum(mat.values()).sum(1), 1)
    return mat


def gram(p, n=12, delta=.001):
    mats = matrices(p)
    c = 1-p
    prior = np.array([.25]+[.125]*6+[0.]*2)
    T = np.array([[(1+z*y*delta)/2 for y in (-1, 1)] for _, z in states])
    mode = np.array([0.]+[-1., 1.]*3+[0.]*2)/sqrt(6)
    total = 0
    for m in range(1, 7):
        T = np.hstack([M@T for M in mats.values()])
        T = T[:, T.sum(0) > 0]
        k = n-m
        pi = prior@np.linalg.matrix_power(sum(mats.values()), k)
        normalized = np.sqrt(pi)[:, None]*T/np.sqrt(pi@T)
        lam, U = np.linalg.eigh(normalized@normalized.T)
        a = c**k/4
        f = a*c**m/(a*c**m+.25*3**-m)
        expected = delta**2*(c-c**m+c**m*f)
        assert abs(lam[0]-expected) < 1e-12
        assert abs(lam[1]-expected-.75*p*delta**2) < 1e-12
        assert lam[0] > 0 and abs(mode@U[:, 0]) > .999999
        total += T.shape[1]
    return total


def signed(n=5, p=1/64, delta=.125):
    mats = matrices(p)
    mode = np.array([0.]+[-1., 1.]*3+[0.]*2)/sqrt(6)
    proj = np.eye(9)-np.outer(mode, mode)
    prior = np.array([.25]+[.125]*6+[0.]*2)
    y = np.array([(1+z*delta)/2 for _, z in states])
    T = S = y[:, None]
    for _ in range(n):
        T = np.hstack([M@T for M in mats.values()])
        S = np.hstack([proj@M@S for M in mats.values()])
    assert np.max(abs(prior@(T-S))) < 1e-12
    checked = 0
    for w in product(range(3), repeat=n):
        if len(set(w)) == 1:
            continue
        idx = sum(a*7**(n-1-k) for k, a in enumerate(w))
        active = np.maximum(0, prior*S[:, idx])[1:].sum()
        neutral = prior[0]*S[0, idx]
        equals = sum(a == b for a, b in zip(w, w[1:]))
        assert abs(active/neutral-2*delta*(1-p)**n*2**equals) < 1e-12
        checked += 1
    return S.shape[1], checked


def lower(n):
    c = R(63, 64)
    good = sum(comb(n-1, k)*2**(n-1-k) for k in range(n//4, n-1))
    ratio = R(2)**(1+n//4-n//6)*c**n
    assert ratio >= R(2)**(1+n//48)
    return good*ratio/(1+ratio)/3**(n-1)/4


if __name__ == "__main__":
    print("Gram suffix cells per schedule", gram(1/64), gram(1/(64*12)))
    print("signed strings, mixed digit cases", signed())
    for n in (48, 96, 192, 384, 768):
        print("TV lower", n, float(lower(n)))
