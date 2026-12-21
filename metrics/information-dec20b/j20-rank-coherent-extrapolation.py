"""Numerical checks of frame inversion, lifted trace contractions and coherent boundaries."""
from itertools import product

import numpy as np

rng = np.random.default_rng(20411)


def normal(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)


def unitary(n):
    return np.linalg.qr(normal((n, n)))[0]


def herm(n):
    a = normal((n, n))
    return (a+a.conj().T)/2


def tnorm(x):
    assert np.max(abs(x-x.conj().T)) < 1e-8
    return np.sum(abs(np.linalg.eigvalsh(x)))


def spec(x):
    return max(abs(np.linalg.eigvalsh(x)))


def split(x):
    w, v = np.linalg.eigh(x)
    return [(v*np.maximum(s*w, 0)) @ v.conj().T for s in (1, -1)]


def density(n):
    v = normal(n)
    return np.outer(v, v.conj())/np.vdot(v, v)


def frame(tilt):
    basis = []
    for w in (np.array([1, 0]), np.array([0, 1]), np.array([1, 1]),
              np.array([1, 1+1j*tilt])):
        basis.append(np.outer(w, w.conj())/np.vdot(w, w))
    gram = np.array([[np.trace(x@y).real for y in basis] for x in basis])
    dual = np.einsum("ij,jab->iab", np.linalg.inv(gram), basis)
    return basis, dual


def left(a, z):
    # (Tr(a .) tensor id) z
    b = len(z)//len(a)
    return np.einsum("ij,jkil->kl", a, z.reshape(len(a), b, len(a), b))


def right(z, h):
    # (id tensor Tr(h .)) z
    b = len(z)//len(h)
    return np.einsum("ij,kjli->kl", h, z.reshape(b, len(h), b, len(h)))


def comparison(r, tilt):
    # r is the dimension of the bypass wire, before and after a qubit call.
    u = unitary(4)
    e = herm(2)
    e /= tnorm(e)
    f = herm(2)
    f /= spec(f)
    m = 2*r
    raw = herm(m)
    raw /= tnorm(raw)
    v = unitary(m)
    op = np.kron(np.eye(2), v) @ np.kron(u, np.eye(r))

    def run(state):
        return op @ np.kron(e, state) @ op.conj().T

    z = run(raw)
    lifted = left(f, z)
    w, vec = np.linalg.eigh(lifted)
    sign = (vec*np.sign(w)) @ vec.conj().T
    joint_sign = v.conj().T @ sign @ v
    rho, dual = frame(tilt)
    cap = sum(map(spec, dual))*sum(map(tnorm, dual))
    pieces = []
    for part in split(raw):
        mass = np.trace(part).real
        assert mass > 1e-9
        state = part/mass
        observed = right(run(state), sign)
        assert tnorm(observed) <= 1+1e-10
        parts = [left(d, state) for d in dual]
        tests = [left(d, joint_sign) for d in dual]
        weights = np.array([[np.trace(x@y).real for y in tests] for x in parts])
        assert np.sum(abs(weights)) <= cap+1e-8
        expanded = sum(weights[i, j]*right(u @ np.kron(e, p) @ u.conj().T, q)
                       for (i, p), (j, q) in product(enumerate(rho), repeat=2))
        assert tnorm(observed-expanded) < 2e-8
        pieces.append(mass*np.trace(f@observed).real)
    assert abs(tnorm(lifted)-(pieces[0]-pieces[1])) < 1e-10
    assert tnorm(lifted) <= sum(map(abs, pieces))+1e-10
    assert sum(map(abs, pieces)) <= tnorm(raw)+1e-10


def feedback(r):
    """Two unitary memories with a tester retaining a joint qubit and reference."""
    u = unitary(4)
    h = herm(4)
    h /= spec(h)
    w, vec = np.linalg.eigh(h)
    ang = 2**-16
    u2 = (vec*np.exp(1j*ang*w)) @ vec.conj().T @ u
    rho = density(2)
    side = density(2*r)
    p = q = np.kron(rho, side)
    for j in range(1, 9):
        v = np.kron(np.eye(2), unitary(2*r))
        a = v @ np.kron(u, np.eye(r))
        b = v @ np.kron(u2, np.eye(r))
        p = a @ p @ a.conj().T
        q = b @ q @ b.conj().T
        assert tnorm(left(np.eye(2), p-q))/2 <= j*ang+1e-11


def werner(q):
    swap = np.eye(q*q).reshape((q,)*4).transpose(1, 0, 2, 3).reshape(q*q, q*q)
    a, b = [(np.eye(q*q)+s*swap)/(q+s) for s in [1, -1]]
    assert abs(tnorm(a-b)/(2*q)-1) < 1e-11
    x = density(q)
    assert abs(tnorm(left(x.T, a-b))/2 - 2/(q+1)) < 1e-11


if __name__ == "__main__":
    for bypass in [1, 2, 3, 7, 16, 32]:
        feedback(bypass)
        for _ in range(4):
            for angle in [1, 1/8, 1/128]:
                comparison(bypass, angle)
    for q in [2, 3, 5, 8, 12, 16]:
        werner(q)
    print("144 signed component expansions, 72 lifted witnesses, 48 feedback steps, 6 port tests")
