"""Numerical controls for formulas.md and exact controls for cylinders.md."""

from itertools import product
from math import ceil, pi, sin, sqrt
from cmath import exp

import numpy as np


def trees(n):
    if n == 1:
        yield None
    for i in range(1, n):
        for l, r, a in product(trees(i), trees(n-i), (0, 1)):
            yield i, l, r, a


def witness(tree, x):
    if tree is None:
        return x[0], [1]
    i, l, r, conj = tree
    n = len(x)
    a, u = witness(l, x[:i])
    b, v = witness(r, x[i:])
    answer = a & b if conj else a | b
    both = answer == conj
    power = .25 if both else -.25
    left = both or a == answer
    right = both or not left
    return answer, ([left * (i/n)**power*t for t in u] +
                    [right * ((n-i)/n)**power*t for t in v])


def projection(n):
    count = pairs = 0
    worst = 0
    for tree in trees(n):
        data = {x: witness(tree, x) for x in product((0, 1), repeat=n)}
        rows = []
        W = sqrt(n)
        m = ceil(32*W)
        for y, (p, v) in data.items():
            assert sum(t*t for t in v) <= W+1e-10
            if p:
                continue
            rows.append([1/(4*sqrt(W))] +
                        [t*(c != b) for b, t in zip(y, v) for c in (0, 1)])
            for x, (q, u) in data.items():
                if q:
                    val = sum(t*s for a, b, t, s in zip(x, y, u, v) if a != b)
                    assert abs(val-1) < 1e-10
                    pairs += 1
        _, sigma, right = np.linalg.svd(np.array(rows), full_matrices=True)
        kernel = right[np.count_nonzero(sigma > 1e-10):]
        proj = np.einsum("ri,rj->ij", kernel, kernel)
        for x, (answer, _) in data.items():
            idx = [0] + [2*i+1+c for i, c in enumerate(x)]
            eig, vec = np.linalg.eigh(proj[np.ix_(idx, idx)])
            assert min(eig) > -1e-10 and max(eig) < 1+1e-10
            val = 0
            for a, t in zip(eig, vec[0, :]):
                theta = np.arccos(np.clip(a, 0, 1))
                p = 1 if a > 1-1e-10 else (sin(m*theta)/(m*sin(theta)))**2
                val += t*t*p
            assert (val >= 16/17-1e-8 if answer else val <= 1/16+1e-8)
            count += 1
            worst = max(worst, abs(answer-val))
    return pairs, count, worst


def cancellation():
    count = 0
    for d, n in ((2, 1), (2, 2), (3, 1), (3, 2), (4, 1), (5, 1)):
        total = 0
        for z in product((0, 1), repeat=2*n*d):
            # Compute corner parity and the row factorization independently.
            a = sum(all(z[2*(i*d+j)+c] for j, c in enumerate(choice))
                    for choice in product((0, 1), repeat=d) for i in range(n))
            b = sum(all(z[2*t] != z[2*t+1] for t in range(i*d, (i+1)*d))
                    for i in range(n))
            assert (a-b) % 2 == 0
            total += (-1)**a
            count += 1
        assert total == (1-2**(1-d))**n * 2**(2*n*d)
    return count


def residues():
    count = 0
    for bound in range(1, 33):
        M = 2*bound+1
        omega = exp(2j*pi/M)
        coeff = [sum(omega**(-i*j) for i in range(1, bound+1))/M
                 for j in range(M)]
        for j in range(1, M):
            assert abs(coeff[j]) <= 1/(2*min(j, M-j))+1e-9
        for x in range(-bound, bound+1):
            val = sum(a*omega**(x*j) for j, a in enumerate(coeff))
            assert abs(val-(x > 0)) < 1e-9
            count += 1
    return count


if __name__ == "__main__":
    print("cross sums, projection values, largest numerical error", projection(4))
    print(cancellation(), "corner products")
    print(residues(), "Fourier inversions")
