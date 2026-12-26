"""Count projected emissions, two levels of bins and both probabilities."""
from itertools import combinations, product
from math import comb

from regions import N, clones, d0, D, a, I, term


def clash(words, first, second, bins):
    # Use guarded rejection on consistent words. The masks in each bin
    # represent literals supplied by one or more actual output words.
    for f in first:
        need_bin = False
        for i in range(bins):
            any_refinement = True
            for g in second:
                positive = [0]*bins
                negative = [0]*bins
                for z in words:
                    if f(z) == i:
                        b = g(z)
                        positive[b] |= z
                        negative[b] |= ~z
                any_refinement &= any(x & y for x, y in zip(positive, negative))
            need_bin |= any_refinement
        if not need_bin:
            return False
    return True


def ports():
    # Pair of one-bit additive maps changes with the chosen first-level bin.
    maps = [lambda z, i=i: (z >> i) & 1 for i in range(14, 20)]
    tested = 0
    for i in range(N):
        outputs = list(clones(i))
        assert len(set(outputs)) > 4
        assert clash(outputs, maps[0:4], maps[2:], 2)
        assert not clash([outputs[0]], maps[0:4], maps[2:], 2)
        for j in range(14, 20):
            kept = [w for w in outputs if w >> j & 1]
            assert len(kept) == a*(a+1)
            assert clash(kept, maps[0:4], maps[2:], 2)
            tested += 1
    print("one-name regular restrictions forcing conflict", tested)


def laws():
    # Every fixed test on the essential set. A piece per filler may
    # choose the names after seeing the filler. Evaluate the two laws
    # on the common index set without sampling independent pairs.
    tests = 0
    for t in range(3):
        certs = [sum(1 << j for j in c) for c in combinations(range(d0), t)]
        q = comb(d0-t, D)
        for S in certs:
            assert I & S == S
            assert sum((S & J == S) for J in term) == q
        for choices in product(certs[:4]+[None], repeat=3):
            pos = sum(c is not None for c in choices)
            bad = sum(c is not None and J & c == c for c in choices for J in term)
            assert N*pos-bad <= 3*(N-q)
            assert bad == pos*q
            tests += 1
        assert all(any(J >> j & 1 == 0 for j in range(d0)) for J in term)
    print("paired exact menus with filler-sensitive choices", tests)


def distortion():
    # Collapse to 3 blocks with 3 possibilities per omitted position.
    s0, base = 3, 3
    row = (1 << (s0*base))-1
    actual = [row ^ sum(1 << (base*j+a0) for j, a0 in enumerate(x))
              for x in product(range(base), repeat=s0)]
    hits = 0
    for z in range(row+1):
        for k in range(s0):
            overlap = sum((w ^ z).bit_count() <= k for w in actual)
            assert overlap <= sum(comb(s0, j)*base**j for j in range(k+1))
            hits += 1
    print("bounded-error word preimages", hits)


if __name__ == "__main__":
    ports()
    laws()
    distortion()
