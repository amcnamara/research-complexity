"""Exact small decision trees, posterior counts and threshold composition."""

from collections import Counter
from functools import cache
from itertools import product
from fractions import Fraction


def matching(d, sections, partial):
    # Each pair is (lower endpoint, varying bit).
    direction = {}
    for a,i in partial:
        assert 0 <= i < d and not (a >> i & 1)
        for v in (a, a ^ (1 << i)):
            assert v not in direction
            direction[v] = i
    n = d * sections + 1
    ids = []
    for x in range(1 << n):
        loc = n-1
        for j in range(sections):
            word = (x >> (d*j)) & ((1 << d)-1)
            if word in direction:
                loc = d*j + direction[word]
                break
        ids.append((loc, x & ~(1 << loc)))
    assert set(Counter(ids).values()) == {2}
    return ids


def optimal(ids, count):
    n = len(ids).bit_length() - 1

    @cache
    def expected(mask, bits):
        count["restrictions"] += 1
        free = [j for j in range(n) if not mask >> j & 1]
        subset = [bits]
        for j in free:
            subset += [u | (1 << j) for u in subset]
        if len({ids[x] for x in subset}) == 1:
            return Fraction()
        return 1 + min((expected(mask | (1 << j), bits) +
                        expected(mask | (1 << j), bits | (1 << j))) / 2 for j in free)

    return expected(0, 0)


def high_entropy(ids):
    # Partition of a three-bit cube, two copies. Check posterior atom bound.
    assert len(ids) == 8
    trials = 0
    for partial in product((-1, 0, 1), repeat=6):
        live = [(ids[x & 7], ids[x >> 3]) for x in range(64)
                if all(v < 0 or (x >> j & 1) == v for j,v in enumerate(partial))]
        unresolved = sum(len({row[i] for row in live}) > 1 for i in range(2))
        assert max(Counter(live).values()) * 2**unresolved <= len(live)
        trials += 1
    return trials


def costs():
    # Dynamic mean and one-step quadratic bound for a path-dependent
    # choice of component, on two independent three-bit ANDs.
    @cache
    def val(s):
        if 0 in s or -1 not in s:
            return Fraction()
        return 1 + val((1, *sorted(s)[1:])) / 2

    num = 0
    for a in product((-1,0,1), repeat=3):
        for b in product((-1,0,1), repeat=3):
            x = 2*val((-1,)*3) - sum(t >= 0 for t in a+b) - val(a) - val(b)
            for j,t in enumerate(a+b):
                if t != -1:
                    continue
                children = []
                for v in (0,1):
                    u = (a+b)[:j] + (v,) + (a+b)[j+1:]
                    children.append(x - 1 + val(a)+val(b) - val(u[:3])-val(u[3:]))
                assert sum(children) <= 2*x
                assert all(abs(c-x) <= 4 for c in children)
                assert sum(max(0,c)**2 for c in children) <= 2*(max(0,x)**2 + 16)
                num += 1
    return num


if __name__ == "__main__":
    stats = Counter()
    partial = [(0,0),(4,1),(3,2)]
    one = matching(3, 1, partial)
    for r in (1, 2):
        full = matching(3, r, partial)
        print("coordinates", 3*r+1, "cost", optimal(full, stats), "width", 3*r)
    # A perfect matching of a 3-cube. Include two different directions.
    small = matching(2, 1, [(0,0)])
    print("posterior states", high_entropy(small), "steps", costs(), stats)
    # Compose 4 outer variables, each the XOR of two bits. Recording the
    # corresponding pair identities except in the skipped block fixes 6 bits.
    labels = []
    for x in range(256):
        pairs = [(x >> (2*j)) & 3 for j in range(4)]
        outer = sum((u.bit_count() % 2) << j for j,u in enumerate(pairs))
        skipped, base = one[outer]
        labels.append((skipped, base, tuple(v for j,v in enumerate(pairs) if j != skipped)))
    assert set(Counter(labels).values()) == {4}
    print("lifted width", 6, "cost", optimal(labels, stats), stats)
