"""Finite checks for the coded experiment. Python 3.13 with NumPy."""
from fractions import Fraction as F
from itertools import product
from math import log

import numpy as np

# Two raw symbols at each address. Address 18 holds both positive completions.
ADDRESS = {3: ("half", "clear"), 5: ("x", "y"), 6: ("+", "-"),
           9: ("read", None), 10: ("reset", "finish"),
           12: ("p0", "p1"), 17: ("q0", "q1")}
CODE = {name: 2*a+b for a, pair in ADDRESS.items()
        for b, name in enumerate(pair) if name is not None}
assert len(CODE) == 13 and set(ADDRESS) < {i for i in range(32) if i.bit_count() == 2}


def times(a, A):
    return tuple(a*x for x in A)


def plus(A, B):
    return tuple(x+y for x, y in zip(A, B))


def apply(A, column):
    a, b, c, d = A
    x, y = column
    return a*x+b*y, c*x+d*y


J = (F(1, 2),)*4
I = (1, 0, 0, 1)
O = (0, 0, 0, 0)
G = F(1, 256)


def toy():
    # Classical analogue. Distinguish a pure first state, a second state,
    # and copy and readout. Other active controls are toy identity maps.
    A = [O]*64
    A[0] = times(F(1, 2), J)
    raw = {"p0": (1, 1, 0, 0), "p1": (0, 0, 1, 1),
           "q0": (F(1, 2), 0, F(1, 2), 0),
           "q1": (0, F(1, 2), 0, F(1, 2))}
    for label, word in CODE.items():
        A[word] = times(G, raw.get(label, I))
    for b in (0, 1):
        R = times(F(1, 4), J)
        for j in ADDRESS:
            R = plus(R, times(-1, A[2*j+b]))
        assert min(R) > 0
        A[36+b] = R
    return A


def noise(A, t, observed):
    B = O
    for j, X in enumerate(A):
        u = (j ^ observed).bit_count()
        B = plus(B, times((t/2)**u*(1-t/2)**(6-u), X))
    return B


def test_shells():
    A = toy()
    bad = A.copy()
    # Keep the total transition and delimiter unchanged, but exchange
    # active codes at different Hamming distances from the delimiter.
    i, j = CODE["p0"], CODE["p1"]
    bad[i], bad[j] = bad[j], bad[i]
    for t in [F(0), F(1, 2**18), F(1, 10), F(1, 2), F(1)]:
        w = t/2
        p = (1-w)**6/2 + (w*w*(1-w)**4 + w**3*(1-w)**3)/4
        assert noise(A, t, 0) == times(p, J)
        assert (noise(bad, t, 0) != times(p, J)) == (0 < t < 1)
        for a in CODE.values():
            V = noise(A, t, a)
            assert all(x >= 0 for x in V)
            err = plus(V, times(-1, A[a]))
            assert max(sum(map(abs, err[i::2])) for i in range(2)) <= 6*t
    print("5 exact delimiter tests, 3 imbalanced failures, 65 map bounds")


def test_copy():
    A = toy()
    t = F(1, 2**24)
    noisy = [times(1/G, noise(A, t, i)) for i in range(64)]
    n = 8
    for offset in (0, 1):
        law, clean = [], []
        pairs = list(range(offset, n-offset, 2))
        for w in product(range(2), repeat=n):
            x = F(1, 2), F(1, 2)
            for j, bit in enumerate(w):
                role = "q" if j-1 in pairs else "p"
                x = apply(noisy[CODE[role+str(bit)]], x)
            law.append(sum(x))
            clean.append(F(int(all(w[i] == w[i+1] for i in pairs))))
        z = sum(clean)
        assert z == 2**(n-len(pairs))
        assert sum(abs(v-w) for v, w in zip(law, clean)) / z <= 40*n*t/G
        tv = sum(abs(v/sum(law)-w/z) for v, w in zip(law, clean))/2
        assert tv < F(1, 64)
        print("offset, clean mass, noisy pair TV", offset, z, float(tv))


def loader():
    # Probe the raw program with stale buffer coordinates. Clear is needed
    # for the exact zero at a center on *every* incoming state.
    rng = np.random.default_rng(33291)
    for d in (2, 3, 5):
        x = rng.standard_normal((d, 9))
        stale = rng.standard_normal((2*d, 9))
        for b in (2, 5, 12):
            M = rng.integers(1-2**b, 2**b, size=(2*d, d))
            Y = np.zeros_like(stale)
            X = x.copy()
            for a in range(b):
                Y /= 2
                for row in M:
                    for v in row:
                        digit = np.sign(v) * ((abs(v) >> a) & 1)
                        for sign in ((1, -1) if digit == 0 else (digit, digit)):
                            Y[0] += sign*X[0]/4
                        X = np.roll(X, -1, axis=0)
                    Y = np.roll(Y, -1, axis=0)
            assert np.allclose(Y, M @ x / 2**b)
            assert np.linalg.norm(stale/2**b) > 0
    print("9 loader configurations including inactive input coordinates")


def rotation():
    rng = np.random.default_rng(44093)
    H = 72
    e = np.eye(9)[:, 0]
    for n in (1, 2, 5):
        for mode in ("pin", "center", "displaced"):
            gs = [np.linalg.qr(rng.normal(size=(9, 9)))[0] for _ in range(n+1)]
            for g in gs:
                if np.linalg.det(g) < 0:
                    g[:, 0] *= -1
            y = e.copy()
            for g in gs:
                y = g @ y
            G = np.eye(9)
            if mode != "pin":
                for g in gs:
                    G = g @ G
                if mode == "displaced":
                    h = 0.003
                    A = np.eye(9)
                    A[:2, :2] = [[np.cos(h), np.sin(h)], [-np.sin(h), np.cos(h)]]
                    G = G @ A
            M = np.zeros((8, 9, H))
            L = np.zeros((2, H, 8, 9))
            for a, (i, j, flag) in enumerate(product(range(2), repeat=3)):
                M[a, :, i] = G[:, 1+a]
                L[flag, j, a] = gs[0] @ e
            for g in reversed(gs[1:]):
                M = g.T @ M
            stacked = L.reshape(2*H, H) @ M.reshape(H, H)
            expected = np.zeros((2, H, H))
            expected[:, :2, :2] = (G.T @ y)[1:].reshape(2, 2, 2).transpose(2, 1, 0)
            assert np.allclose(stacked, expected.reshape(2*H, H))
            if mode == "center":
                assert np.linalg.norm(stacked) < 1e-12
            if mode == "displaced":
                assert abs(np.linalg.norm(stacked) / np.sin(h) - 1) < 1e-10
    print("9 full 72-dimensional layer transfers")


def budgets():
    # Exponent arithmetic avoids allocating m or the asymptotic words.
    assert 2*216*(13*2*216) < 2**24
    for k in (2, 3, 10, 10**3, 10**6):
        logm = 10**12*k
        assert (2*k-4)*4*100001*100 <= logm
        assert 12*k*(100002*k) % 2 == 0
        assert k*log(12000) < 2*logm*log(2)
        assert k*log(36)+20*k*log(2) < 8*logm*log(2)
        # One center error repeated independently vs. just one simultaneous error.
        assert (-10000*2+3000)*k <= -12
        if k > 7:
            assert -10000*2+3000*k > -12
    for n in range(1, 73):
        for phase in range(6):
            starts = [j for j in range(n-5) if (j+phase) % 6 == 0]
            assert len(starts) >= max(0, n//6-1)
    print("5 scale controls and 432 phase/length cases")


if __name__ == "__main__":
    test_shells()
    test_copy()
    loader()
    rotation()
    budgets()
