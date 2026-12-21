"""Finite checks for emitter order. Run with Python 3.13 and NumPy."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb
import random
import numpy as np


def midpoint(m, s, first):
    n = 8*m*s
    x = [int(j in first) for j in range(n)]
    assert sum(x) == n//2
    sizes = [sum(x[j:j+s]) for j in range(0, n, s)]
    crossing = [j for j in range(n-1) if x[j] != x[j+1]]
    split = len(sizes)-sizes.count(s)-sizes.count(0)
    assert split <= len(crossing)
    if len(crossing) >= m:
        parity = [sum(j % 2 == b for j in crossing) for b in (0, 1)]
        assert 2*max(parity) >= m
        return "matching"
    # Compare the product count with directly testing all choices.
    good = sum({a, b} == {0, s} for a, b in combinations(sizes, 2))
    assert good == sizes.count(s)*sizes.count(0)
    assert good >= 9*m*m
    assert F(good, 3*comb(8*m, 2)) >= F(1, 12)
    return "split" if split else "intact"


def slot_tests():
    rng = random.Random(883)
    outcomes = []
    for m, s in ((1, 2), (2, 1)):
        for first in combinations(range(16), 8):
            outcomes.append(midpoint(m, s, set(first)))
    for m in range(3, 14):
        s = 3
        n = 8*m*s
        for _ in range(20):
            start = rng.randrange(n//2)
            outcomes.append(midpoint(m, s, set(range(start, start+n//2))))
            outcomes.append(midpoint(m, s, set(rng.sample(range(n), n//2))))
    for kind in ("matching", "intact", "split"):
        assert outcomes.count(kind)
        print(kind, outcomes.count(kind))


def interval_tests():
    total = 0
    for perm in permutations(range(8)):
        intervals = [(perm[2*i], perm[2*i+1]) for i in range(4)]
        if any(a>b for a,b in intervals):
            continue
        peak = max(sum(a <= j < b for a,b in intervals) for j in range(7))
        keep = []
        while intervals:
            a, b = min(intervals, key=lambda z: z[1])
            keep.append((a,b))
            after = []
            gone = 0
            for c,d in intervals:
                if c <= b:
                    assert c <= b <= d
                    gone += 1
                else:
                    after.append((c,d))
            assert gone <= peak
            intervals = after
        assert all(b < c for (_, b), (c, _) in zip(keep, keep[1:]))
        assert peak*len(keep) >= 4
        total += 1
    print("interval orders", total)


def flags():
    for m in range(1, 10):
        # One designated mode among three at each copy.
        count = [z.count(0) for z in product(range(3), repeat=m)]
        for t in (F(1,2), F(1, (9*m+1)**20)):
            weighted = sum(comb(m,k)*2**(m-k)*(1-t)**k for k in range(m+1))
            assert weighted == sum((1-t)**k * count.count(k) for k in range(m+1))
            assert weighted / 3**m == (1-t/3)**m
    print("flag averages", 18)


def rank_tests():
    rng = np.random.default_rng(2012)
    checks = 0
    for flag in combinations(range(6), 2):
        # An arbitrary complex train with two physical values and two private
        # environment values per site. Test fixed flags at all enlarged cuts.
        v = np.ones((1,1))
        for k in range(6):
            d = 1 if k == 5 else 2
            v = v @ (rng.standard_normal((v.shape[1],4*d)) +
                     1j*rng.standard_normal((v.shape[1],4*d)))
            v = v.reshape(-1,d)
        v = v.reshape((2,2)*6)
        for z in product(range(2), repeat=2):
            select = dict(zip(flag,z))
            idx = tuple(t for i in range(6) for t in (select.get(i,slice(None)),slice(None)))
            w = v[idx]
            w = w / np.linalg.norm(w)
            for cut in range(1,6):
                n = 2*cut-sum(i<cut for i in flag)
                a = w.reshape(2**n,-1)
                assert np.linalg.matrix_rank(a,tol=1e-11) <= 2
                checks += 1
            # First two remaining physical bits against last two. Private
            # registers include both flag sites' unobserved environments.
            p = (abs(w)**2).sum(axis=tuple(np.cumsum(
                [1 if i in flag else 2 for i in range(6)])-1)).reshape(4,4)
            assert np.sqrt(np.diag(p)/4).sum()**2 <= .5+1e-12
    print("projected cuts", checks, "diagonal tests", checks//5)


if __name__ == "__main__":
    slot_tests()
    interval_tests()
    flags()
    rank_tests()
