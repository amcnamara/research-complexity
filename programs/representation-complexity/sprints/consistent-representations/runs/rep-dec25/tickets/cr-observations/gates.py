"""Exercise the programmed slots and compare with explicit path sums.

Python 3.13 + NumPy.  All algebra is integer.  A rotation has denominator
16.  A slot result is stored with that denominator suppressed.
"""

from collections import deque
from itertools import product
from math import prod
from random import Random

import numpy as np

D, BITS = 72, 4
DEN = 2**BITS
RNG = Random(6817)


def slot(numerators):
    """Run the primitive operations in parallel on all 72 input basis vectors."""
    assert numerators.shape == (2*D, D)
    a = np.clip(numerators, 1-DEN, DEN-1)
    # Initial Clear. Units of 1/(4*DEN) let every Half and quarter be exact.
    identity = 4*DEN * np.eye(D, dtype=np.int64)
    x = deque(identity)
    y = deque(np.zeros_like(a))
    frames = 1
    for digit in range(BITS):
        for row in y:
            assert not (row % 2).any()
            row //= 2
        frames += 1
        for row in a.tolist():
            for entry in row:
                step = x[0] // 4
                on = (abs(entry) >> digit) & 1
                # A zero digit is an Add followed by a Subtract.
                y[0] += -step if on and entry < 0 else step
                y[0] += step if on and entry > 0 else -step
                x.rotate(-1)
                frames += 3
            y.rotate(-1)
            frames += 1
        assert np.array_equal(np.stack(x), identity)
    frames += 1   # Read
    assert frames == 2 + BITS*(1+2*D*(3*D+1))
    assert np.array_equal(np.stack(y), 4*a)
    return np.stack(y).reshape(2, D, D) // 4


def rotation():
    # Two reflections. The omitted axes differ, so all entries have
    # magnitude strictly less than one for the selected samples.
    axes = RNG.sample(range(9), 2)
    a = np.eye(9, dtype=np.int64)
    for axis in axes:
        v = [RNG.choice((-1, 1)) if i != axis else 0 for i in range(9)]
        a = a @ (4*np.eye(9, dtype=np.int64) - np.outer(v, v))
    assert np.array_equal(a.T @ a, DEN**2 * np.eye(9, dtype=np.int64))
    assert np.abs(a).max() < DEN
    return a


def layer(T):
    G = rotation()
    gs = [rotation() for _ in range(T+1)]
    raw = np.zeros((2*D, D), dtype=np.int64)
    for m in range(8):
        raw[9*m:9*(m+1), m//4] = G[:, 1+m]
    state, discard = slot(raw)
    assert not discard.any()
    for g in reversed(gs[1:]):
        raw.fill(0)
        raw[:D] = np.kron(np.eye(8, dtype=np.int64), g.T)
        bank, discard = slot(raw)
        assert not discard.any()
        state = bank @ state
    raw.fill(0)
    for m in range(8):
        raw[(m % 2)*D + (m//2)%2, 9*m:9*(m+1)] = gs[0][:, 0]
    banks = slot(raw) @ state
    assert not banks[:, 2:, :].any() and not banks[:, :, 2:].any()
    # Independently multiply rotations in equation (6), in column convention.
    z = gs[0][:, 0]
    for g in gs[1:]:
        z = g @ z
    z = G.T @ z
    expected = z[1:].reshape(2, 2, 2)   # incoming, outgoing, flag
    assert np.array_equal(banks[:, :2, :2].transpose(2, 1, 0), expected)
    return [m[:2, :2].astype(object) for m in banks], expected.tolist()


def experiment(k, T):
    # Reset and trace after the last Test, with all common scales suppressed.
    density = np.array([[1, 0], [0, 0]], dtype=object)
    layers = []
    for _ in range(k):
        banks, expected = layer(T)
        density = sum(m @ density @ m.T for m in banks)
        layers.append(expected)
    paths = [(0, *p, 0) for p in product(range(2), repeat=k-1)]
    amplitudes = []
    for word in product(range(2), repeat=k):
        amplitudes.append(sum(prod(layers[a][p[a]][p[a+1]][w]
                                   for a, w in enumerate(word)) for p in paths))
    weight = sum(x*x for x in amplitudes)
    assert 0 < weight == density[0, 0] <= DEN**(2*k*(T+2))
    # Changing the Read operation to a coherent sum would change this answer.
    assert sum(amplitudes)**2 != weight
    print(f"{k=} {T=} slots={k*(T+2)} flags={len(amplitudes)} exact numerator={weight}")


if __name__ == "__main__":
    # Dense signs, zeros and saturated endpoints in the same scan.
    probe = np.array([RNG.randrange(-DEN, DEN+1) for _ in range(2*D*D)],
                     dtype=np.int64).reshape(2*D, D)
    assert set(probe.flat) == set(range(-DEN, DEN+1))
    slot(probe)
    assert 13*2*(3*D)*4*(3*D) < 2**24  # spare Choi mass in each shell
    for params in ((2, 1), (3, 2), (4, 3)):
        experiment(*params)
    print("All 39 scans passed at D=72, including clipping and zero second banks before each final Read.")
