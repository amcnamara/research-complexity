"""Small, explicit controls for segments.md (Python 3.13, NumPy)."""
from itertools import product
from math import ceil, exp, log, pi, sqrt

import numpy as np


def superop(k):
    return np.kron(k, k.conjugate())


def choi(t):
    return t.reshape((2,)*4).transpose(0, 2, 1, 3).reshape(4, 4)


def root_poly(a, b, u):
    """Use the proof's elementary degree, with Horner evaluation."""
    upper = 1.5**b
    degree = ceil(3**b * (log(3/u) + 1.5*b*log(3)))
    coef = [1.]
    for j in range(1, degree+1):
        coef.append(coef[-1]*(j-1.5)/j)
    eye = np.eye(a.shape[0])
    y = eye-a/upper
    p = coef[-1]*eye
    for c in reversed(coef[:-1]):
        p = p @ y + c*eye
    return p*sqrt(upper)


def matrix_test():
    # A mixture of a phase gate with reset to a mixed state.
    unitary = np.diag([1., 1j])
    identity = np.eye(2)
    dep = np.outer(identity.ravel()/2, identity.ravel())
    letters = [superop(unitary)*.2]
    for i, j in product(range(2), repeat=2):
        k = np.zeros((2, 2))
        k[i, j] = 1.
        letters.append(.4*superop(k))
    t = sum(letters)
    assert np.allclose(t, .2*superop(unitary)+.8*dep)
    assert np.linalg.eigvalsh(1.5*choi(dep)-choi(t)).min() < 0  # g=1 fails
    u = 1e-5
    support = set()
    count = zeros = 0
    powers = [np.linalg.matrix_power(t, g) for g in range(9)]
    for k, l in product(letters, repeat=2):
        for g, h in product([0, 1, 2, 3, 8], repeat=2):
            j = choi(l @ powers[h] @ k @ powers[g])
            ref = choi(l @ (dep if h >= 2 else powers[h])
                       @ k @ (dep if g >= 2 else powers[g]))
            vals, vec = np.linalg.eigh(ref)
            basis = vec[:, vals > 1e-10]
            vals = vals[vals > 1e-10]
            support.add(len(vals))
            if not len(vals):
                zeros += 1
                assert np.linalg.norm(j) < 1e-12
                continue
            w = basis/np.sqrt(vals)
            a = w.conj().T @ j @ w
            ev = np.linalg.eigvalsh(a)
            assert ev.min() >= .25-1e-12 and ev.max() <= 2.25+1e-12
            f = (basis*np.sqrt(vals)) @ root_poly(a, 2, u)
            approx = sum(superop(v.reshape(2, 2)) for v in f.T)
            assert np.linalg.eigvalsh(choi(approx)-(1-u)*j).min() >= -1e-12
            assert np.linalg.eigvalsh((1+u)*j-choi(approx)).min() >= -1e-12
            count += 1
    return count, zeros, sorted(support)


def generators(n):
    out = []
    for j in range(n):
        g = np.zeros((2**n, 2**n), dtype=np.int64)
        for i in range(2**n):
            g[i ^ (1 << j), i] = (-1)**((i % (1 << j)).bit_count())
        out.append(g)
    return np.stack(out)


def norm_test():
    checked = 0
    for n in range(1, 7):
        gs = generators(n)
        eye = np.eye(2**n, dtype=np.int64)
        for i, j in product(range(n), repeat=2):
            a = gs[i].T @ gs[j]
            assert np.array_equal(a+a.T, 2*int(i == j)*eye)
            checked += 1
        x = eye[0]
        p = 1
        for t in range(8):
            v = (np.arange(n)+t) % 4 - 2
            v[0] = 1
            x = np.einsum("j,jik,k->i", v, gs, x)
            p *= int(v @ v)
            assert p == int(x @ x)
    return checked


def direct(mask, gap):
    clusters = []
    last = -len(mask)-1
    for k, z in enumerate(mask):
        if z:
            if k-last > gap:
                clusters.append([])
            clusters[-1].append((k-last-1 if clusters[-1] else 0, z))
            last = k
    return clusters


def parse(mask, gap, cap):
    # All count branches at once. A completed branch must wait for a gap.
    paths = [(gap, 0, [])]
    for z in mask:
        after = []
        for g, left, old in paths:
            if z == 0:
                after.append((min(gap, g+1), left, old))
            elif g == gap and left == 0:
                after.extend((0, k-1, old+[(0, z)]) for k in range(1, cap+1))
            elif g < gap and left > 0:
                after.append((0, left-1, old+[(g, z)]))
        paths = after
    return [p for _, k, p in paths if k == 0]


def parse_test():
    count = 0
    for mask in product(range(3), repeat=7):
        for gap, cap in product([1, 2, 4], [1, 3, 5]):
            c = direct(mask, gap)
            expected = [sum(c, [])] if all(len(z) <= cap for z in c) else []
            assert parse(mask, gap, cap) == expected
            count += 1
    return count


def direction_test():
    # Every word has the same terminal direction. A single common draw
    # has maximal norm fluctuation. K cells give exactly the stated variance.
    rng = np.random.default_rng(11473)
    for m, k in product([1, 4], [1, 4, 16]):
        y = np.square(rng.normal(size=(12000, k, m))).mean(axis=2)
        z = y.mean(axis=1)
        assert abs(np.var(z)*m*k - 2) < .22
        if m == 1:
            assert abs(np.mean(abs(y-1))*.5-sqrt(2/(pi*exp(1)))) < .015
        norm_tv = np.mean(abs(y/z[:, None]-1), axis=1)*.5
        assert np.all(norm_tv <= np.mean(abs(y-1), axis=1)*.5+abs(z-1)*.5+1e-12)
    return 6*12000


if __name__ == "__main__":
    print("nonzero, zero, support dimensions", matrix_test())
    print("generator comparisons", norm_test())
    print("counts and gaps", parse_test())
    print("direction trials", direction_test())
