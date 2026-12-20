"""Controls for the fixed eleven-symbol instrument. Requires NumPy."""
from fractions import Fraction as F
from itertools import product

import numpy as np


def raw(D, f):
    h = D*(f+1)
    I = np.eye(h)
    finish = I[:1].T @ I[:1]
    half = I.copy()
    half[D:] *= 0.5
    plus = I.copy()
    plus[D, 0] = 0.5
    read = []
    for t in range(f):
        K = np.zeros_like(I)
        K[:D] = I[(t+1)*D:(t+2)*D]
        read.append(K)
    return {
        'S': [I[:1].T @ I[i:i+1] for i in range(h)], 'F': [finish],
        'R': read, 'H': [half], 'X': [np.vstack((np.roll(I[:D], -1, 0), I[D:]))],
        'Y': [np.vstack((I[:D], np.roll(I[D:], -1, 0)))],
        '+': [plus], '-': [2*I-plus], '0': [I], '1': [I],
    }


def program(A, digits, label):
    """Generate a code for a signed integer array divided by 2**digits."""
    out = [label]
    for b in range(digits):
        out.append('H')
        for row in A:
            for z in row:
                out.append(('+' if z > 0 else '-') if abs(z) & (1 << b) else '0')
                out.append('X')
            out.append('Y')
    return ''.join(out) + 'R'


def compile_word(w, table, h):
    M = np.eye(h)
    for c in w[:-1]:
        M = table[c][0] @ M
    return [K @ M for K in table[w[-1]]]


def apply(Ks, X):
    return sum(K @ X @ K.T for K in Ks)


def check_channel():
    table = raw(2, 2)
    h = 6
    gamma = 1/32
    flat = np.array([K.ravel() for Ks in table.values() for K in Ks])*gamma
    assert h*(flat**2).sum() <= .5
    C = np.eye(h*h)/h - flat.T @ flat
    chan = {c: [gamma*K for K in Ks] for c, Ks in table.items()}
    chan['*'] = np.linalg.cholesky(C).T.reshape(-1, h, h)
    I = np.eye(h)/h
    tests = 0
    for A, B in product(chan.values(), repeat=2):
        X = apply(A, I)
        Z = sum(apply(B, apply(M, X)) for M in chan.values())
        assert np.max(abs(Z - X.trace()*apply(B, I))) < 1e-13
        tests += 1
    return tests


def check_load():
    r = np.random.default_rng(40)
    cases = 0
    for D, f, b in product((1, 2, 3), (1, 2, 4), (1, 3, 16, 41)):
        table = raw(D, f)
        h = D*(f+1)
        A = r.integers(1-2**b, 2**b, size=(D*f, D))
        A[0, 0] = 1-2**b
        P = program(A, b, '01')
        assert P != program(A, b, '10')
        assert len(P) == 3 + b*(1 + f*D*(2*D+1))
        for j, M in enumerate(compile_word(P, table, h)):
            assert np.array_equal(M[:D, :D], A[j*D:(j+1)*D]/2**b)
            assert not M[D:].any()
        cases += 1
    return cases


def check_law():
    D, f, s, q, b = 2, 2, 3, 3, 13
    h = D*(f+1)
    table = raw(D, f)
    r = np.random.default_rng(50)
    orig, rounded, encoded = [], [], []
    for i in range(s):
        nr, nc = (1 if i == s-1 else D), (1 if i == 0 else D)
        X = r.standard_normal((q, f, nr, nc))
        if i == 1:
            X[2] = X[1]
        V = np.linalg.qr(X.reshape(-1, nc))[0]
        W = np.zeros((q, f, D, D))
        W[:, :, :nr, :nc] = V.reshape(q, f, nr, nc)
        A = np.trunc(W*2**b).astype(int)
        if i == 1:
            assert np.array_equal(A[2], A[1])
        codes = [program(A[a].reshape(f*D, D), b, format(a, '02b')) for a in range(q)]
        assert len(set(codes)) == q
        orig.append(W)
        rounded.append(A/2**b)
        encoded.append([compile_word(w, table, h) for w in codes])
    ell = 2+s*len(codes[0])
    masses = []
    start = np.diag([1., 0.])
    for labels in product(range(q), repeat=s):
        x, y = start, start
        for i, a in enumerate(labels):
            x = apply(orig[i][a], x)
            y = apply(rounded[i][a], y)
        for init in [np.eye(h)/h, np.ones((h, h))/h, np.diag([0.]*(h-1)+[1.])]:
            z = apply(table['S'], init)
            for i, a in enumerate(labels):
                z = apply(encoded[i][a], z)
            assert abs(apply(table['F'], z).trace()-y[0, 0]) < 1e-14
        masses.append([x[0, 0], y[0, 0]])
    p, v = np.array(masses).T
    assert abs(sum(p)-1) < 1e-12 and .25 <= sum(v)
    assert abs(p-v/sum(v)).sum()/2 <= 8*s*D*np.sqrt(q*f)*2**(-b)
    weight = F(1, 32)**(2*ell)
    assert weight*F(float(sum(v))) >= weight/4 > 0
    return len(masses), ell, weight.denominator.bit_length()-1


def check_null():
    # Choose masses with rational square roots, including zero proposal weight.
    cases = 0
    for a, b in product(range(1, 13), range(13)):
        t, u = F(a, 12), F(b, 12)
        x, y = 2*t/(1+t*t), (1-t*t)/(1+t*t)
        p, q = 2*u/(1+u*u), (1-u*u)/(1+u*u)
        for c in (F(0), F(3, 5), F(24, 25)):
            assert (p*x*c + q*y)**2 <= 1 - x*x*(1-c*c)
            cases += 1
    return cases


if __name__ == '__main__':
    print("one-site gap tests", check_channel())
    print("digit programs", check_load())
    print("law cells, length, negative log2 scale", check_law())
    print("rational partitions", check_null())
