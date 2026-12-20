"""Finite algebra and numerical controls. No optimization over phases."""
from fractions import Fraction as F
from itertools import product, permutations
from math import sqrt

import numpy as np


def law(x, y):
    p = F(1, 2**(1+sum(x)))
    return (p if y else 1-p) / 2**len(x)


def verify_blocks():
    cells = restrictions = 0
    for m in range(1, 9):
        total = 0
        for x in product((0, 1), repeat=m):
            a = d = F(1, 2)
            for bit in x:
                if bit:
                    a, d = a/4, d/2 + a/4
                else:
                    a, d = a/2, d/2
            for y in (0, 1):
                assert (a if y else d) == law(x, y) > 0
                total += law(x, y)
                cells += 1
        assert total == 1
        for prefix in product((0, 1), repeat=m-2 if m >= 2 else 0):
            if m == 1:
                break
            L, H = [], []
            for b in (0, 1):
                u, v = (law(prefix+(b,j), 0) for j in (0, 1))
                L.append(2*v-u)
                H.append(2*(v-u))
                assert L[-1]-H[-1] == u
            assert L[0] == L[1] and H[0] == 2*H[1] > 0
            # The classical survival update has the desired readouts,
            # but after enough inverse steps the dead mass is negative.
            a, d = H[1], L[1]-H[1]
            for _ in range(sum(prefix)+3):
                a, d = 2*a, d-a
            assert d < 0 and a+d == L[1]
            restrictions += 1
    print("dyadic cells", cells, "readout and inverse controls", restrictions)


def interval_rank():
    # W=2, K=5. At each of 49 positions choose identity or the given
    # second integer matrix. It is invertible or rank one, always positive.
    # Any product stays nonzero and has rank one iff a singular factor occurs.
    full = np.array([[2, 1], [1, 2]], dtype=object)
    singular = np.array([[1, 2], [2, 4]], dtype=object)
    eye = np.eye(2, dtype=object)

    def rank(mat):
        assert mat.any()
        return 1 + int(mat[0, 0]*mat[1, 1] != mat[0, 1]*mat[1, 0])

    cases = [set(), set(range(49)), {9, 19, 29, 39}]
    cases.extend({i} for i in range(49))
    cases.extend(set(range(i, 49, 5)) for i in range(5))
    tests = 0
    for singular_sites in cases:
        matrices = [singular if j in singular_sites else full for j in range(49)]

        def minimizer(lo, size):
            out = eye
            for a in matrices[lo:lo+size]:
                out = a @ out
            return out

        lo, size = 0, 49
        while True:
            r = rank(minimizer(lo, size))
            child = (size+1)//5 - 1
            assert child >= 1
            parts = [minimizer(lo+i*(child+1), child) for i in range(5)]
            if all(rank(a) == r for a in parts):
                break
            lo += next(i for i, a in enumerate(parts) if rank(a) > r)*(child+1)
            size = child
        for i in range(4):
            for b in (eye, matrices[lo+(i+1)*(child+1)-1]):
                assert rank(parts[i+1] @ b @ parts[i]) == r
                tests += 1
    print("rank plateau transfer tests", tests)


def order_check():
    # Two copies of the 3-site law, with arbitrary ordering and a
    # complex amplitude sampled at a two-dimensional bond.
    rng = np.random.default_rng(609)
    letters = np.array(list(product((0, 1), repeat=6)))
    data = rng.normal(size=(6, 2, 2, 2)) + 1j*rng.normal(size=(6, 2, 2, 2))
    amp = np.array([(np.linalg.multi_dot([data[j, x] for j,x in enumerate(w)]))[0,0]
                    for w in letters])
    amp /= np.linalg.norm(amp)
    target = np.array([sqrt(float(law(tuple(map(int, w[:2])), int(w[-1]))))
                       for w in letters[:8, -3:]]).reshape(2,2,2)
    sigma = max(np.linalg.svd(np.moveaxis(target,j,0).reshape(2,4),
                             compute_uv=False)[0] for j in range(3))
    assert sigma < 1
    both = np.multiply.outer(target, target)
    disjoint = crossing = 0
    for order in permutations(range(6)):
        intervals = [(min(order.index(i) for i in group),
                      max(order.index(i) for i in group)) for group in ((0,1,2), (3,4,5))]
        cut = min(e for _,e in intervals)
        if all(lo < cut <= hi for lo,hi in intervals):
            root = both.transpose(order).reshape((2**cut, -1))
            assert np.linalg.svd(root, compute_uv=False)[0] <= sigma**2 + 1e-12
            a = amp.reshape(root.shape)
            assert np.linalg.matrix_rank(a) <= 2
            assert (abs(a)*root).sum() <= sqrt(2)*sigma**2
            crossing += 1
        else:
            assert sorted(intervals) == [(0,2), (3,5)]
            disjoint += 1
    print("permutations", disjoint, crossing, "split norm", sigma)


def vector_controls():
    rng = np.random.default_rng(2571)
    for _ in range(100):
        D = rng.normal(size=(13, 3)) + 1j*rng.normal(size=(13, 3))
        D[:,2] = D[:,1]  # singular future
        cols = rng.normal(size=(3, 8)) + 1j*rng.normal(size=(3, 8))
        val, basis = np.linalg.eigh(D.conj().T @ D)
        square = (basis * np.sqrt(np.maximum(0, val))) @ basis.conj().T
        u = (abs(D@cols)**2).sum(axis=0)
        v = (abs(square@cols)**2).sum(axis=0)
        assert np.max(abs(u/u.sum()-v/v.sum())) < 1e-12
    # Integer coefficients give exact normalization even after many blocks.
    column = np.array([1, 0, 0, 0], dtype=object)
    norm = 1
    for _ in range(64):
        a, b, c = map(int, rng.integers(0, 8, size=3))
        R = np.array([[a,-b,c,0], [b,a,0,c], [-c,0,a,b], [0,-c,-b,a]], dtype=object)
        column = R @ column
        norm *= a*a + b*b + c*c
        assert norm > 0 and column @ column == norm
    print("100 singular futures and 64 norm-preserving products")


if __name__ == "__main__":
    verify_blocks()
    interval_rank()
    order_check()
    vector_controls()
