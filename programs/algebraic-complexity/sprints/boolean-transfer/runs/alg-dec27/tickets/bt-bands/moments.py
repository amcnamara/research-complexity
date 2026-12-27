"""Finite checks of the moment argument and its symmetry condition."""
from itertools import product
from math import comb
from random import Random


def greedy(f, p, k, s):
    """Only nonzero profiles within [1,k]^p are stored."""
    chosen = []
    while sum(chosen) < s:
        tail = p - len(chosen) - 1
        j = max(a for a in range(1, k+1) if (a,) + (1,)*tail in f)
        chosen.append(j)
        f = {w for w in product(range(1, k+1), repeat=tail)
             if sum(comb(j, i) for i in range(j+1) if (j+i,)+w in f) % 2}
        assert (1,)*tail in f
    assert s <= sum(chosen) <= s+k-1
    return chosen


def tests(q, p, k, s, f):
    js = greedy(f, p, k, s)
    n = q // k - 1
    # Expand all row contrasts as actual squarefree supports without
    # presuming that their cross terms cancel.
    length = sum(js)
    coords = [(site*q + pool*(n+1)) for site, j in enumerate(js)
              for pool in range(j)]
    assert len(set(coords)) == length and max(coords)+n < p*q
    filler = sum(1 << (i*q) for i in range(len(js), p))
    labels = list(product(range(1, n+1), repeat=length))
    columns = [filler | sum(1 << (base+val) for base, val in zip(coords, b))
               for b in labels]
    masks = [((1 << q)-1) << (i*q) for i in range(p)]
    for a in labels:
        terms = [sum(1 << (base+val) for base, val in zip(coords, choices))
                 for choices in product(*[(0, x) for x in a])]
        for b, col in zip(labels, columns):
            total = 0
            for u in terms:
                union = u | col
                assert union.bit_count() <= p + 2*(s+k-1)
                total ^= tuple((union & mask).bit_count() for mask in masks) in f
            assert total == (a == b)
    return length


def exact():
    count = 0
    for p, k in [(3, 2), (2, 3), (1, 4)]:
        choices = list(product(range(1, k+1), repeat=p))
        for enabled in product((False, True), repeat=len(choices)-1):
            f = {choices[0]} | {w for w, flag in zip(choices[1:], enabled) if flag}
            for s in range(1, p+1):
                tests(k*3, p, k, s, f)
                count += 1
    print("exhaustive profile and threshold combinations:", count)


def random_checks():
    rng = Random(20261227)
    count = overshoots = 0
    for p, k, s in [(4, 3, 3), (3, 4, 2), (5, 2, 3)]:
        for _ in range(15):
            f = {(1,)*p}
            f.update(w for w in product(range(1, k+1), repeat=p)
                     if rng.randrange(4) == 0)
            overshoots += tests(3*k, p, k, s, f) > s
            count += 1
    print("seeded profiles and overshoots:", count, overshoots)


def asymmetry():
    # One table. Enable each pair in the partition as one evaluation.
    masks = [0b0011, 0b1100]
    f = lambda mon: sum(x & mon == mon for x in masks) % 2
    assert all(f(1 << j) == 1 for j in range(4))
    assert all(not f(s) for s in range(16) if s.bit_count() > 2)
    assert f(3) != f(5)
    # At j=1, (x_2 + x_0)*x_1 should cancel off the diagonal.
    assert f(0b0110) ^ f(0b0011) == 1
    print("asymmetric two-pair rule violates unequal-index cancellation")


if __name__ == "__main__":
    exact()
    random_checks()
    asymmetry()
