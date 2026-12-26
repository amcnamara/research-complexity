"""Finite checks of the paired changes of slots and polynomial majorants."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod
import numpy as np

from incidence import plane, special, transpose


def coupling(rng, n=400):
    # Independent first three slots plus one solved slot. All three pairs.
    J = np.broadcast_to(np.eye(5), (n, 5, 5)).copy()
    J[:, 1:, 1:] = special(rng, n, 4)
    first = [special(rng, n) for _ in range(3)]
    slots = first + [J @ transpose(first[2] @ first[1] @ first[0])]
    U = plane(1, 0, 2.**-7)
    Q = special(rng, n)
    errors = []
    for i in range(3):
        a, b = slots[i:i+2]
        P = S = np.eye(5)
        for g in slots[:i]:
            P = g @ P
        for g in slots[i+2:]:
            S = g @ S
        V = transpose(S) @ U @ S if i else transpose(J) @ U @ J
        c, d = (a, V @ b) if i else (a @ V, b)
        for j, (s, t) in enumerate(((a, b), (c, d))):
            u, v = Q @ s, t @ transpose(Q)
            target = U @ J if j else J
            diffs = [S @ v @ u @ P - target, v @ u - t @ s]
            z = b @ a
            if i:
                diffs += [u @ transpose(a) - Q,
                          (V @ z if j else z) @ transpose(u) - v]
            else:
                diffs += [transpose(v) @ b - Q,
                          transpose(v) @ (z @ V if j else z) - u]
            errors.extend(np.max(abs(diff)) for diff in diffs)
    assert max(errors) < 1e-12
    print("coupled pair cases", 3*n, "largest residual", float(max(errors)))


def multiply(x, y):
    c = [F(0)] * (len(x)+len(y)-1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            c[i+j] += a*b
    return c


def value(c, t):
    r = F(0)
    for a in reversed(c):
        r = r*t+a
    return r


def majorants():
    # Tiny exact grids. The ramp on [0,2] tapers to zero at 3/2.
    grid = [F(i, 16) for i in range(65)]
    d = 8
    ramp = [min(1, max(0, 3-4*F(i, d))) for i in range(d+1)]
    R = [sum(comb(d, i)*a*(t/2)**i*(1-t/2)**(d-i)
             for i, a in enumerate(ramp)) for t in grid]
    cases = 0
    for n in range(5):
        for nodes in combinations([F(201, 100), F(21, 10), F(3), F(10), F(101)], n):
            U = [1]
            V = [1]+[0]*(8*n)
            for a in nodes:
                U = multiply(U, [1, -1/a])
                for i in range(1, len(V)):
                    V[i] += V[i-1]/a
            assert value(V, F(1)) <= 2**n
            assert all(value(U, a) == 0 for a in nodes)
            for t, rt in zip(grid, R):
                uv = value(U, t)*value(V, t)
                if t <= 2:
                    assert 0 <= uv <= 1
                if t <= 1:
                    assert 1-uv <= F(2, 3)**(8*n)*4**n
                assert 1+(t-1)*(rt*uv)**2 >= min(1, t)
            cases += 1
    print("clip node sets", cases)
    for mask in range(64):
        nodes = [F(2**j) for j in range(6) if (mask >> j) & 1]
        alpha = 1+2*sum(1/a for a in nodes)
        u = [-1, 1-alpha, alpha]
        for a in nodes:
            u = multiply(u, [1, -2/a, 1/a**2])
        u[0] += 1
        assert u[:2] == [0, 0]
        p = u[2:]
        for z in nodes:
            assert value(p, z)*z*z == 1
        for z in grid:
            if z >= 1:
                assert value(p, z)*z*z >= 1
    print("binary node sets", 64)


if __name__ == "__main__":
    coupling(np.random.default_rng(631))
    majorants()
