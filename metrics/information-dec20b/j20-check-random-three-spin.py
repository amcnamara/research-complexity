"""Check all site-type histograms and fixed-disorder rival norms."""
from itertools import combinations, product
from math import comb, exp, log, prod
import numpy as np


def corner_score(cell):
    if sum(t >= 2 for t in cell) % 2:
        return 0
    # Original values may be set to 1 for the square.
    return sum(prod(-1 if t % 2 and flags[t//2] else 1 for t in cell)
               for flags in product(range(2), repeat=2)) ** 2


def types(n):
    triples = comb(n, 3)
    r = n//3
    v = triples/(16*n)**2
    moment, weight, total, number = 0., 0, 0, 0
    for a in range(n+1):
        for c in range(n+1-a):
            for d in range(n+1-a-c):
                f = n-a-c-d
                hist = [0]*a+[1]*c+[2]*d+[3]*f
                score = sum(corner_score(e) for e in combinations(hist, 3))
                assert score == 16*(comb(a, 3)+a*(comb(c, 2)+comb(d, 2)+comb(f, 2)))
                mult = comb(n, a)*comb(n-a, c)*comb(n-a-c, d)
                total += mult*score
                weight += mult
                moment += mult*exp(v*score/(2*triples))
                number += 1
    assert weight == 4**n and 2*total == 5*triples*weight
    bound = r*log(1+(5/32)*(exp(8*v/r)-1))
    assert log(moment/weight) <= bound+1e-12 <= 81*v/64
    return number


def masks(n):
    rng = np.random.default_rng(20261221)
    spins = np.array(list(product((-1., 1.), repeat=n)))
    size = len(spins)
    g = rng.normal(size=comb(n, 3))
    terms = np.array([np.prod(spins[:, e], axis=1)
                      for e in combinations(range(n), 3)])
    h = g @ terms / (16*n)
    p = np.exp(h)
    z = np.mean(p)
    p /= z
    # Choose signed fields, pair interactions and hard pins after seeing g.
    q = np.exp(spins @ g[:n] + np.roll(spins, 1, axis=1) @ g[-n:]
               + (spins * np.roll(spins, 1, axis=1)) @ g[:n])
    q *= np.all(spins[:, :2] == spins[h.argmax(), :2], axis=1)
    q /= np.mean(q)
    norms, rival, zeros = [], [], 0
    for mask in range(size):
        flip = np.arange(size) ^ mask
        order = [i for i in range(n) if mask & (1 << (n-i-1))]
        shape = (2**(n-len(order)), -1)
        order = [i for i in range(n) if i not in order] + order
        def mat(u):
            return u.reshape((2,)*n).transpose(order).reshape(shape)/np.sqrt(size)
        w = mat(np.sqrt(q*q[flip]))
        assert np.linalg.matrix_rank(w) <= 1
        zeros += int(not w.any())
        rival.append(np.sum(w*w))
        a = mat(np.exp((h+h[flip])/2))
        norms.append(np.linalg.svd(a, compute_uv=False))
    assert abs(np.mean(rival)-1) < 1e-10
    upper = np.mean([np.sum(t**4) for t in norms])**.25
    mid = np.sqrt(np.mean([t[0]**2 for t in norms]))
    assert z*np.mean(np.sqrt(p*q))**2 <= mid+1e-10 <= upper+2e-10
    return size, zeros


if __name__ == "__main__":
    print("histograms", sum(map(types, range(6, 13))))
    print("masks and zero masks", list(map(masks, range(6, 10))))
