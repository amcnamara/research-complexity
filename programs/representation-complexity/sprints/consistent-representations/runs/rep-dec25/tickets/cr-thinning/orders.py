"""Finite controls for erasure scores, adaptive tests and product projections."""
from fractions import Fraction as F
from itertools import product
from math import prod, sqrt
import numpy as np


def policy(r, n=5):
    # Clean pair probabilities for 00,01,10,11 are 1/8,3/8,3/8,1/8.
    # Only visible ones count as hits. Under Q each side has memory.
    a, z, u, v = F(1, 2), F(1, 8), F(7, 8), F(5, 32)
    assert z < v < u**3*a**2
    low_cut = u*a*r
    high_cut = low_cut**2
    d = F(1, 20)
    target_tilt = component_low = component_high = F(0)
    mass_p = mass_q = missed = alarm = F(0)
    histories = set()
    for pairs in product(range(4), repeat=n):
        wp = wq = pdown = qup = qdown = F(1)
        last_i = last_j = 0
        low = high = hits = simultaneous = 0
        marks = []
        for t, word in enumerate(pairs):
            # No access to the current outcome until the mark is known.
            left = r*(F(1, 5) if (last_i+t) % 3 == 1 else F(3, 4))
            right = r*(F(1, 6) if (last_j+t) % 3 == 2 else F(2, 3))
            mark = 0 if left <= low_cut else 1 if right <= low_cut else 2
            marks.append(mark)
            i, j = divmod(word, 2)
            wp *= (1-r+z*r*r, a*r-z*r*r, a*r-z*r*r, z*r*r)[word]
            wq *= (left if i else 1-left)*(right if j else 1-right)
            simultaneous += i*j
            if mark < 2:
                low += 1
                y = (i, j)[mark]
                hits += y
                pdown *= (1-d*y)/(1-d*a*r)
                qup *= (1+d*y)/(1+d*low_cut)
            else:
                high += 1
                qdown *= (1-d*i*j)/(1-d*high_cut)
            last_i, last_j = i, j
        histories.add(tuple(marks))
        mass_p += wp
        mass_q += wq
        target_tilt += wp*pdown
        component_low += wq*qup
        component_high += wq*qdown
        if simultaneous <= v*n*r*r and low < (1-u)*n:
            assert simultaneous < high*high_cut
        if low >= (1-u)*n and hits < (1+u)*low*a*r/2:
            alarm += wp
        elif simultaneous <= v*n*r*r:
            missed += wq
    assert len(histories) > 1
    assert mass_p == mass_q == target_tilt == 1
    assert component_low <= 1 and component_high <= 1
    assert 0 < alarm < 1 and 0 < missed < 1
    return len(histories)


def erasure(data, r):
    n = len(data)
    law = {}
    for visible in product((0, 1), repeat=n):
        obs = tuple(x if keep else 2 for x, keep in zip(data, visible))
        law[obs] = r**sum(visible)*(1-r)**(n-sum(visible))
    return law


def check_chi(r):
    inputs = {(1, 0, 0, 1): F(1, 7), (0, 0, 0, 0): F(4, 7), (1, 1, 1, 0): F(2, 7)}
    rows = {x: erasure(x, r) for x in inputs}
    true = {obs: sum(w*rows[x].get(obs, 0) for x, w in inputs.items())
            for obs in product(range(3), repeat=4)}
    mask_sum = F(0)
    for mask in product((0, 1), repeat=4):
        supported = {tuple(bit for bit, keep in zip(x, mask) if keep) for x in inputs}
        mask_sum += r**sum(mask)*(1-r)**(4-sum(mask))*len(supported)
    for m in (1, 2, 3):
        total = F(0)
        for draws in product(inputs, repeat=m):
            q = {y: sum(rows[x].get(y, F(0)) for x in draws)/m for y in true}
            chi = sum((q[y]-p)**2/p for y, p in true.items() if p)
            total += chi*prod(inputs[x] for x in draws)
        assert total == (mask_sum-1)/m <= ((1+r)**4-1)/m


def basis(r, pairs=4):
    # Independent pairs conditional on alignment, with one omitted site
    # sufficient to split past and future. Work on complete ternary words.
    clean = np.array([[.125, .375], [.375, .125]])
    K = np.array([[r, 0., 1-r], [0., r, 1-r]])
    observed = K.T @ clean @ K
    s = np.linalg.svd(np.sqrt(observed), compute_uv=False)
    assert 1-s[0]**2 >= (r*(.25-.125)/2)**2 - 1e-14
    n = 2*pairs
    root = np.sqrt(observed).ravel()
    for _ in range(pairs-1):
        root = np.kron(root, np.sqrt(observed).ravel())
    v = np.sqrt(observed.sum(axis=0))
    e = np.array([1., -1., 0.])/sqrt(2)
    transform = np.stack([v, e, np.cross(v, e)])
    assert np.allclose(transform @ transform.T, np.eye(3))
    coeff = root.reshape([3]*n)
    for _ in range(n):
        coeff = np.tensordot(coeff, transform.T, axes=([0], [0]))
    order = np.sum(np.indices(coeff.shape) != 0, axis=0)
    energy = np.sum(order*coeff**2)
    assert energy <= 4*n*r*r + 1e-13
    assert abs(np.sum(coeff**2)-1) < 1e-12
    for k in range(n):
        trunc = np.where(order <= k, coeff, 0.)
        for _ in range(n):
            trunc = np.tensordot(trunc, transform, axes=([0], [0]))
        assert np.linalg.norm(trunc.ravel()-root)**2 <= energy/(k+1)+1e-12
    return energy


if __name__ == "__main__":
    for r in (F(1, 32), F(1, 4), F(3, 4), F(1)):
        check_chi(r)
        print(r, "adaptive paths", policy(r), "mean basis order", basis(float(r)))
    print("4096 indicator histories, 12 exact empirical mixtures, 32 truncations")
