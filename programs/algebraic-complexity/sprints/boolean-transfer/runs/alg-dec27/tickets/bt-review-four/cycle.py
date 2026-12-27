"""Exact checks for the five-operation-gate review. Run with assertions."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product


def selector_checks():
    # Three output bits in the cycle. Each uses three of the 16 raw bits.
    def addr(word, b):
        return sum((((word >> (3*i)) & 7).bit_count() % 2) << i for i in range(b))

    # At r=16 the allowed exposure is two. For the three-coordinate example
    # check every pin by counting words, not by testing the row span.
    all_addresses = [addr(w, 3) for w in range(1 << 16)]
    checked = 0
    for k in range(3):
        for places in combinations(range(16), k):
            pin = sum(1 << i for i in places)
            counts = Counter((w & pin, address) for w, address in enumerate(all_addresses))
            assert len(counts) == 8 * (1 << k)
            assert set(counts.values()) == {1 << (16-k-3)}
            checked += 1

    # At larger sizes merely repeating each coordinate eight times fails.
    # Fix all eight bits of floor(b/8) disjoint groups in the XOR map.
    for b in (8, 16, 32, 64, 128, 256):
        fixed = b//8
        assert fixed*8 <= b
        assert Fraction(1, 2**(b-fixed)) * 2**b == 2**fixed
    print("three-coordinate exposures", checked, "repetition loss at b=256", 2**32)


def cycle():
    # Three roles, eight locations, r=16. Write A_i = p_i XOR t_i.
    # t_i is the first bit. p_i is the remaining three-bit contribution
    # from the last 15 bits. All 16 summary pairs have equal mass.
    # Factor j sees t_j and the last 15 bits of role j+1, and reads a data bit
    # in its own block. Its active unary product has mean 1/2. An independent
    # label coin either charges this product or takes the zero-bias dummy.
    roles = range(3)
    blocks = ((0, 1, 2), (3, 4, 5), (6, 7))
    owner = {x: j for j in roles for x in blocks[j]}
    masks = list(product((0, 1), repeat=3))
    weights = {k: 31**(3-sum(k)) for k in masks}
    total = 32**3
    assert sum(weights.values()) == total
    # A role is free exactly when the factor reading 15 bits is absent.
    free = {k: tuple(e for e in roles if not k[e-1]) for k in masks}
    laws = defaultdict(Counter)
    distinct_laws = defaultdict(Counter)
    cases = changed = valid = 0
    for bits in product(range(16), repeat=3):
        t = [v & 1 for v in bits]
        p = [v >> 1 for v in bits]
        a = tuple(p[e] ^ t[e] for e in roles)
        injective = len(set(a)) == 3
        view = [(t[j], p[(j+1) % 3]) for j in roles]
        target = [blocks[j][(lo ^ hi) % len(blocks[j])] for j, (lo, hi) in enumerate(view)]
        heavy = sum(owner[a[e]] == (e-1) % 3 for e in roles)
        # Each unselected target contributes a factor one half after averaging.
        actual = Fraction(2**sum(x in a for x in target), 8)
        estimate = 0
        for y in masks:
            hits = [(e, owner[a[e]]) for e in roles if owner[a[e]] != (e-1) % 3
                    and y[owner[a[e]]] and target[owner[a[e]]] == a[e]]
            x = len(hits)
            estimate += 2**(heavy+x)
            first = moment = 0
            for keep in masks:
                saved = sum(keep[j] for e, j in hits if e in free[keep])
                first += weights[keep]*saved
                moment += weights[keep] << (192*saved)
                obs = tuple((j, view[j], y[j]) for j in roles if keep[j])
                key = keep, obs
                values = tuple(a[e] for e in free[keep])
                laws[key][values] += 1
                if injective:
                    distinct_laws[key][values] += 1
            assert 64*first >= x*total
            assert moment >= 8**x * total
            cases += 1
        if injective:
            assert 8*actual <= estimate
            valid += 1

    def uniform(counter, k):
        return len(counter) == 8**len(free[k]) and len(set(counter.values())) == 1

    for key, hist in laws.items():
        k = key[0]
        assert uniform(hist, k)
        if key in distinct_laws and not uniform(distinct_laws[key], k):
            changed += 1
    assert changed > 0
    print("cycle draws", cases, "injective summaries", valid,
          "revealed states", len(laws), "nonuniform after conditioning", changed)


def root_minors():
    # Fix the other bits of a star to zero and average all bits outside.
    for n, edges in [(4, list(combinations(range(4), 2))),
                     (6, list(product(range(3), range(3, 6))))]:
        stars = [sum(1 << i for i, edge in enumerate(edges) if v in edge)
                 for v in range(n)]
        words = range(1 << len(edges))
        violations = [sum((word & s).bit_count() % 2 != int(v == 0)
                          for v, s in enumerate(stars)) for word in words]
        assert min(violations) == 1
        trials = 0
        for eps in (Fraction(3, 4), Fraction(1)):
            table = [v-eps for v in violations]
            assert sum(x > 0 for x in table) * 4 >= len(words)
            for v, star in enumerate(stars):
                for i, j in combinations([k for k, e in enumerate(edges) if v in e], 2):
                    values = {}
                    for a, b in product(range(2), repeat=2):
                        selected = [table[w] for w in words if (w & star) == (a << i) + (b << j)]
                        values[a, b] = sum(selected)/len(selected)
                    det = values[0, 0]*values[1, 1] - values[0, 1]*values[1, 0]
                    assert det == (n-2*eps)*(1 if v == 0 else -1) != 0
                    trials += 1
        print("vertices", n, "nonzero averaged minors", trials)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    selector_checks()
    cycle()
    root_minors()
