"""Exact small checks of the conditional walk. Rows of binary matrices are bit sets."""
from fractions import Fraction as F
from itertools import product
from math import prod


def parity(t):
    return (-1)**t.bit_count()


def apply(M, x):
    return sum(((r & x).bit_count() & 1) << i for i, r in enumerate(M))


def transpose(M):
    return tuple(sum(((r >> i) & 1) << j for j, r in enumerate(M))
                 for i in range(len(M)))


def rank(M):
    b = {}
    for r in M:
        while r:
            i = r.bit_length()-1
            if i not in b:
                b[i] = r
                break
            r ^= b[i]
    return len(b)


def full_test(n):
    q = 2**n
    layers = [[] for _ in range(n+1)]
    for M in product(range(q), repeat=n):
        layers[n-rank(M)].append(M)
    for j, mats in enumerate(layers):
        hits = 0
        power = 0
        for M in mats:
            # Terminal character sum is the constraint M v = e_1.
            t = sum(parity(v & 1) for v in range(q) if apply(M, v) == 1)
            if n < 4:
                assert q*t == sum(parity((u & apply(M, v)) ^ (u & 1) ^ (v & 1))
                                  for u, v in product(range(q), repeat=2))
            assert abs(t) == (2**j if 1 in {apply(M, v) for v in range(q)}
                              and 1 in {apply(transpose(M), v) for v in range(q)} else 0)
            hits += (t != 0)
            power += t*t
        assert F(hits, len(mats)) == F(2**(n-j)-1, q-1)**2
        assert power <= len(mats)
    return sum(map(len, layers))


def group_test():
    # Enumerate GL(4,2) and decompose the big cell as shear times triangular.
    cell = [0]*16
    count = 0
    start = (1, -1, 1, -1) + (0,)*12
    states = set()
    for g in product(range(16), repeat=4):
        if rank(g) != 4:
            continue
        count += 1
        A = tuple(r & 3 for r in g[:2])
        if rank(A) != 2:
            continue
        C = tuple(r & 3 for r in g[2:])
        indices = {apply(A, v): v for v in range(4)}
        M = transpose(tuple(apply(C, indices[1 << i]) for i in range(2)))
        cell[M[0]+4*M[1]] += 1
        for v in range(4):
            assert apply(C, v) == apply(M, apply(A, v))
        vec = [0]*16
        for v in range(16):
            vec[apply(g, v)] = start[v]
        assert sum(vec[4:8]) == sum(parity(v & 1) for v in range(4) if apply(C, v) == 1)
        states.add(tuple(vec))
    assert count == 20160 and set(cell) == {576}
    return count, sum(cell), len(states)


def weights(d):
    a = [F(1)]
    for k in range(d):
        a = [x-F(y, 8**k) for x, y in zip(a+[0], [0]+a, strict=True)]
    C = sum(a[::2])
    assert C == -sum(a[1::2]) == prod(1+F(1, 8**j) for j in range(1, d))
    for k in range(d):
        assert sum(x*8**(k*j) for j, x in enumerate(a)) == 0
    n = 32*d
    hit = [F(2**(n-3*j)-1, 2**n-1)**2 for j in range(d+1)]
    gap = sum(x*y for x, y in zip(a, hit, strict=True))/C
    assert gap > F(4, 5)
    for par in (0, 1):
        assert sum(abs(a[j])*hit[j]*64**j for j in range(par, d+1, 2)) <= C
    return float(gap)


if __name__ == "__main__":
    print("layer checks", sum(full_test(n) for n in [1, 2, 3, 4]))
    print("group, cell, states", group_test())
    print("clip gaps", [weights(d) for d in [1, 2, 4, 8, 16, 32]])
