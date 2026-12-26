"""Finite checks of the two whole-weight pools in pool.md."""

from fractions import Fraction as F
from itertools import combinations
from math import comb


def subsets(items, k=None):
    if k is None:
        for n in range(len(items) + 1):
            yield from subsets(items, n)
    else:
        yield from map(frozenset, combinations(items, k))


def rails(all_bits, missing, d, g, c, fixed, erased):
    # Counts, with all live choices giving the same answer on these gates.
    assert c not in fixed
    highs, absent = set(), set()
    for bit in all_bits:
        if bit == c:
            pos, neg = d+1, d-1-g
        elif bit in fixed:
            pos, neg = d, d
        else:
            live = int(bit not in missing)
            pos = d + live
            neg = d-1 + int(bit not in erased and not live)
        assert pos >= 0 and neg >= 0 and pos + neg <= 2*d
        if pos >= d+1:
            highs.add(bit)
        if neg >= d:
            absent.add(bit)
    return highs, absent


def first_example(v, m, d, g):
    r = comb(v, 2)
    a, j, t = r-m, (m+1)//2, (m+3)//4
    assert v-m >= (v+1)//2 and g < d
    labels = frozenset(range(r))
    missing = frozenset(range(m))
    yes = labels - missing
    # All words equivalent by permutation for these counts.
    cases = 0
    for fixed in subsets(missing):
        for c in yes:
            for erased in subsets(missing):
                h, z = rails(labels, missing, d, g, c, fixed, erased)
                assert h == yes and z == missing - (erased - fixed)
                if missing == erased:
                    assert (len(z) >= j) == (len(fixed) >= j)
                cases += 1
    for size in range(m + 1):
        for k in subsets(labels, size):
            assert (len(yes - k) >= a-size+t) == (len(k & missing) >= t)
            if len(k & missing) < t:
                assert len(missing - k) >= j

    # Dual count: fix K or J and vary the word. Signature depends only on size.
    for size in range(m + 1):
        k = frozenset(range(size))
        wins, rescues = 0, 0
        for word in subsets(labels, m):
            wins += int(len(k & word) >= t)
            rescues += int(k <= word and size >= j)
        assert F(wins, comb(r, m)) <= comb(m, t)*F(m, r)**t
        assert F(rescues, comb(r, m)) <= F(m, r)**j
    print("v", v, "words", comb(r, m), "guarded cases for one missing set", cases)


def second_example():
    m, length, v = 3, 6, 12
    alpha = F(1, length)
    r = comb(v, 2)
    assert v-length >= (v+1)//2
    zeros = frozenset(range(length))
    choices = list(subsets(zeros, m))
    for k in choices:
        total = F(0)
        for i in choices:
            passes = sum(alpha**len(extra) * (1-alpha)**(length-len(extra))
                         for extra in subsets(zeros)
                         if (zeros - k).isdisjoint(i | extra))
            assert passes == (1-alpha)**(length-m) * (i == k)
            total += passes
        assert total == (1-alpha)**(length-m)
    print("uniform point-mass experiment", F(r-length, r)*total / len(choices))


if __name__ == "__main__":
    first_example(5, 2, 3, 1)
    first_example(6, 3, 3, 2)
    first_example(8, 4, 4, 3)
    second_example()
