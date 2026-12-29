"""Finite checks of the three-type counting argument and guarded sampling."""
from collections import Counter
from itertools import combinations, product
from math import comb


def dot(u, v):
    return (u & v).bit_count() % 2


def graphs():
    # Type size two. Each matching is either identity or the swap.
    hist = Counter()
    best = 0
    for flags in product((0, 1), repeat=9):
        stars = [tuple(2*i + (a ^ flags[3*i+j]) for i in range(3))
                 for j in range(3) for a in range(2)]
        words = [x for x in range(64)
                 if not any(dot(x, sum(1 << i for i in c)) for c in stars)]
        assert all(len({tuple(x >> i & 1 for i in c) for x in words}) == 4 for c in stars)
        hist[len(words)] += 1
        if len(words) > 8 or best >= 4:
            continue
        cuts = (s for r in range(4, 9) for s in combinations(range(12), r))
        minimum = min(sum((i in s) != (j+6 in s)
                          for j, c in enumerate(stars) for i in c) for s in cuts)
        best = max(best, minimum)
    assert sum(hist.values()) == 512
    assert sum(k*v for k, v in hist.items()) <= 512 * 3**3
    assert best >= 2
    print("kernel hist", dict(sorted(hist.items())), "balanced edge threshold attained", best)


def test_profiles():
    # K3,3 with a bivalent site per link. Each link supplies one
    # optional extra tuple of the opposite shift. Its effect can be
    # checked by the four fixed possible global dual choices.
    def syndromes(shift, add):
        # Only images of sum-zero vectors can occur on the check sides.
        reachable = {shift, shift ^ 7}
        for j in range(3):
            if add & (1 << j):
                reachable |= {x ^ (1 << j) for x in reachable}
        return reachable

    weights = [comb(9, i) for i in range(10)]
    cases = negative = rescued = 0
    for raw in range(512):
        shift = (raw & 7) ^ ((raw >> 3) & 7) ^ (raw >> 6)
        for extras in range(512):
            add = (extras & 7) | ((extras >> 3) & 7) | (extras >> 6)
            dual = [z for z in (0, 3, 5, 6) if not z & add and dot(z, shift)]
            ok = 0 in syndromes(shift, add)
            assert ok == (not dual)
            if dual:
                assert len(dual) * (2**(extras.bit_count()+1)) >= 4
            negative += not ok
            rescued += ok and shift not in (0, 7)
            cases += 1
    assert cases == 512 * sum(weights)
    print("shifts and additions", cases, "failures", negative, "repairs", rescued)


if __name__ == "__main__":
    graphs()
    test_profiles()
