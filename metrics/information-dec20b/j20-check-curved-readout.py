"""Finite two-site controls with a complex complement and coherent leakage."""
import numpy as np
from numpy.linalg import inv, norm, eigvalsh
from itertools import product


def star(a):
    return a.conj().T


def trial(c1, c2):
    basis = np.eye(6, dtype=complex)
    E = basis[:, :2]
    G = basis[:, 2:5].copy()
    for i, c in enumerate((c1, c2)):
        G[:, i] = c*E[:, i] + 1j*np.sqrt(1-c*c)*G[:, i]
    R = np.column_stack([E, G, basis[:, -1]])
    dual = inv(R)
    d = np.diag([0, 0, 1, 1, 1, 1]).astype(complex)
    h = np.diag([1, 1, 0, 0, 0, 1]).astype(complex)
    d[2, 5], d[5, 2] = .5j, -.5j
    h[0, 5] = h[5, 0] = .375
    D, H = [star(dual) @ z @ dual for z in (d, h)]
    L = np.kron(D, H)+np.kron(H, D)
    spectrum = eigvalsh(L)
    assert abs(spectrum[:13]).max() < 1.e-8 < spectrum[13]
    A = np.column_stack([np.kron(E, E), np.kron(G, G)])
    r = c1*c1
    u, v = np.array([1., 0.]), np.array([r, np.sqrt(1-r*r)])
    # Environment is indexed by E pairs followed by all G pairs.
    env = np.eye(13)
    vectors = [np.kron(u, env[i]) for i in range(4)]
    for i, j in product(range(3), repeat=2):
        a = (c1, c2, 0)[i]*(c1, c2, 0)[j]/r
        b = a*env[(2*i+j) % 4]+np.sqrt(1-a*a)*env[4+3*i+j]
        vectors.append(np.kron(v, b))
    B = np.column_stack(vectors)
    assert norm(star(A)@A-star(B)@B) < 1.e-12
    T = B @ np.linalg.pinv(A)
    Q = star(T)@T
    assert norm(Q@Q-Q) < 1.e-10
    assert norm(L@Q) < 1.e-8
    K = T.reshape(2, 13, 36)
    kraus = [K[:, i, :] for i in range(13)]
    kraus += [np.outer(u, row) for row in np.eye(36)-Q]
    assert norm(sum(star(k)@k for k in kraus)-np.eye(36)) < 1.e-10
    V = A[:, [0, 4]] @ inv(np.column_stack([u, v]))
    assert norm(T@V-np.kron(np.eye(2), env[0][:, None])) < 1.e-10
    rng = np.random.default_rng(391)
    vec = lambda: rng.normal(size=36)+1j*rng.normal(size=36)
    inside = Q@vec()
    outside = (np.eye(36)-Q)@vec()
    for O in (np.diag([1, -1]), np.array([[0, 1], [1, 0]])):
        theta = u@O@v/r
        score = theta*np.eye(6)+(u@O@u-theta)*H+(v@O@v-theta)*D
        score = np.kron(score, np.eye(6))
        decoded = sum(star(k)@O@k for k in kraus)
        assert norm(Q@(score-decoded)@Q) < 1.e-9
        gap = score-decoded
        for leak in (0, 1.e-7, .001, .25, 1.):
            psi = (np.sqrt(1-leak)*inside/norm(inside)
                   + np.sqrt(leak)*outside/norm(outside))
            defect = abs(psi.conj()@gap@psi)
            assert defect <= 2*np.sqrt(leak)*(norm(score, 2)+1)+1.e-9
    print("angles", c1, c2, "kernel", 13, "positive gap", round(spectrum[13], 7))


if __name__ == "__main__":
    for pair in ((.92, .41), (.7, .7), (.99, 0.), (.04, .02)):
        trial(*pair)
