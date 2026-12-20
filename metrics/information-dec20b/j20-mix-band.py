"""Replay: python3.13 -B metrics/information-dec20b/j20-mix-band.py"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import erf, log, sqrt

import numpy as np


def sign_words(n):
    return list(product((-1, 1), repeat=n))


def coupling(n, mode):
    """Exact joint law of a nonproduct X and fair U using fresh shared draws."""
    words = sign_words(n)
    weights = {}
    for x in words:
        if mode == 0:
            weights[x] = 1
        elif mode == 1:
            weights[x] = int(abs(sum(x)) <= 1)
        elif mode == 2:
            weights[x] = 2**(sum(x[i] == x[i+1] for i in range(n-1))+x[0]+1)
        else:
            weights[x] = int(abs(sum(x)) == n)
    prefix = defaultdict(int)
    for x in words:
        for i in range(n+1):
            prefix[x[:i]] += weights[x]
    law = {((), ()): Q(1)}
    bias_budget = Q(0)
    for _ in range(n):
        updated = defaultdict(Q)
        for (x, u), probability in law.items():
            p = Q(prefix[x+(1,)], prefix[x])
            bias_budget += probability*(2*p-1)**2
            for a, b in sign_words(2):
                weight = (min(p, Q(1, 2)) if b == 1 else max(0, p-Q(1, 2))) if a == 1 else (
                    max(0, Q(1, 2)-p) if b == 1 else min(1-p, Q(1, 2)))
                if weight:
                    updated[x+(a,), u+(b,)] += probability*weight
        law = updated
    xlaw, ulaw = defaultdict(Q), defaultdict(Q)
    energy = Q(0)
    matrix = [[(i*j+i+3*j) % 5-2 for j in range(n)] for i in range(3)]
    for (x, u), probability in law.items():
        xlaw[x] += probability
        ulaw[u] += probability
        energy += probability*sum(sum(a*(b-c) for a, b, c in zip(row, x, u))**2 for row in matrix)
    for x in words:
        assert xlaw[x] == Q(weights[x], prefix[()])
        assert ulaw[x] == Q(1, 2**n)
    d = max(0, n*log(2)+sum(float(p)*log(p) for p in xlaw.values() if p))
    f, l = np.linalg.norm(matrix), np.linalg.norm(matrix, 2)
    assert float(bias_budget) <= 2*d+1e-10
    assert energy <= 4*f*l*sqrt(2*d)+4*l*l*d+1e-9
    return len(law)


def record():
    # Two copied signs, repeated on 100 and 80 coordinates.
    data = np.repeat(np.array(sign_words(2)), [100, 80], axis=1)
    leaves = []
    def visit(rows):
        means = rows.mean(axis=0)
        _, s, v = np.linalg.svd(rows-means, full_matrices=False)
        t = s[0] / sqrt(len(rows))
        if t <= 8:
            leaves.append((len(rows)/4, means @ means))
            return
        bins = np.rint((rows-means) @ v[0])
        gain = h = 0.0
        for k in set(bins):
            child = rows[bins == k]
            p = len(child)/len(rows)
            h -= p*log(p)
            gain += p*np.linalg.norm(child.mean(axis=0)-means)**2
            visit(child)
        assert 4*h <= gain and gain >= t*t-.25-1e-8
    visit(data)
    h = -sum(p*log(p) for p, _ in leaves)
    e = sum(p*y for p, y in leaves)
    d = (180-2)*log(2)
    assert len(leaves) == 4 and 4*h <= e <= 2*(d+h)


def dense_masks():
    n = 7
    words = np.array(sign_words(n), dtype=np.int64)
    w = np.fromfunction(lambda i, j: (i+3*j+i*j) % 7+1, (n, n), dtype=int)
    w = np.triu(w, 1)
    w = w+w.T
    h = np.array([(-1)**j*(10**9+j) for j in range(n)])
    def score(u):
        return u @ h + ((u @ w)*u).sum(axis=1)//2
    mean = 0
    for mask in words:
        a, b = mask == 1, mask == -1
        cut = w[a][:, b]
        mean += (cut**2).sum()
        diff = ((words[:, a] @ cut)*words[:, b]).sum(axis=1)+words[:, b] @ h[b]
        assert np.array_equal(score(words)-score(words*mask), 2*diff)
    assert 4*mean == (w**2).sum()*len(words)
    return len(words)**2


def boundary():
    # For the central count, 2w/F=4 sqrt(2) gamma.
    assert erf(4*.23) < .9**2 < erf(4*.24)
    # Dense signed and nearly constant matrices have different stable ranks.
    h = np.ones((1, 1), dtype=int)
    for _ in range(7):
        h = np.block([[h, h], [h, -h]])
    h = h-np.diag(np.diag(h))
    def sr(a):
        return (np.linalg.norm(a)/np.linalg.norm(a, 2))**2
    assert sr(h) > 100
    assert sr(np.ones((128, 128))-np.eye(128)) < 2
    print('stable ranks', sr(h), sr(np.ones_like(h)-np.eye(128)))


if __name__ == '__main__':
    print('positive atoms', sum(coupling(n, mode) for n in range(2, 7) for mode in range(4)))
    record()
    print('record leaves', 4, 'dense mask identities', dense_masks())
    boundary()
