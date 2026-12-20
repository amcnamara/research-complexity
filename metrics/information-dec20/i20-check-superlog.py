"""Independent finite controls for the two-path transfer. Requires NumPy."""
from itertools import combinations, product
from random import Random
import numpy as np


def steering():
    # Rank-two support in a three-dimensional memory. Filter to a rare
    # outcome which makes the reference maximally entangled on that support.
    r = 2.**50
    root = np.diag([r, 1.])/np.hypot(r, 1.)
    emb = np.eye(3)[:, :2]
    filt = np.diag([1/r, 1., 1.])
    psi = (emb @ root).ravel()
    rare = np.kron(filt, np.eye(2)) @ psi
    p = rare @ rare
    assert abs(p*(r*r+1)-2) < 1.e-14
    vec = np.array([1., 1j, 0.])/np.sqrt(2)
    effect = np.outer(vec, vec.conj())
    complete = np.zeros((2, 2), complex)
    wrong = error = 0.
    for x, w in product((-1, 1), repeat=2):
        c = np.array([[1, 0], [.6j*x, .8*w]])
        u = emb @ root @ c
        d = c.conj() @ c.T
        complete += d/4
        for y in (-1, 1):
            phase = np.diag([1, y, 1])
            post = phase @ filt @ u
            direct = np.trace(effect @ post @ post.conj().T).real / p
            v = np.kron(phase, np.eye(2)) @ rare/np.sqrt(p)
            delayed = np.linalg.norm(np.kron(effect, c.T) @ v)**2
            bad = np.linalg.norm(np.kron(effect, c.conj().T) @ v)**2
            error = max(error, abs(direct-delayed))
            wrong = max(wrong, abs(direct-bad))
    assert np.linalg.norm(complete-np.eye(2)) < 1.e-14
    assert error < 1.e-14 and wrong > .59
    print("rare probability, steering error, wrong transpose", p, error, wrong)


def shear():
    for m in (2, 4, 8):
        masks = range(1 << m)
        def orbit(a):
            return {((a << k) | (a >> (m-k))) & ((1 << m)-1) for k in range(m)}
        def degree(a):
            return (a ^ (a >> (m//2))) & 1
        def sign(a, word):
            return (-1)**((a & word).bit_count())
        for a in masks:
            if len(orbit(a)) < m:
                assert all(degree(b) == 0 for b in orbit(a))
            for w in range(0, 1 << m, 2):
                assert sign(a, w ^ 1 ^ (1 << (m//2))) == sign(a, w)*(-1)**degree(a)
        print(m, "slots checked", len(masks)*(1 << (m-1)), "character pairs")


def graph():
    n = 16
    first = list(range(n))
    rng = Random(312047)
    shores = range(1 << n)
    def mask(order, s):
        return sum((((s >> a) ^ (s >> b)) & 1) << i
                   for i, (a, b) in enumerate(zip(order, order[1:])))
    danger = [(s, mask(first, s).bit_count()) for s in shores
              if n//4 <= s.bit_count() <= n//2 and mask(first, s).bit_count() <= 4]
    for _ in range(500):
        second = rng.sample(first, n)
        if all(w+mask(second, s).bit_count() > 4 for s, w in danger):
            break
    else:
        raise AssertionError("no small example found")
    def cut(s):
        return mask(first, s) | (mask(second, s) << (n-1))
    def phase(s):
        return (-1)**((s & 0b10101).bit_count())
    functional = {cut(s): phase(s) for s in shores if s.bit_count() < n//4}
    assert sum(1-phase(1 << v)*functional[cut(1 << v)] for v in first) == 0
    low = [sum(1 << e for e in a)
           for k in range(3) for a in combinations(range(2*n-2), k)]
    def residual(a):
        # Integrate along the first path with vertex zero excluded.
        s = 0
        for i in range(n-1):
            s |= (((s >> i) ^ (a >> i)) & 1) << (i+1)
        return a ^ cut(s)
    groups = {}
    for a in low:
        groups.setdefault(residual(a), []).append(a)
    coeff = {a: rng.randrange(-5, 6) for a in low}
    squares = sum(sum(coeff[a]*functional[a ^ row[0]] for a in row)**2
                  for row in groups.values())
    direct = sum(coeff[a]*coeff[b]*functional.get(a ^ b, 0) for a in low for b in low)
    assert squares == direct > 0
    for row in groups.values():
        for a, b in product(row, repeat=2):
            assert functional[a ^ b] == functional[a ^ row[0]] * functional[b ^ row[0]]
    print("second path", second, "masks, classes, moment", len(low), len(groups), squares)


if __name__ == "__main__":
    steering()
    shear()
    graph()
