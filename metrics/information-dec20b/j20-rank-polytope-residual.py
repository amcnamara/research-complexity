"""Pentagon controls, complex transpose check and finite qubit twirl."""
from itertools import permutations, product
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
basis = np.stack([I, X, Y, Z])
eye4 = np.eye(4)
rng = np.random.default_rng(553)


def eq(x, y):
    assert np.linalg.norm(x-y) < 1e-10


def dual(f, witness):
    c = sum(np.kron(m.T, w) for m, w in zip(f, witness))
    overlap = np.array([1., 0., 0., 1.]) @ c @ np.array([1., 0., 0., 1.])
    pairing = sum(np.trace(m @ w) for m, w in zip(f, witness))
    eq(overlap, pairing)
    phi = np.array([[sum(np.trace(l @ m)*np.trace(w @ r) for m, w in zip(f, witness))/2
                     for l in basis] for r in basis])
    eq(np.trace(phi), pairing)
    eq(phi.imag, 0)
    return phi.real


def rotations():
    out = []
    for p in permutations(range(3)):
        for s in product([-1, 1], repeat=3):
            q = eye4.copy()
            q[1:, 1:] = np.diag(s) @ I3[list(p)]
            if np.linalg.det(q) > 0:
                out.append(q)
    assert len(out) == 24
    return out


I3 = np.eye(3)
rot = rotations()


def twirl(a):
    b = sum(q.T @ a @ q for q in rot)/24
    eq(b, np.diag([a[0, 0]] + [np.trace(a[1:, 1:])/3]*3))
    return b


def controls():
    for _ in range(24):
        f, w = np.einsum("aij,jkl->aikl", rng.normal(size=(2, 5, 4)), basis)
        twirl(dual(f, w))
    # A transpose error would miss the Y sign.
    eq(dual([Y], [Y])[2, 2], 2)


def angles(n):
    phi = 2*np.pi*np.arange(n)/n
    return np.stack([np.cos(phi), np.sin(phi)], axis=-1)


def pentagon(t):
    o = angles(3)
    vertices = angles(5)
    table = (1+vertices@o.T)/3
    assert table.min() >= -1e-12 and t < np.cos(np.pi/5)
    axes = lambda p: p[0]*X+p[1]*Z
    f = np.array([(I+t*axes(p))/3 for p in o])
    w = np.array([I-2*axes(p) for p in o])
    eq(np.einsum('ji,iab->jab', table, w), [I-axes(p) for p in vertices])
    b = twirl(dual(f, w))
    eq(b, np.diag([2]+[-4*t/3]*3))
    g = np.array([(I+2*t*axes(p))/5 for p in vertices])
    eq(g.sum(axis=0), I)
    eq(np.einsum('ji,jab->iab', table, g), f)
    assert (np.linalg.eigvalsh(g).min() >= -1e-10) == (t <= .5)
    assert (np.trace(b) < -1e-10) == (t > .5)
    if t > .5:
        n = 2
        while (2*t)**n <= 2:
            n += 1
        if n <= 8:
            score = 2*(o[:, 0]+1j*o[:, 1])
            eq(abs(table@score), np.ones(5))
            z = sum(s*m for s, m in zip(score, f))
            a = np.ones((1, 1), complex)
            for _ in range(n):
                a = np.kron(a, z)
            eig = np.linalg.eigvalsh((a+a.conj().T)/2)
            eq(eig[-1], (2*t)**n/2)
            assert eig[-1] > 1


if __name__ == "__main__":
    controls()
    for t in [0., .25, .49, .5, .500001, .55, .6, .75, .8]:
        pentagon(t)
    print("24 complex tests + Y sign, 24 rotations, 9 pentagon visibilities passed")
