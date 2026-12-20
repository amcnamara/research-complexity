"""Finite checks of the linear rotation law and posterior identities."""
from itertools import product
from math import pi
import numpy as np

rng = np.random.default_rng(20261220)
n = 3
eye = np.eye(n)


def plane(i, j, angle):
    r = eye.copy()
    c, s = np.cos(angle), np.sin(angle)
    r[i, i] = r[j, j] = c
    r[j, i], r[i, j] = s, -s
    return r


def digit_rotations():
    digits = []
    params = [(1, 2, 0, 2*pi), (0, 1, pi/2-1, 2), (1, 2, 0, 2*pi)]
    for i, j, start, width in params:
        digits.append([plane(i, j, start + width*(1/8 + a/2)) for a in range(2)])
        digits.append([plane(i, j, width*a/4) for a in range(2)])
    mats = []
    for bits in product(range(2), repeat=6):
        g = eye
        for c, pair in zip(bits, digits):
            g = pair[c] @ g
        g0 = eye
        for k, (i, j, start, width) in enumerate(params):
            idx = 2*bits[2*k]+bits[2*k+1]
            g0 = plane(i, j, start + width*(idx+.5)/4) @ g0
        assert np.linalg.norm(g-g0) < 1.e-14
        mats.append(g)
    return digits, np.array(mats)


def target(digits, gs):
    # Two independent rotations and one terminal bit.
    x = (gs[None] @ gs[:, None]).reshape(-1, n, n)[:, :, 0]
    i = np.argmax((x*x).mean(axis=0))
    prob = (1+x[:, i]/np.sqrt(n))/2
    assert np.mean((2*prob-1)*x[:, i]) >= n**(-1.5)-1.e-14
    table = np.column_stack([1-prob, prob]).ravel()/len(x)
    seq = 2*digits
    for k in range(len(seq)+1):
        p = eye[[0]]
        for choices in seq[:k]:
            p = np.stack([p @ g.T for g in choices], axis=1).reshape(-1, n)
        q = eye[[i]]
        for choices in reversed(seq[k:]):
            q = np.vstack([q @ g for g in choices])
        q = np.stack([-q, q], axis=1).reshape(-1, n)
        weights = np.hstack([np.maximum(p, 0), np.maximum(-p, 0)])/np.sqrt(n)
        weights[:, [0, n]] += (1-weights.sum(axis=1))[:, None]/2
        columns = (1+np.vstack([q.T, -q.T]))/2
        assert min(weights.min(), columns.min()) >= -1.e-14
        assert np.linalg.norm((weights @ columns).ravel()/len(x)-table, 1) < 1.e-13
    psi = np.r_[1., eye[0]][None]/np.sqrt(2)
    for choices in seq:
        operators = [np.diag([1.]+[0.]*n) for _ in choices]
        for g, op in zip(choices, operators):
            op[1:, 1:] = g
            op /= np.sqrt(2)
        assert np.linalg.norm(sum(op.T @ op for op in operators)-np.eye(n+1)) < 1.e-14
        psi = np.stack([psi @ op.T for op in operators], axis=1).reshape(-1, n+1)
    swap = np.zeros((n+1, n+1))
    swap[0, i+1] = swap[i+1, 0] = 1/np.sqrt(n)
    law = np.stack([np.sum((psi @ ((np.eye(n+1)+z*swap)/2))*psi, axis=1)
                    for z in (-1, 1)], axis=1)
    assert np.linalg.norm(law.ravel()-table, 1) < 1.e-13
    print(f"fair rotations {len(gs)}, all {len(table)} words, {len(seq)+1} cut pairings")


def posterior(gs):
    # Arbitrary joint kernels on a whole rotation and the next label.
    # Include an unreachable label and a positive label of tiny mass.
    d = 5
    p = np.array([.3, .2, .5, 0., 0.])
    m = np.tile(eye[0], (d, 1))
    m[p == 0] = 0.
    total = 0.
    energy = 1.
    for _ in range(9):
        a = rng.random((d, len(gs), d))**9
        a[:, :, -1] = 0.
        a[:, :, -2] *= 1.e-12
        a /= a.sum(axis=(1, 2), keepdims=True)
        law = p[:, None, None]*a
        assert np.linalg.norm(law.sum(axis=(0, 2))-1/len(gs), 1) > .01
        q = law.sum(axis=(0, 1))
        rotated = np.einsum("gij,hj->hgi", gs, m)
        mean = np.einsum("hgk,hgi->ki", law, rotated)
        m1 = np.divide(mean, q[:, None], out=np.zeros_like(mean), where=q[:, None] > 0)
        new = q @ (m1*m1).sum(axis=1)
        diff = rotated[:, :, None, :] - m1[None, None, :, :]
        loss = np.sum(law*np.sum(diff*diff, axis=3))
        assert abs(loss-(energy-new)) < 1.e-14
        total += loss
        energy, m, p = new, m1, q
    assert abs(total+energy-1.) < 1.e-13
    print(f"9 biased posterior projections, terminal energy {energy:.4g}")


def clifford():
    z = np.diag([1., -1.])
    x = np.array([[0., 1.], [1., 0.]])
    gamma = []
    for k in range(n):
        mat = np.eye(1)
        for a in range(n):
            mat = np.kron(mat, z if a < k else x if a == k else np.eye(2))
        gamma.append(mat)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            theta = rng.normal()
            v = np.cos(theta/2)*np.eye(2**n)+np.sin(theta/2)*gamma[j] @ gamma[i]
            r = plane(i, j, theta)
            for t, g in enumerate(gamma):
                assert np.linalg.norm(v @ g @ v.T-sum(r[k,t]*gamma[k] for k in range(n))) < 1.e-13


if __name__ == "__main__":
    rotations, matrices = digit_rotations()
    target(rotations, matrices)
    posterior(matrices)
    clifford()
    for k in range(6, 1001):
        for p in (32*k, 100*k):
            assert k*k + k*p//4-(k-1)*p//2 <= -(k*p//8)
            assert k*p//8 >= (8*k**3).bit_length()
            assert p >= (32*k**3).bit_length()
            assert (8*k*k+1).bit_length() <= p//2
    print("Clifford signs and 1990 cap exponents passed")
