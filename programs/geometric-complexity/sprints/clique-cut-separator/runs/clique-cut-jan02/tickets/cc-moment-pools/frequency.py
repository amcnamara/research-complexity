"""Exact checks for choosing the old member inside the sample."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def parity():
    # Conditional on an old choice, eight pairs still free. Last pair
    # fixes the parity only at depth eight. The extension just adds pairs.
    h = 8
    blocks = [(frozenset(2*i+b for i, b in enumerate(x)), sum(x) % 2)
              for x in product((0, 1), repeat=h)]
    good = failures = 0
    for fixed in product((-1, 0, 1), repeat=h):
        exclude = {2*i+b for i, b in enumerate(fixed) if b >= 0}
        counts = [0, 0]
        for block, p in blocks:
            if not block & exclude:
                counts[p] += 1
        if len(exclude) < h:
            assert counts[0] == counts[1] > 0
            good += 1
        else:
            assert min(counts) == 0 < max(counts)
            failures += 1
    assert Q(failures, comb(2*h, h)) == Q(2**h, comb(2*h, h))
    print("balanced prefixes and adverse completions", good, failures)


def interleave():
    # No label of either fixed set has any chance given an old choice
    # in the opposite half. Discard samples lying in just one half.
    halves = [set(range(6)), set(range(6, 12))]
    fixed = [set(range(12, 16)), set(range(16, 20))]
    old = [(set(o), j) for j in (0, 1) for o in combinations(halves[j], 2)]
    slots = defaultdict(lambda: defaultdict(Q))
    direct, out = defaultdict(Q), defaultdict(Q)
    total = 0
    for o, j in old:
        pool = sorted(set(range(12))-o)
        for i in o:
            want, got = defaultdict(Q), defaultdict(Q)
            for tail in combinations(pool, 3):
                t = frozenset(tail) | {i}
                a = len(halves[j].intersection(tail))
                ratio = [Q(6, 5), Q(4, 5), Q(4, 3), Q(0)][a]
                for e in combinations(tail, 2):
                    want[e] += 1
                    got[e] += ratio
                atom = fixed[j] | t
                mass = Q(1, 2*len(old)*comb(10, 3))
                for e in combinations(sorted(atom), 2):
                    direct[e] += mass
                if ratio:
                    slots[t][frozenset(atom)] += ratio*mass
            assert got == want
            total += len(got)
    floor = Q(1)
    for t, measure in slots.items():
        assert t & halves[0] and t & halves[1]
        m = sum(measure.values())
        for x in fixed[0] | fixed[1] | t:
            floor = min(floor, sum(q for mask, q in measure.items() if x in mask)/m)
        for atom, q in measure.items():
            for e in combinations(sorted(atom), 2):
                out[e] += q
    assert set(out) == set(direct) and out == direct
    assert sum(sum(s.values()) for s in slots.values()) == 1
    assert floor >= Q(1, 12) and len(slots) == comb(12, 4)-2*comb(6, 4)
    print("conditional pair tests, slots, minimum, nonzero pairs",
          total, len(slots), floor, len(out))


def collisions():
    # Every two labels in the same old block have identical old membership.
    # A first-moment estimate alone can fail on a sample containing two.
    v, l = 12, 4
    old = [set(range(j, j+3)) for j in range(0, v, 3)]
    mu = Q(l*3, v)
    bad = tests = 0
    for t in combinations(range(v), l):
        hits = [len(b.intersection(t)) for b in old]
        count = Q(sum(hits), len(old))
        corr = Q(sum(j*(j-1) for j in hits), len(old))
        assert count == mu
        for chosen in combinations(range(4), 2):
            z = Q(sum(hits[i] for i in chosen), len(old))
            one = Q(sum(hits[i] == 1 for i in chosen), len(old))
            assert z - corr <= one <= z
            bad += int(z >= mu/2 and not one)
            tests += 1
    assert bad > 0
    print("collision inequalities and failures without subtraction", tests, bad)


if __name__ == "__main__":
    parity()
    interleave()
    collisions()
