"""Visible gaps with an alternating phase and a persistent hidden bit."""
from collections import defaultdict
from itertools import product
from math import sqrt

import numpy as np


def operators(r):
    # H flips with probability 1/5, the independent phase flips surely.
    t = np.kron([[0., 1.], [1., 0.]], [[.8, .2], [.2, .8]])
    p = np.array([.05, .30, .60, .95])
    return np.array([r*(1-p), r*p, np.full(4, 1-r)])[:, :, None]*t


def tables(n, r, m, counter):
    A = operators(r)
    start = np.full(4, .25)
    vertices = np.kron(np.eye(2), [[.75, .25], [.25, .75]])
    assert np.allclose(start @ A.sum(axis=0), start)
    powers = [np.eye(4)[None, :, :]]
    for _ in range(n):
        powers.append((powers[-1][:, None] @ A).reshape(-1, 4, 4))
    prob = (start @ powers[-1]).sum(axis=1)
    assert abs(prob.sum()-1) < 1e-12
    root = np.sqrt(prob)
    left_spaces = []
    budget = 0.
    for t in range(1, n):
        panel = prob.reshape(3**t, -1)
        approx = np.zeros_like(panel)
        groups = defaultdict(list)
        omitted = 0.
        for idx, row in enumerate(product(range(3), repeat=t)):
            end = t - t % 2
            stop = end
            while stop and row[stop-2:stop] != (2, 2):
                stop -= 2
            if end - stop >= 2*m:
                omitted += panel[idx].sum()
            else:
                groups[row[stop:]].append(idx)
        tail = (1-(1-r)**2)**m if t//2 >= m else 0.
        assert abs(omitted-tail) < 1e-11
        assert len(groups) <= sum(3**(2*j+t%2) for j in range(m))
        for word, ids in groups.items():
            z = 0
            for i in word:
                z = 3*z+i
            block = panel[ids]
            old = start @ powers[t-len(word)][np.array(ids)//(3**len(word))]
            # Posterior mixture weights times row mass, allowing zero rows.
            coefficients = np.linalg.solve(vertices.T, old.T).T
            assert coefficients.min() >= -1e-12
            future = (vertices @ powers[len(word)][z]) @ powers[n-t].sum(axis=2).T
            assert np.allclose(block, coefficients @ future, atol=1e-13, rtol=1e-11)
            # Use an SVD here to check assembly independently of the
            # polynomial approximants used in the proof.
            U, s, V = np.linalg.svd(np.sqrt(block), full_matrices=False)
            use = s*s > 1e-8*block.sum()/len(s)
            approx[ids] = (U[:, use]*s[use]) @ V[use]
            counter["groups"] += 1
        U, s, _ = np.linalg.svd(approx, full_matrices=False)
        left_spaces.append(U[:, s > 1e-12])
        budget += tail + 1e-8
        assert np.linalg.norm(approx-np.sqrt(panel))**2 <= tail+1.0001e-8
        counter["cuts"] += 1

    # One nested series of left spaces, then a single global normalization.
    basis = np.eye(1)
    for V in left_spaces:
        parent = np.kron(basis, np.eye(3))
        U, s, _ = np.linalg.svd(parent.T @ V, full_matrices=False)
        basis = parent @ U[:, s > 1e-12]
        assert basis.shape[1] <= V.shape[1]
    f = (basis @ (basis.T @ root.reshape(-1, 3))).ravel()
    error = np.linalg.norm(f-root)**2
    assert error <= budget+1e-10
    assert np.allclose(error, 1-f@f)
    if f@f > 0:
        tv = np.abs(prob - f*f/(f@f)).sum()/2
        assert tv <= sqrt(error)+1e-10
    counter["laws"] += 1


def adverse():
    # At fixed survival s, a fair permanent bit has either all zeros or
    # all ones at visible positions. Resetting it across an erased block
    # would lose mass whenever both endpoints are visible.
    s = .5
    for g in (1, 2, 10, 100):
        both = s**2*(1-s)**g
        actual = np.array([[.5, 0.], [0., .5]])*both
        reset = np.full((2, 2), .25)*both
        assert np.abs(actual-reset).sum()/2 == both/2
    # Selecting m consecutive occupied blocks with an arbitrary start
    # rather than at one fixed cut can greatly increase the failure cost.
    n, p, m = 12, .25, 2
    bad = sum(p**sum(x)*(1-p)**(n-sum(x)) for x in product((0, 1), repeat=n)
              if any(all(x[j:j+m]) for j in range(n-m+1)))
    assert p**m < bad <= (n-m+1)*p**m
    print("fixed endpoint risk", p**m, "any endpoint risk", bad)


if __name__ == "__main__":
    counter = defaultdict(int)
    for r in (0., .01, .2, .7, 1.):
        for m in (1, 2, 3):
            for n in (5, 6, 7, 8):
                tables(n, r, m, counter)
    print(dict(counter))
    adverse()
