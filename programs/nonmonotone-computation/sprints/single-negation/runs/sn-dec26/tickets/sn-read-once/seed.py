"""A tagged one-miss seed separating the cut repair from bounded-gap tests."""
from functools import cache
from math import comb
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "sn-pairs"))
from checks import Positive, decide, profile, threshold
from compiler import supports


def upwards(bits, terms):
    table = bytearray(1 << bits)
    for a in terms:
        table[a] = 1
    for i in range(bits):
        step = 1 << i
        for x in range(1 << bits):
            if x & step:
                table[x] |= table[x ^ step]
    return table


def make(k):
    # The first position on each side is the star.
    d = 2*k
    mask = (1 << d) - 1
    c = Positive(4*d + 1)
    left, right = [threshold(c, list(range(i, i+d)), k) for i in (2, 2+d)]
    v = c.add("&", left, right)
    main = c.add("&", v, 2 + 4*d)
    probes = [c.add("&", left if i < d else right, 2 + 2*d + i) for i in range(2*d)]
    root = c.add("&", c.fold("|", [main] + probes), 1)  # NOT freezes high

    @cache
    def keep(word):
        x, y = word & mask, word >> d & mask
        tags = word >> (2*d)
        if tags >> (2*d) and ((x & y).bit_count() >= k or
                               min((x & ~1).bit_count(), (y & ~1).bit_count()) >= k):
            return False
        for i in range(2*d):
            if tags >> i & 1 and ((x if i < d else y) & ~(1 << (i % d))).bit_count() >= k:
                return False
        return True

    return c, root, keep, left, right, v


def check_seed(k):
    c, root, keep, l, r, v = make(k)
    w = 2*k
    counts = profile(c, root, keep)
    assert counts[l] == counts[r] == (comb(w, k), w, 0)
    assert counts[v] == (1, 1, 1)
    assert all(t[1] <= w and t[2] == int(i == v) for i, t in counts.items())
    assert decide(c, counts, w)[0] == 1
    proof = supports(c, root)[0]
    full = (1 << w) - 1
    tag = 1 << (4*w)
    accepted = [a for a in proof[v] if keep(a | tag)]
    possible = upwards(2*w, accepted)
    checks = 0
    for x in range(1 << w):
        for y in range(1 << w):
            word = x | (y << w)
            d = min(x.bit_count(), y.bit_count()) >= k
            extra = ((x.bit_count() > k and x & 1) or (y.bit_count() > k and y & 1))
            expected = possible[word]
            assert expected == bool(d and (extra or keep(word | tag)))
            checks += 1
    # On main supports, the all-nonstar rectangle and all diagonal
    # rectangles are enabled at false inputs that require a decision.
    xs = proof[l]
    negatives = {a | a << w for a in xs}
    big = (full ^ 1) * ((1 << w) + 1)
    negatives.add(big)
    assert all(not keep(a | tag) and all(p & a != p for p in accepted) for a in negatives)
    print("seed", k, "child", counts[l], "V", counts[v], "main inputs", checks)
    return w, accepted, negatives, big


def check_tests(k, gap):
    """Optimize over tests without enumerating Boolean classifiers.

    A projected point may be accepted iff no projected negative contains
    it. For fixed positions, take the lowest threshold consistent with gap.
    This relaxation uses only the stated negative words.
    """
    w, good, neg, big = check_seed(k)
    full = (1 << w) - 1
    stars = 1 | (1 << w)
    family = {}
    for a in good:
        U = ((a | (a >> w)) & full) ^ 1
        if a & stars == stars and U.bit_count() == k:
            family.setdefault(U, []).append(a)
    assert len(family) == comb(w-1, k)
    allbits = (1 << (2*w)) - 1
    # For z contained in selected, z is in the down-set of a projected
    # negative iff its complement contains the unprojected complement.
    excluded = upwards(2*w, (a ^ allbits for a in neg))
    best = 0
    for selected in range(1 << (2*w)):
        required = max(1, max((a & selected).bit_count() for a in neg) - gap)
        T = ((selected | (selected >> w)) & full) & ~1
        count = 0
        for U, points in family.items():
            for a in points:
                z = a & selected
                if z.bit_count() < required or excluded[allbits ^ z]:
                    continue
                assert U & T == U
                assert (T ^ U).bit_count() <= (selected & big & ~z).bit_count() <= gap + 2
                count += 1
                break
        best = max(best, count)
    assert best <= comb(min(k+gap+2, w-1), k)
    print("all position lists", 1 << (2*w), "gap", gap, "maximum unions",
          best, "of", len(family))


if __name__ == "__main__":
    check_tests(2, 0)
    check_tests(3, 0)
    check_tests(4, 0)
