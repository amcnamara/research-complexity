"""Finite exact controls for the edge tables, overlap charge and its escape."""
from collections import Counter
from itertools import product
from math import comb


def neg(x):
    return tuple(-t for t in x)


def letters(r):
    return list(product((-1, 1), repeat=r))


def table(r):
    patterns = letters(r)
    ref = (1,)*r
    exceptional = {ref, neg(ref)}
    count = extra = 0
    for x, y in product(patterns, repeat=2):
        # The first coordinate one fixes the scale of any one-label answer.
        forced = (1,)+x+y
        assert forced[0] == 1
        first = {(x, ref): 1, (x, neg(ref)): 1}
        if y in exceptional:
            pieces = [tuple(-v if i % 3 == g else v for i, v in enumerate(y))
                      for g in range(3)]
            extra += 1
        else:
            pieces = [y]
        assert tuple(map(sum, zip(*pieces))) == y
        second = {}
        for z in pieces:
            assert z not in exceptional
            second[ref, z] = 1
            second[ref, neg(z)] = -1
        assert len(second) == 2*len(pieces)
        assert first.keys().isdisjoint(second)
        both = first | second
        assert len(both) <= 8
        # Coefficients have common denominator two.
        recovered = [sum(c*((1,)+a+b)[j] for (a, b), c in both.items())
                     for j in range(1+2*r)]
        assert recovered == [2*t for t in forced]
        # Test the common change of basis to binary grid requests, both signs.
        for sign in (-1, 1):
            word = tuple(sign*t for t in forced)
            a = (word[0],)+tuple((t+word[0])//2 for t in word[1:])
            grid = tuple(sign*t for t in a)
            assert grid[0] == 1 and set(grid) <= {0, 1}
            assert (grid[0],)+tuple(2*t-grid[0] for t in grid[1:]) == forced
        count += 1
    print('table width, pairs, exceptional words', r, count, extra)


def trim():
    n = 0
    # Four event names and an erasure on each of up to seven incident slots.
    for r in range(1, 8):
        for marks in product(range(-1, 4), repeat=r):
            w = Counter(marks)
            loss = w.pop(-1, 0)
            m = r-loss
            cross = (m*m-sum(t*t for t in w.values()))//2
            if 2*m < r:
                assert m <= loss
            else:
                assert r*(m-max(w.values())) <= 4*cross
            n += 1
    print('incidence partitions including erasures', n)


def graphs():
    # For four vertices take all four shifts as permutations. Count repeated
    # labels as distinct slots. Every cut has one directed edge per ordered pair.
    n = 4
    edges = [(v, (v+t) % n) for v in range(n) for t in range(n)]
    checks = 0
    for states in product(range(3), repeat=n):
        a = {i for i, z in enumerate(states) if z == 1}
        b = {i for i, z in enumerate(states) if z == 2}
        assert sum(i in a and j in b for i, j in edges) == len(a)*len(b)
        checks += 1
    # Exact generating function for the hits of a fixed set against a
    # uniform permutation. Compare to the product bound used in the proof.
    trials = 0
    for N in range(2, 15):
        for k in range(1, N+1):
            for l in range(1, N+1-k):
                numerator = sum(comb(l, j)*comb(N-l, k-j)*2**(k-j)
                                for j in range(min(k, l)+1))
                assert numerator*N**k <= comb(N, k)*(2*N-l)**k
                trials += 1
    print('cuts and permutation moments', checks, trials)


def charges():
    # On one fixed vertex pattern split both incidence lists in all ways.
    # The sets on opposite sides can name the same event. Exclude that diagonal.
    choices = list(product(range(3), repeat=4))
    cases = 0
    for a, b in product(choices, repeat=2):
        # Equal names represent one event only when the corresponding sets agree.
        x = [{i for i, t in enumerate(a) if t == j} for j in range(3)]
        y = [{i for i, t in enumerate(b) if t == j} for j in range(3)]
        y = [next((z for z in x if z == t), t) for t in y]
        hits = sum(len(s & t) for s, t in product(x, y) if s != t)
        # Integer charges in units of 1/24, uniform law on eight words.
        for side in (x, y):
            assert sum(map(len, side)) == 4
        for i in range(13):
            left = [i*len(s) for s in x]
            right = [(12-i)*len(t) for t in y]
            if all(24*len(s & t) <= left[j]*len(t)+right[k]*len(s)
                   for j, s in enumerate(x) for k, t in enumerate(y) if s != t):
                assert 24*hits <= 4*(sum(left)+sum(right))
                cases += 1
    assert cases
    print('valid crossing ledgers', cases)


def costs():
    tests = 0
    for n in (17, 31, 32, 33, 127, 128, 129, 2**21, 2**60):
        u = 2*n
        r = u.bit_length()-3
        N = (u-1)//r
        assert 4*n**3 + r*N*2**(2*r) <= u**3
        for a0, a in product((0, 1, n**4-1, n**4, u**4-1), repeat=2):
            for v in (a0, 2*a-a0):
                hi, lo = divmod(abs(v), n**4)
                assert hi < n**4 and abs(v) == hi*n**4 + lo
                tests += 1
    print('signed digit boundaries', tests)


if __name__ == '__main__':
    for b in (3, 4, 5):
        table(b)
    trim()
    graphs()
    charges()
    costs()
