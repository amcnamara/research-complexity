"""Finite checks for the affine-list counting argument, using only sets of points."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import log2


def rails(value, width):
    return sum(1 << (2*i + ((value >> i) & 1)) for i in range(width))


def pairs(k):
    # All nonempty parities give a small example. No linear length claim here.
    n = 1 << k
    width = k + n - 1
    code = [sum(((a & y).bit_count() % 2) << (a-1) for a in range(1, n))
            for y in range(n)]
    values = {(u, y): rails(u | (code[y] << k), width)
              for u in range(n) for y in range(n)}
    total = 0
    for d in range(k+1):
        for b in range(n >> d):
            base = b << d
            for y, z in combinations(range(n), 2):
                allow = values[base, y] | values[base + (1 << d)-1, z]
                # All pad coordinates have identically zero value.
                fill = 2*width - allow.bit_count()
                mask = allow | (((1 << fill)-1) << (2*width))
                assert mask.bit_count() == 2*width
                pts = {p for p, v in values.items() if v & ~mask == 0}
                assert pts == {(base+i, a) for i in range(1 << d) for a in (y, z)}
                # Removing both permissions of one pair and refilling is negative.
                empty = (allow & ~3)
                empty |= ((1 << (2*width-empty.bit_count()))-1) << (2*width)
                assert empty.bit_count() == mask.bit_count()
                assert all(v & ~empty for v in values.values())
                assert any(sum((u % (1 << d) == 0) and ((a >> j) & 1)
                               for u, a in pts) == 1 for j in range(k))
                total += 1
    return total


def all_flats(bits):
    # Every affine subspace is a translate of one generated from zero.
    universe = range(1 << bits)
    level = {frozenset({0})}
    while level:
        nxt = set()
        for space in level:
            seen = set()
            for x in universe:
                if x in seen:
                    continue
                flat = frozenset(i ^ x for i in space)
                seen.update(flat)
                yield flat
                if x:
                    nxt.add(space | flat)
        level = nxt


def entropy(p):
    return -sum(t*log2(t) for t in (p, 1-p) if t)


def check(k):
    n = 1 << k
    count = 0
    for f in all_flats(2*k):
        m = 2*k - (len(f).bit_length()-1)
        bill = Fraction(0)
        for d in range(k+1):
            freq = Counter(i >> d for i in f)
            p = sum(x == 1 for x in freq.values()) / (n*n >> d)
            assert p == 0 or p == 2**(d-m)
            charge = Fraction(m-d+2, 1 << (m-d)) if m > d else Fraction(0)
            assert entropy(p) <= charge + 1e-12
            bill += charge
            for b in range(n >> d):
                hits = [freq[b + (y << (k-d))] for y in range(n)]
                if any(x > 1 for x in hits):
                    assert 1 not in hits
                for x, z in combinations(hits, 2):
                    assert (x+z == 1) == ((x == 1) != (z == 1))
        assert bill <= 4
        count += 1
    return count


if __name__ == "__main__":
    print("paired masks and matched negatives", sum(pairs(k) for k in range(1, 5)))
    print("nonempty affine flats", sum(check(k) for k in range(1, 4)))
