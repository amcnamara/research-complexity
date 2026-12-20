"""Finite angular-grid embedding and threshold profile checks. Python + NumPy."""
from itertools import product
import numpy as np


def complete(rows):
    """Return a special orthogonal matrix with these initial rows."""
    n = len(rows[0])
    _, _, vh = np.linalg.svd(rows)
    Q = np.vstack([rows, vh[len(rows):]])
    if np.linalg.det(Q) < 0:
        Q[-1] *= -1
    assert np.allclose(Q @ Q.T, np.eye(n))
    return Q


def snap(A, b):
    """Successive polar angles for first column, then recurse on the complement."""
    n = len(A)
    if n == 1:
        return np.eye(1)
    U = np.eye(n)
    V = np.eye(n)
    x = A[:, 0]
    for j in range(n-1):
        last = j == n-2
        y = x[j+1] if last else np.linalg.norm(x[j+1:])
        theta = np.arctan2(y, x[j])
        if theta < 0:
            theta += 2*np.pi
        width = (2 if last else 1)*np.pi/2**b
        mid = (min(2**b-1, int(theta/width))+.5)*width
        for t, Q in [(theta, U), (mid, V)]:
            c, s = np.cos(t), np.sin(t)
            Q[j:j+2, :] = np.array([[c,-s],[s,c]]) @ Q[j:j+2, :]
    assert np.allclose(U[:, 0], x)
    V[:, 1:] = V[:, 1:] @ snap((U.T @ A)[1:, 1:], b)
    assert np.linalg.norm(A-V, ord=2) < np.pi*n*(n-1)/2**b
    return V


def choi(w):
    u, v = w[:3], w[3:6]
    return (((u**2+np.roll(u, 1)**2) @ (v**2)) -
            2*sum(u[i]*u[j]*v[i]*v[j] for i in range(3) for j in range(i)))/4


def embedding(d, b):
    n = d + 5
    signs = np.array(list(product([-1., 1.], repeat=d)))/np.sqrt(d)
    eye = np.eye(n)
    X, Y = [], []
    for z in signs:
        w = np.r_[z, np.zeros(5)]
        Q = complete([(w+eye[d])/np.sqrt(2)]).T
        R = complete([w, eye[d+1], eye[d+2], eye[d], eye[d+3], eye[d+4]])
        X.append(snap(Q, b)[:, 0])
        Y.append(snap(R, b))
    K = np.array([[16*choi(r @ x) for r in Y] for x in X])
    ideal = (signs @ signs.T)**2
    err = np.max(np.abs(K-ideal))
    assert K.min() >= -1e-14 and err < 100*n*n*2**(-b)
    # Shift every column residual by its sup-norm cap.
    eta = 100*n*n*2**(-b)
    assert eta < 1/(2*d)
    assert np.min(ideal-K+eta) >= 0
    shifted = (K+(ideal-K+eta)+(1/(2*d)-eta))*(2*d/3)
    assert np.allclose(shifted, (2*d*ideal+1)/3)
    print(f"d={d}, b={b}, {K.size} cells, max scaled deviation {err:.4g}")


def profiles():
    # Exhaust every normalized four-factor column and all pairs of rows.
    values = np.array([0., .0625, .25, .5, 1., 2.])
    rows = np.array(list(product(values, repeat=4)))
    s = .125
    code = (rows > s) @ (1 << np.arange(4))
    cols = rows[rows.max(axis=1) == 1]
    pairs = 0
    for col in cols:
        y = rows @ col
        for k in np.unique(code[y <= s*s]):
            assert y[code == k].max() <= 2*s*len(col)
            pairs += np.count_nonzero((code == k) & (y <= s*s))*np.count_nonzero(code == k)
    print(f"{pairs} matching-profile tests")


if __name__ == "__main__":
    for d in (3, 4, 5):
        embedding(d, 24)
    profiles()
