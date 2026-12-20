"""Exact quartic separation and numerical Mellin recovery controls."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
import numpy as np


def separate():
    # u_i, v_i at indices i, i+3. All quartic monomials not listed vanish.
    def moment(*word):
        return values.get(tuple(sorted(word)), F())

    def put(x, y, z, w, a):
        key = tuple(sorted((x, y, z, w)))
        assert key not in values
        values[key] = F(a)

    values = {}
    for i in range(6):
        put(i, i, i, i, 6)
        for j in range(i):
            if (i < 3) == (j < 3):
                put(i, i, j, j, 1)
    for i in range(3):
        for j in range(3):
            put(i, i, j+3, j+3, [1, F(1, 2), 2][(j-i) % 3])
            if i < j:
                put(i, j, i+3, j+3, 1)
    basis = list(combinations_with_replacement(range(6), 2))
    matrix = [[moment(*a, *b) for b in basis] for a in basis]
    rank = 0
    for i, row in enumerate(matrix):
        assert row[i] >= 0
        if not row[i]:
            assert not any(row)
            continue
        rank += 1
        # Snapshot the pivot before applying the symmetric Schur update.
        pivot = row[:]
        for j, v in enumerate(matrix):
            coeff = pivot[j]/pivot[i]
            for k, val in enumerate(pivot):
                v[k] -= coeff*val
    assert not any(map(any, matrix))
    result = F()
    for i in range(3):
        for k in (i, (i-1) % 3):
            result += moment(k, k, i+3, i+3)
        for j in range(i):
            result -= 2*moment(i, j, i+3, j+3)
    assert result == F(-3, 2)
    print("quartic moment matrix, rank, value", len(basis), rank, result)


def recovery(seed):
    rng = np.random.default_rng(seed)

    def unitary(n):
        return np.linalg.qr(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))[0]

    def support(a):
        v, q = np.linalg.eigh(a)
        return v[v > 1e-11], q[:, v > 1e-11]

    def power(spec, z):
        v, q = spec
        return (q*v**z) @ q.conj().T

    def trace_env(a):
        return np.trace(a.reshape(3, 2, 3, 2), axis1=1, axis2=3)

    def inc(a):
        return np.kron(a, np.eye(2))

    def norm2(a):
        return np.vdot(a, a).real

    def data(R, S):
        r, U = R
        s, V = S
        weight = (V.conj().T @ U)*np.sqrt(r)
        lam = s[:, None]/r
        entropy = -(np.abs(weight)**2*np.log(lam)).sum()
        def resolvent(t):
            coeff = weight/(lam+t)
            return V @ coeff @ U.conj().T, V @ (np.sqrt(lam)*coeff) @ U.conj().T
        return entropy, resolvent

    # Noncommuting singular pair. Classical summands need not have unit mass.
    basis = unitary(6)[:, :4]
    S = (np.array([1e-6, .02, .13, .85]), basis)
    R = (np.array([.07, .28]), (basis @ unitary(4))[:, :2])
    R0, S0 = (support(trace_env(power(a, 1))) for a in (R, S))
    d, outer = data(R, S)
    e, inner = data(R0, S0)
    gap = d-e
    assert gap > 0
    root, prior, inv = power(R, .5), power(S, .5), power(R0, -.5)
    P = power(R, 0)
    first = second = missing = 0.
    for v in np.arange(-65., 65., .05):
        t = np.exp(v)
        a, ca = outer(t)
        b, _ = inner(t)
        aux = inc(b @ inv)
        w, tb = aux @ root, prior @ aux
        first += .05*t*norm2(ca-tb)
        second += .05*t*t*norm2(a-w)
        missing += .05*t*norm2(tb-tb@P)
    freq = 0.
    for u in np.arange(-8., 8., .01):
        z = .5+1j*u
        diff = power(R, z)-power(S, z) @ inc(power(S0, -z) @ power(R0, z))
        freq += .01*np.pi/2/np.cosh(np.pi*u)**2*norm2(diff)
    assert abs(first+second-gap) < 1e-8
    assert abs(freq-first) < 1e-8 and missing > .001
    print(seed, "gap, recovered error, second term, off-support", *(
        round(v, 8) for v in (gap, freq, second, missing)))


if __name__ == "__main__":
    separate()
    for seed in (125, 411, 808):
        recovery(seed)
