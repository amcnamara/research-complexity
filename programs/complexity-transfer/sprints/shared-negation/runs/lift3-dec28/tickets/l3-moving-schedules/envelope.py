"""Controls for the local coset and common direction tests."""
from itertools import product
from collections import Counter

out = Counter()


def subsets(s):
    j = s
    while True:
        yield j
        if j == 0:
            return
        j = (j-1) & s


def span(v):
    r = {0}
    for x in v:
        r |= {a ^ x for a in r}
    return r


def cosets():
    for generators in product(range(8),repeat=3):
        D = span(generators)
        for x in range(8):
            c = {x ^ w for w in D}
            for bits in subsets(sum(1 << i for i in c)):
                if bits:
                    seen = {v ^ w for v in range(8) if bits >> v & 1 for w in D}
                    assert seen == c
                    out["nonempty lists"] += 1


def controls():
    full = span([3,12])
    assert all(not q & 16 for q in full)
    for active in range(4):
        sub = span([3,12][i] for i in range(2) if active >> i & 1)
        for x,allowed in product(range(32),(1,2,3)):
            # low four bits are data, last a forced switch.
            truth = bool(allowed & (1 << (x >> 4)))
            for row in sub:
                saturated = {x ^ row ^ t for t in full}
                assert {z >> 4 for z in saturated} == {x >> 4}
                assert truth == any(allowed >> (v >> 4) & 1 for v in saturated)
                out["subset comparisons"] += 1
    # Two extensions each hide a different direction while preserving
    # switch independence separately. Together they free the switch.
    assert 16 not in span([3,12,1])
    assert 16 not in span([3,12,17])
    assert 16 in span([3,12,1,17])
    out["incompatible pairs"] += 1


if __name__ == "__main__":
    cosets()
    controls()
    print(dict(out))
