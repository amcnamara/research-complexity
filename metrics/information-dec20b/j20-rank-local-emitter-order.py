"""Finite controls for order freedom and incomplete flag records. Python 3.13, NumPy."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
import numpy as np


def exact_flags():
    # Modes 0,1,2. Bit masks with 1 for a Z setting. X signs are marginalized
    # only under the classical target, where they are independent fair signs.
    slots = 8
    count = good = 0
    for i, j in combinations(range(slots), 2):
        occupied = (1 << i) | (1 << j)
        revealed = 0
        for settings in range(1 << (slots+2)):
            count += 1
            z_ones = (settings >> 2) & occupied
            if settings & 3 == 3 and z_ones.bit_count() == 2:
                assert z_ones == occupied
                revealed += 1
                good += int(i < 4 <= j)
        assert F(revealed, 1 << (slots+2)) == F(1, 16)
    assert F(good, 3*count) == F(4*4, 3*16*comb(8, 2)) >= F(1, 192)
    hits = [int(mode == 1 and settings == 15)
            for mode, settings in product(range(3), range(16))]
    assert F(sum(hits), len(hits)) == F(1, 48)
    for m in range(1, 129):
        # Convolve the hit distribution independently of the formula in (6).
        if m == 1:
            freq = [1]
        nxt = [0]*(m+1)
        for k, v in enumerate(freq):
            for hit in hits:
                nxt[k+hit] += v
        freq = nxt
        assert sum(freq) == 48**m
        assert sum(F(v, 2**k) for k, v in enumerate(freq))/48**m == F(95, 96)**m
    assert 2*F(95, 96)**128 < 1
    print("occupation settings", count, "crossing convolutions", m)


def mask_counts():
    # Exhaust all labelled endpoint settings up to six common edges.
    for b in range(1, 7):
        freq = [0]*(b+1)
        for setting in product(range(4), repeat=b):
            freq[setting.count(3)] += 1
        assert sum(F(v, 2**k) for k, v in enumerate(freq))/4**b == F(7, 8)**b
    print("edge settings", sum(4**i for i in range(1, 7)))


def conditioned_cut():
    # Left and right each have six data bits and a private qubit. The left
    # also has one earlier data outcome and one flag. The right has a flag.
    # Generate a coherent vector of rank two at this cut, then contract bras
    # for all choices and signs of those three measured qubits.
    rng = np.random.default_rng(31992)
    z = np.eye(2)
    x = np.array([[1, 1], [1, -1]])/np.sqrt(2)
    bras = np.vstack((z, x))

    def complex_array(shape):
        return rng.normal(size=shape) + 1j*rng.normal(size=shape)

    left = complex_array((2, 2, 64, 2, 2))
    right = complex_array((2, 64, 2, 2))
    # Marginalizing unmeasured data on each side groups their labels by the
    # retained subset.
    group = []
    for mask in range(64):
        keys = [k & mask for k in range(64)]
        _, indices = np.unique(keys, return_inverse=True)
        group.append((indices[:, None] * (1 << mask.bit_count()) + indices[None, :]).ravel())

    tests = 0
    for h, f, g in product(bras, repeat=3):
        u = np.einsum("a,b,abijk->ijk", h, f, left).reshape(128, 2)
        v = np.einsum("a,aijk->ijk", g, right).reshape(128, 2)
        psi = u @ v.T
        psi /= np.linalg.norm(psi)
        assert np.linalg.norm(psi - np.linalg.qr(u)[0] @
                              (np.linalg.qr(u)[0].conj().T @ psi)) < 1e-12
        full = (abs(psi)**2).reshape(64, 2, 64, 2).sum(axis=(1, 3))
        avg = 0.
        for mask, keys in enumerate(group):
            count = 1 << mask.bit_count()
            q = np.bincount(keys, weights=full.ravel()).reshape(count, count)
            assert abs(q.sum()-1) < 1e-12
            affinity = np.sqrt(q.diagonal()/count).sum()
            assert affinity**2 <= 2/count + 1e-12
            avg += affinity * 3**(6-mask.bit_count())/4**6
            tests += 1
        assert avg**2 <= 2*(7/8)**6 + 1e-12
    print("coherent history bras", len(bras)**3, "retained subsets", tests)


def tilted_flags():
    # A rival may tilt the flag distribution to saturate Cauchy-Schwarz.
    # Include flags on which just one law has support.
    p = [F(1, 12), F(11, 12), F(0)]
    b = [F(1, 2), F(1), F(1)]
    cap = sum(x*y*y for x, y in zip(p, b))
    q = [x*y*y/cap for x, y in zip(p, b)]
    assert sum(q) == 1 and q != p
    for j, other in enumerate([q, [0, 1, 0], [1, 0, 0], [0, 0, 1]]):
        actual = sum(np.sqrt(float(x*y))*float(a) for x, y, a in zip(p, other, b))**2
        assert actual <= float(cap)+1e-12
        assert (abs(actual-float(cap)) < 1e-12) == (j == 0)
    print("flag tilts", 4)


if __name__ == "__main__":
    exact_flags()
    mask_counts()
    conditioned_cut()
    tilted_flags()
