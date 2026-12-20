"""Run python3.13 -B metrics/information-dec20b/j20-mix-dense.py."""
from itertools import product
from math import sqrt
import numpy as np


def signs(n):
    return 2*((np.arange(2**n)[:, None] >> np.arange(n)) & 1)-1


def statistical_test():
    n = 8
    u = signs(n)
    a = np.fromfunction(lambda i, j: (-1.)**(i*j+i)*(np.sqrt(1+i+j)+.3*i), (n, n))
    w = np.triu(a, 1)
    w = (w+w.T)/np.linalg.norm(w)
    score = np.sum((u@w)*u, axis=1)/2
    assert abs(score.var()-1) < 1e-12
    op = np.linalg.norm(w, 2)
    for t in [-.4, .4]:
        assert 2*abs(t)*op < 1
        average = np.zeros(len(u))
        mgf = 0
        for z in u:
            cut = w*(z[:, None] == 1)*(z[None, :] == -1)
            term = 2*((u@cut)*u).sum(axis=1)
            average += term/len(u)
            value = np.exp(t*term).mean()
            mgf += value/len(u)
            bound = 1/sqrt(np.linalg.det(np.eye(n)-4*t*t*cut.T@cut))
            assert value <= bound+1e-12
        assert np.allclose(average, score) and np.exp(t*score).mean() <= mgf+1e-12
    total = 0.
    for colors in product(range(3), repeat=n):
        c = np.asarray(colors)
        inner = w*(c[:, None] == c[None, :])
        total += np.sum(inner**2)
        assert np.linalg.norm(inner, 2) <= op+1e-12
    assert abs(total/3**n-2/3) < 1e-10
    print('cut moment tests', 2*len(u), 'colorings', 3**n)
    return w


def audit_pairs(w):
    group = np.array([0, 1, 2, 3, 2, 1, 3, 0])
    u = signs(8)
    x = u.copy()
    for g in range(4):
        i, j = np.flatnonzero(group == g)
        x[:, i] = np.maximum(u[:, i], u[:, j])
        x[:, j] = u[:, i]*u[:, j]
    m = x.mean(axis=0)
    v = x-m
    e = v-u
    b = w*(group[:, None] != group[None, :])
    partial = {}
    for g, h in product(range(4), repeat=2):
        if g != h:
            left, right = group == g, group == h
            mat = b[left][:, right]
            partial[g, h] = ((e[:, left]@mat)*v[:, right]).sum(axis=1)
    count = rev = 0
    for (g, h), c in partial.items():
        for (i, j), d in partial.items():
            if {g, h} != {i, j}:
                assert abs(c @ d) < 1e-10
                count += 1
            elif g == j:
                rev += int(abs(c @ d) > 1e-8)
    assert rev
    assert np.mean(sum(partial.values())**2) <= 2*sum(np.mean(r**2) for r in partial.values())
    assert np.allclose(((x@b)*x).sum(axis=1),
                       m@b@m+2*(v@b@m)+((u@b)*u).sum(axis=1)+sum(partial.values())
                       +((u@b)*e).sum(axis=1))
    print('zero cross moments', count, 'nonzero reverse moments', rev)


def stress():
    # Dense, diffuse, and nearly rank-one controls.
    h = np.array([[1]])
    for _ in range(7):
        h = np.block([[h, h], [h, -h]])
    w = h-np.diag(np.diag(h))
    sr = lambda a: (np.linalg.norm(a)/np.linalg.norm(a, 2))**2
    assert sr(w) > 100
    print('stable rank', sr(w))
    for n in [2, 4, 10, 32, 128, 512]:
        t = np.array([((2*k-n)**2-n)/sqrt(2*n*(n-1)) for k in range(n+1)])
        assert np.allclose(np.exp(-t), np.exp(np.minimum(-t, 1.)))
        assert n/(n-1) <= 2


if __name__ == '__main__':
    audit_pairs(statistical_test())
    stress()
