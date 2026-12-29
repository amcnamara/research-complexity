"""Finite controls for adaptive probes, erasing a basis and hiding copies."""

from itertools import combinations, product
from math import isqrt


def dot(x, y):
    return (x & y).bit_count() % 2


def path(tree, mask):
    queried = []
    while isinstance(tree, tuple):
        i, no, yes = tree
        queried.append(i)
        tree = yes if mask >> i & 1 else no
    return queried, tree


def tiny():
    # Seven nonzero vectors of a three-space. Every ordered pair test
    # has two witnesses. After one deletion each plane still has a basis.
    planes = {x: tuple(i for i in range(7) if not dot(x, i+1)) for x in range(1, 8)}
    rows = [tuple(r+1 for r in plane[:2]) for plane in planes.values()]
    checked = sharp = 0
    for x, plane in planes.items():
        for erased in range(7):
            a, b = [i+1 for i in plane if i != erased][:2]
            assert {a, b, a ^ b} == {i+1 for i in plane}
            checked += 1
        for erased in combinations(plane, 2):
            assert len(set(plane)-set(erased)) == 1
            sharp += 1
    # Adaptive second read after a distinct fixed permission. Two planes
    # selected as the bank at the reached leaf, arbitrary unused children.
    cases = 0
    for i, j, r, s, answer in product(range(7), range(7), rows, rows, (0, 1)):
        bank = [r, s]
        tree = (7, (i, bank, []), (j, bank, []))
        artificial = answer << 7
        reads, chosen = path(tree, artificial)
        assert chosen == bank
        common = set([*r, r[0] ^ r[1]]) & set([*s, s[0] ^ s[1]])
        for x in common:
            a, b = [l for l in planes[x] if l not in reads][:2]
            for sign in (0, 1):
                mask = artificial | 1 << a | 1 << b | 1 << (8+sign)
                assert path(tree, mask) == (reads, chosen)
                for first, second in chosen:
                    image = {(dot(first, v), dot(second, v))
                             for v in (0, a+1, b+1, (a+1) ^ (b+1))}
                    assert len(image) < 4
                cases += 1
    return checked, sharp, cases


def copies():
    # Three inner inputs, three replicas each, two probes.
    trials = 0
    for Q in combinations(range(9), 2):
        reps = [next(i for i in range(j, j+3) if i not in Q) for j in (0, 3, 6)]
        for mask in range(8):
            big = sum(1 << i for j, i in enumerate(reps) if mask >> j & 1)
            assert not any(big >> i & 1 for i in Q)
            assert sum((big >> i & 1) << j for j, i in enumerate(reps)) == mask
            trials += 1
    # A direct read of an unreplicated variable separates the two words.
    assert path((0, 0, 1), 0)[1] != path((0, 0, 1), 1)[1]
    return trials


def budgets():
    checks = small = 0
    for ell in (64, 100, 257, 512):
        for P in (2**ell, 2**ell+16, 2**(ell+1)-16):
            M, d = 16*P, P//64
            K = M-2*d
            assert 2*M-K-22*d >= M-P
            for g in (25, ell//2, ell):
                levels = []
                for j in range(12, ell):
                    size = 256 << j
                    copies = d//(16*size*(j+1)**2)
                    if copies:
                        levels.append((size, copies, min(g-9, j+4)))
                assert sum((2*u+1)*r for u, r, _ in levels) <= d//2
                for q in (0, isqrt(d), d//(1 << 40)):
                    valid = [item for item in levels if item[1] > q]
                    if not valid:
                        assert d < (q+1)*16*(256 << 12)*13**2
                        small += 1
                        continue
                    size, r, h = max(valid)
                    b = g-h
                    assert 16 <= h <= g and q+2*g <= d
                    assert size+2*h+d-size-b <= d+2*g-2
                    for y, z in product((size, size+h-1), (h, 7*h)):
                        rank = K+d-1+1+d-size-b+y-z
                        w = K+d-1+1+d-size-b+b+y
                        assert M <= w < M+g and g <= w-rank <= 7*g
                        assert rank >= M-7*g
                        checks += 1
    return checks, small


if __name__ == "__main__":
    print("surviving, defeated by two erasures, adaptive completions", tiny())
    print("whole-copy completions", copies())
    print("scaling endpoints, below first whole-copy scale", budgets())
