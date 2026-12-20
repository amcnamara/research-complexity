"""Population sibling Gram replay and exact linked-view check."""
from fractions import Fraction as R
from itertools import product
from math import log

import numpy as np


def views(d):
    def cond(b, i, y):
        return R(1, 2) + b*(2*y-1)*R(d[i], 16)
    law = {}
    for y, yy, j, z in product(range(2), range(2), range(4), range(2)):
        law[y, yy, j, z] = sum(
            cond(b, i, y)*cond(b, i, yy)*cond(b, j, z)/32
            for b, i in product((-1, 1), range(4)))
    assert sum(law.values()) == 1
    gradient = -sum(log(2*cond(b, i, 1)) for b, i in product((-1, 1), range(4)))/8
    return law, gradient


def draw_pairs(p, t, count, rng):
    """One suffix sibling on a new original. For small controls only."""
    grid = p.reshape(1 << t, -1)
    prefix = rng.choice(len(grid), size=count, p=grid.sum(1))
    rows = grid[prefix]
    cdf = rows.cumsum(1)/rows.sum(1)[:, None]
    return [(cdf < rng.uniform(size=(count, 1))).sum(1) for _ in range(2)]


def train(p, n, empirical=False):
    rng = np.random.default_rng(109)
    tests = np.ones((1, 1))
    b = np.ones((1, 1))
    peak = 1.
    sizes = []
    for t in reversed(range(n)):
        old = np.kron(np.eye(2), tests)
        letter_b = np.kron(np.eye(2), b)
        table = p.reshape(1 << t, -1)
        prefix = table.sum(1)
        rows = table/prefix[:, None]

        def gram(g):
            if empirical:
                x, y = draw_pairs(p, t, 40000, rng)
                A = g[x].T@g[y]/len(x)
                return (A+A.T)/2
            # Population frequencies of a pair of independent suffixes.
            K = rows.T@(prefix[:, None]*rows)
            return g.T@K@g

        tests = np.empty((len(old), 0))
        if t == 0:
            tests = np.ones((len(old), 1))
        else:
            for _ in range(60):
                blocks = gram(np.column_stack((old, tests)))
                B = blocks[:old.shape[1], :old.shape[1]]
                C = blocks[:old.shape[1], old.shape[1]:]
                witness = C@C.T-2*B
                eig, vec = np.linalg.eigh(witness)
                if eig[0] > (-.07 if empirical else -1e-8):
                    break
                signs = np.where(vec[:, 0]@B@letter_b >= 0, 1., -1.)
                tests = np.column_stack((tests, signs))
            else:
                raise AssertionError("did not reach coverage")
        sizes.append(tests.shape[1])
        if not empirical:
            true_map = np.sqrt(prefix)[:, None]*rows
            frame = true_map@tests
            rank = np.linalg.matrix_rank(true_map)
            assert np.linalg.svd(frame, compute_uv=False)[rank-1] >= 1-1e-6
        blocks = gram(np.column_stack((tests, old)))
        k = tests.shape[1]
        G, J = blocks[:k, :k], blocks[:k, k:]
        M = np.linalg.solve(G+np.eye(k)*(.04 if empirical else 1e-9), J)
        b = M@letter_b
        peak = max(peak, np.linalg.norm(b, axis=0).sum())
    return sizes, peak, np.abs(p-b[0]).sum()


def parity(n):
    return np.array([1+.8*(-1)**((x & 45).bit_count()) for x in range(2**n)])/(2**n)


def transport(p, n):
    worst = 0.
    count = 0
    rng = np.random.default_rng(75)
    for i in range(n):
        rank = np.linalg.matrix_rank(p.reshape(2**i, -1))
        for j in range(i+1, n+1):
            t = p.reshape(2**i, 2**(j-i), -1)
            pi = t.sum((1, 2))
            block = t.sum(2)
            for _ in range(12):
                h = (t@rng.normal(size=t.shape[-1]))/block
                norm = np.sqrt((block*h*h).sum())
                pooled = np.linalg.norm(block*h/np.sqrt(pi[:, None]), axis=0).sum()
                worst = max(worst, pooled/norm)
                assert pooled <= np.sqrt(rank)*norm+1e-12
                count += 1
    return count, worst


if __name__ == "__main__":
    a, g = views((1, -1, 7, -7))
    b, h = views((5, -5, 5, -5))
    assert a == b and g-h > .1
    print("linked cells", len(a), "gradient gap", g-h)
    p = parity(6)
    print("transport checks, largest ratio", transport(p, 6))
    print("population parity", train(p, 6))
    print("paired samples", train(p, 6, True))
    mix = np.zeros(64)
    for i in range(3):
        component = np.ones(1)
        for j in range(6):
            s = .82 if i == j % 3 else .18
            component = np.kron(component, (s, 1-s))
        mix += component/3
    print("population mixture", train(mix, 6))
