"""Exact controls for all.md. No instance of the external graph is assumed."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def lg(n):
    return (n-1).bit_length()


def shifts(p, r):
    k = 3*r
    h = lg(k)
    assert len(p) == k and sum(p) == r
    C = 32*comb(k, 2)*(12*r+2)**2+2
    assert F(32, C) < F(1, 64*k*k)
    bad = set()
    for x in set(p):
        near = [(a, j) for j in range(3, h+1) for a in range(k+1)
                if abs(x*2**j - 1 - F(a, 4*k)) <= F(1, 16*k)]
        assert len(near) <= 1
        bad.update(a for a, j in near)
    assert len(bad) <= k
    shift = min(set(range(k+1))-bad)
    alpha = 1+F(shift, 4*k)
    bins = [[] for _ in range(h-1)]
    for i, x in enumerate(p):
        group = h-2
        for j in range(3, h+1):
            delta = F(1, 32*k*2**j)
            assert abs(x-alpha/2**j) >= 2*delta
            if x >= alpha/2**j and group == h-2:
                group = j-3
        bins[group].append(i)
    return bins, shift, C


def counts(N, m):
    return sum(comb(N, i) for i in range(min(N+1, m)))


def rate(p, r):
    bins, a, C = shifts(p, r)
    lengths = []
    for j, group in enumerate(bins, 3):
        q = sum(p[i] for i in group)
        N = len(group)
        m = 4*2**j
        if j == 3:
            size = counts(N, m)
            if N:
                assert min(p[i] for i in group)*m >= 4
        elif j == len(bins)+2:
            assert q <= F(5, 4)
            size = 2**N
        elif N >= 8*m:
            assert min(p[i] for i in group)*m >= 4 and q <= N*F(5, 32)
            size = counts(N, m)
            assert size*8**N <= 8**m*9**N and size**8 <= 2**(5*N)
            assert lg(size) <= N-q+1
        else:
            assert q <= 80
            size = 2**N
        lengths.append(lg(size))
    assert sum(lengths) <= 2*r+120*lg(6*r)
    return a, [len(B) for B in bins], lengths, C


def small(r):
    k = 3*r
    masks = list(combinations(range(k), r))
    laws = [[1]*len(masks), list(map(sum, masks)),
            [int(j < 4) for j in range(len(masks))],
            [int(j == 0) for j in range(len(masks))]]
    total = 0
    for weights in laws:
        p = [F(sum(t for A, t in zip(masks, weights) if i in A), sum(weights))
             for i in range(k)]
        groups, _, _ = shifts(p, r)
        a, ns, sizes, C = rate(p, r)
        assert ns == list(map(len, groups)) == sizes
        words = set()
        for bits in product((0, 1), repeat=sum(sizes)):
            start = 0
            W = set()
            for B, n in zip(groups, sizes):
                W.update(i for i, v in zip(B, bits[start:start+n]) if v)
                start += n
            words.add(frozenset(W))
        assert len(words) == 2**k
        total += len(words)
    print(r, total, 'small word slots')


def large():
    # Uniformly choose 448 labels from the first block, 64 from the
    # second, none from the third. Include both a large middle bin
    # and a large unrestricted last bin.
    r = 512
    p = [F(7, 8)]*512+[F(1, 10)]*640+[0]*384
    a, ns, sizes, C = rate(p, r)
    assert ns[:2] == [512, 640] and ns[-1] == 384
    checked = 0
    for N, q, m in [(512, 448, 32), (640, 64, 64)]:
        for t in range(m, N+1):
            pair = F(comb(t, 2)*q*(q-1), N*(N-1))
            single = F(t*q, N)
            assert pair-single >= 2
            assert pair-single > F(2*(comb(t, 2)+4*t), C)
            checked += 1
    # Finite-law marginal 1/8 exactly on the unshifted threshold.
    # Use 64 from the first block, 448 from the second.
    p = [F(1, 8)]*512+[F(7, 8)]*512+[0]*512
    shift, _, _, _ = rate(p, r)
    assert shift > 0
    print(r, checked, 'dense checks,', sizes, 'slot lengths, gap shift', shift)


def slot_fixture():
    # A small stand-in for the bit-interval bookkeeping only.
    # The cap three here is not used for any density inference.
    total = invalid = 0
    for ns in ((2, 3, 4), (3, 5, 1), (1, 7, 1), (0, 4, 5)):
        groups = [range(sum(ns[:j]), sum(ns[:j+1])) for j in range(3)]
        lists = [[tuple(S) for i in range(3) for S in combinations(B, i)]
                 for B in groups]
        ell = [lg(len(A)) for A in lists]
        words = set()
        for code in range(2**9):
            parts = [(code >> sum(ell[:i])) % 2**e for i, e in enumerate(ell)]
            if any(index >= len(A) for A, index in zip(lists, parts)):
                invalid += 1
                continue
            words.add(tuple(A[index] for A, index in zip(lists, parts)))
        assert words == set(product(*lists))
        total += len(words)
    print(total, 'grouped selections,', invalid, 'unused codes')


if __name__ == '__main__':
    small(3)
    small(4)
    large()
    slot_fixture()
