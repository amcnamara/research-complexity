"""Numerical stress checks for the row scaling and score estimates.

Run with python3.13 -B and NumPy. No optimization package is needed.
"""
from itertools import product

import numpy as np

DELTA = 1e-3
RNG = np.random.default_rng(20261220)


def leverage(matrix):
    u, s, _ = np.linalg.svd(matrix, full_matrices=False)
    return (u*u) @ (s*s/(1+s*s))


def scale(raw):
    # At a coordinate minimum the odds of row leverage are proportional
    # to the squared row multiplier with all other rows held fixed.
    n = raw.shape[0]
    d = np.minimum(1., 0.01 / np.maximum(1e-30, np.linalg.norm(raw, axis=1)))
    for _ in range(100):
        old = d.copy()
        for i in range(n):
            others = d[:, None] * raw
            others[i] = 0
            odds = raw[i] @ np.linalg.solve(np.eye(n)+others.T@others, raw[i])
            d[i] = min(1., np.sqrt(DELTA/((1-DELTA)*max(1e-30, odds))))
        if np.max(np.abs(old-d)/d) < 1e-11:
            return d
    raise AssertionError("coordinate scaling stalled")


def stress(raw):
    n = raw.shape[0]
    d = scale(raw)
    a = d[:, None] * raw
    lev = leverage(a)
    assert np.max(lev) <= DELTA+1e-10
    assert np.allclose(lev[d < 1], DELTA, rtol=1e-7)
    b = a/np.maximum(1., np.linalg.norm(a, axis=0))
    w = a*d[None, :]
    assert np.max(np.sum(b*b, axis=1)) < 4*DELTA
    assert np.max(np.sum(w*w, axis=1)) <= DELTA/(1-4*DELTA)+1e-10
    assert np.all(leverage(b) <= lev+1e-10)
    assert np.all(leverage(w) <= lev+1e-10)
    keep = RNG.uniform(size=n) < .6
    if keep.any():
        assert np.all(leverage(a[keep]) >= lev[keep]-1e-10)
    for matrix in (b, w):
        k = matrix@matrix.T
        energy = k.diagonal()
        m = (k@k).diagonal()
        assert np.all(energy**2 <= leverage(matrix)*(energy + m)+1e-10)
        bound = 2*energy*(max(energy) + np.max((matrix*matrix).sum(axis=0)))
        assert np.all(m <= bound+1e-10)

    # Test (8) with exact maximum of the original score on the sign cube.
    vals, vecs = np.linalg.eigh(w)
    u = (vecs * np.maximum(0., -vals)) @ vecs.T
    fields = RNG.normal(size=n)
    signs = np.array(list(product((-1., 1.), repeat=n)))
    scores = signs@fields + .5*np.sum((signs@raw)*signs, axis=1)
    for idx in RNG.choice(len(signs), size=8, replace=False):
        x = signs[idx]
        g = d*fields+a@x
        v = x.copy()
        for _ in range(10000):
            gradient = g-u@(v-x)
            gap = np.sum(np.abs(gradient)-v*gradient)
            if gap < 1e-8:
                break
            v = np.clip(v + gradient/max(1e-10, np.max(np.abs(vals))), -1, 1)
        assert gap < 1e-8
        z = -u@(v-x)
        value = np.sum(np.abs(g+z)-x*(g+z)) + .5*(v-x)@u@(v-x)
        assert value <= scores.max()-scores[idx]+1e-7


def star():
    # Many equal leaves send substantial weight to a single hub.
    # These are the exact two nonzero singular directions of a scaled
    # symmetric star. Use one sign per block, leaving mates unused.
    leaves = 2500
    heavy = 1.
    center = np.sqrt(DELTA/(leaves*(1-DELTA)))
    assert np.isclose(leaves*center**2/(1+leaves*center**2), DELTA)
    assert heavy**2/(1+leaves*heavy**2) < DELTA
    assert leaves*heavy**2 > 1
    assert 1/leaves < 4*DELTA
    assert np.isclose(leaves*(heavy*center)**2, DELTA/(1-DELTA))


if __name__ == "__main__":
    graphs = [
        [(i, i+1) for i in range(5)],
        [(0, i+1) for i in range(5)],
        [(i, (i+1) % 6) for i in range(6)],
        [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 2), (4, 5)],
    ]
    for edges in graphs:
        for _ in range(10):
            j = np.zeros((12, 12))
            for src, dst in edges:
                j[2*src:2*src+2, 2*dst:2*dst+2] = (
                    RNG.normal(size=(2, 2)) * 10**RNG.uniform(-5., 5., (2, 2)))
            stress(j+j.T)
    star()
    print("40 scaling tests, 320 score gaps, one clipped hub passed")
