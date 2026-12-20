"""Exact local sibling moments and inverse-product dual tests."""
from fractions import Fraction as F
from itertools import product

import numpy as np


def verify():
    n = 4
    I = np.eye(n, dtype=int).astype(object)*F(1)
    H = np.array([[1, 1, 1, 1], [1, -1, 1, -1],
                  [1, 1, -1, -1], [1, -1, -1, 1]], dtype=object)*F(1, 2)
    R = I.copy()
    R[:2, :2] = np.array([[3, -4], [4, 3]], dtype=object)*F(1, 5)
    S = I.copy()
    S[1, 1] = -1
    A = [(I, R), (H, H), (S, I), (R, S)]
    alpha = F(1, n**2)
    count = 0
    for pair in A:
        for O in pair:
            assert np.array_equal(O.T@O, I)
            # Conditional mean of the suffix probe after the letter.
            for x in list(I)+list(-I):
                y = O@x
                observed = np.zeros(n, dtype=object)
                for j, z in product(range(n), (-1, 1)):
                    prob = (1+z*y[j]/2)/(2*n)
                    observed += prob*z*I[j]
                assert np.array_equal(observed, alpha*2*y)
                count += 1
        # Empirical population of prefix coordinates has identity Gram.
        X = 2*np.vstack((I, -I))
        local = np.hstack((X*alpha, *(X@O.T*alpha/2 for O in pair)))
        factor = np.hstack((I*alpha, *(O.T*alpha/2 for O in pair)))
        assert np.array_equal(local.T@local/(2*n), factor.T@factor)
    # Exact dual value and every equation on full paths.
    value = F(0)
    checked = 0
    for j, z in product(range(n), (-1, 1)):
        v = z*I[j]
        value += v@(v*alpha/2)
        for bits in product(range(2), repeat=len(A)):
            h = v.copy()
            for ops in reversed(A):
                choices = [O.T@h for O in ops]
                assert np.array_equal(sum(O@u for O, u in zip(ops, choices))/2, h)
                h = choices[bits[0]]
                bits = bits[1:]
                assert h@h == 1
                checked += 1
    assert value == F(1, n)
    return count, checked, value


def spread():
    H = np.array([[1]])
    for _ in range(4):
        H = np.kron(H, [[1, 1], [1, -1]])
    signs = np.array(list(product((-1, 1), repeat=16)), dtype=int)
    for x in [np.ones(16, dtype=int), np.arange(16), np.arange(16)**2]:
        y = (signs*x)@H
        m = int(x@x)
        assert np.all((y*y).sum(0) == len(signs)*m)
        fourth = sum(int(z)**4 for z in y[:, 0])
        assert fourth <= 3*len(signs)*m**2
        good = ((2*y*y > m).sum(1)*24 >= 16)
        assert good.sum()*24 >= len(signs)
    return len(signs)


if __name__ == "__main__":
    print("conditional moments, dual steps, objective", verify())
    print("Walsh sign patterns per input", spread())
