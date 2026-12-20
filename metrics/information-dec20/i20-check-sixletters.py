"""Exact count tests and an adverse multiplicity check for signed lines."""
from collections import Counter
from itertools import product
from math import log2

import numpy as np


def tilt():
    # RM(2,4). Zeta transform gives the supported-word count for every subset.
    words = [0]
    for mask in range(16):
        if mask.bit_count() <= 2:
            mon = sum(1 << x for x in range(16) if (x & mask) == mask)
            words += [w ^ mon for w in words]
    assert len(set(words)) == 2048
    setwords = set(words)
    n = [int(j in setwords) for j in range(65536)]
    for bit in range(16):
        b = 1 << bit
        for j in range(65536):
            if j & b:
                n[j] += n[j ^ b]
    D = [x.bit_length()-1 for x in n]
    assert all(1 << k == x for k, x in zip(D, n))
    for bit in range(16):
        assert all(v <= n[j | (1 << bit)] <= 2*v for j, v in enumerate(n))
    denom = total = upper = 0
    for j, v in enumerate(n):
        w = j.bit_count()
        count = v * 3**(16-w)
        denom += count
        total += count * D[j]
        upper += D[j] * 2**w * 3**(16-w)
    assert denom == sum(4**(16-w.bit_count()) for w in words)
    assert total * 5**16 <= upper * denom
    assert log2(denom/4**16) <= total/denom
    # Enumerate every coset with integer weight 4^(16-w).
    assigned = set()
    cnt = 0
    for j in range(65536):
        if j not in assigned:
            coset = [j ^ w for w in words]
            assigned.update(coset)
            assert sum(4**(16-w.bit_count()) for w in coset) <= denom
            cnt += 1
    assert cnt == 32
    print("cosets, log moment, tilted dimension, upper", cnt,
          log2(denom/4**16), total/denom, upper/5**16)


def collisions():
    # Use the full two-slope frame. Integrate y analytically conditional on x
    # before evaluating the remaining real exponential on the x marginal.
    bits = list(product((0, 1), repeat=2))
    B = np.array([[(-1)**(h*u) * int(v == ((a*u) ^ b)) for u, v in bits]
                  for a, b, h in product((0, 1), repeat=3)])
    assert np.array_equal(B.T @ B, 4*np.eye(4))
    X = np.array(list(product((-1, 1), repeat=8)))
    sums = X @ B
    counts = Counter(map(tuple, sums))
    mass = np.zeros((2, len(X)))
    for s, multiplicity in counts.items():
        assert not np.any((s-sums) % 2)
        z = (s-sums)//2
        h = X+z @ B.T
        factors = 2*(1 + 2.0**h + 2.0**(-h))/7
        g = np.prod(factors, axis=1) * np.exp(-4*np.sum(z*z, axis=1))
        mass[0] += g
        mass[1] += multiplicity*g
    averages = mass.mean(axis=1)
    tv = np.abs(mass/averages[:, None]-1).mean(axis=1)/2
    assert tv[0] < averages[0]-1 < tv[1]
    print("distinct, max fiber, excess", len(counts), max(counts.values()), averages[0]-1)
    print("sign TV distinct and repeated", *tv)


if __name__ == "__main__":
    tilt()
    collisions()
