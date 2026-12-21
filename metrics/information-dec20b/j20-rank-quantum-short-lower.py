"""Exact delayed renewal, noisy-record and dimension checks. Choi spectra are numerical."""
from fractions import Fraction as F
from math import ceil, comb, factorial, prod, sqrt

import numpy as np


def maps(d):
    m = d*d
    c = F(1, 8*m)
    assert (2*m-1)*c*c < F(1, 4*d)**2
    a = np.full((m, m), F(0), dtype=object)
    a[0, 0] = F(1, 2)
    for j in range(m-1):
        a[j, j+1] = a[j+1, j] = c
    b = a.copy()
    b[-1, -1] += c
    return a, b, c


def check_choi(d, a):
    """Change basis and reshuffle rather than using the scalar perturbation bound."""
    e = np.eye(d)
    basis = [e/sqrt(d)]
    for i in range(1, d):
        basis.append(np.diag([1]*i+[-i]+[0]*(d-i-1))/sqrt(i*(i+1)))
        for j in range(i):
            x = np.outer(e[i], e[j])
            basis.extend([(x+x.T)/sqrt(2), 1j*(x-x.T)/sqrt(2)])
    v = np.column_stack([x.ravel() for x in basis])
    assert np.linalg.norm(v.conj().T @ v - np.eye(d*d)) < 1e-12
    op = v @ a.astype(float) @ v.conj().T
    reset = np.outer(e.ravel()/d, e.ravel() @ (np.eye(d*d)-op))
    total = np.zeros((d, d), complex)
    for channel in (op, reset):
        j = channel.reshape((d,)*4).transpose(2, 0, 3, 1)
        total += np.trace(j, axis1=1, axis2=3)
        flat = j.reshape(d*d, d*d)
        assert np.linalg.norm(flat-flat.conj().T) < 1e-12
        spec = np.linalg.eigvalsh(flat)
        assert spec[0] > 1/(4*d) and spec[-1] < 3/(4*d)
    assert np.linalg.norm(total-e) < 1e-12


def moments(a, c, t, end):
    m = len(a)
    v = np.full(m, F(0))
    v[0] = F(1)
    out = []
    for j in range(end+1):
        if j < m:
            assert not any(v[j+1:]) and v[j] == (c*t)**j
        assert 0 < v[0] <= 1
        if j:
            assert (1-3*t/4)*out[-1] <= v[0] <= (1-t/4)*out[-1]
        out.append(v[0])
        v = (1-t)*v+t*(a @ v)
    return out


def wordlaw(s, length):
    def mass(i):
        runs = [len(x) for x in f"{i:0{length}b}".split("1")]
        return prod(s[j]-s[j+1] for j in runs[:-1])*s[runs[-1]]

    p = [mass(i) for i in range(1 << length)]
    assert min(p) > 0 and sum(p) == 1
    return p


def noise(p, length):
    q = p.copy()
    for j in range(length):
        mask = 1 << j
        for i in range(len(p)):
            if not i & mask:
                x, y = q[i], q[i+mask]
                q[i], q[i+mask] = (199*x+y)/200, (x+199*y)/200
    assert min(q) >= F(1, 200)**length and sum(q) == 1
    return q


def test():
    count = 0
    cells = 0
    for d in range(1, 7):
        a, b, c = maps(d)
        check_choi(d, a)
        check_choi(d, b)
        h = 2*d*d-1
        for t in [F(1), F(1, 8*h), F(1, 2**32)]:
            p, q = [moments(x, c, t, 2*h+3) for x in (a, b)]
            assert p[:h] == q[:h] and q[h]-p[h] == (c*t)**h
            for n in range(h, len(p)):
                assert q[n]-p[n] >= comb(n, h)*t**h*(1-t)**(n-h)*c**h
                count += 1
            if d > 2:
                continue
            for length in range(1, h+3):
                x, y = wordlaw(p, length), wordlaw(q, length)
                assert (x == y) == (length < h)
                limit = comb(length, h)*t**h
                assert sum(abs(u-v) for u, v in zip(x, y)) <= 2*limit
                nx, ny = noise(x, length), noise(y, length)
                assert (nx == ny) == (length < h)
                chi = sum((u-v)**2/v for u, v in zip(nx, ny))
                assert chi <= 4*200**length*limit**2
                cells += len(x)
        delta = c**h/(2**(2*h+1)*factorial(h))
        k = ceil(64/delta**2)
        scale = 1024*k
        assert 1/(k*delta**2) + F(8*k, scale) <= F(3, 128)
        for n in [2*h*scale, (2*h+1)*scale-1, 8*h*scale+12]:
            block = n//scale
            assert block >= 2*h and F(1, 2*block) <= F(scale, n)
            assert F(8*k*block, n) <= F(1, 128)
    print(f"12 Choi pairs, {count} survival gaps, {cells} noisy cells, 18 horizon checks")


if __name__ == "__main__":
    test()
