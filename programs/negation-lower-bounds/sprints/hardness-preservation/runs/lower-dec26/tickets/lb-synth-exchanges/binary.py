"""Finite checks of live blocks, the cost table, and the projection step.

All selectors below are prescribed adversarial functions of the pins.
No inference of graph realizability is used in this counting argument.
"""
from collections import Counter
from itertools import combinations, product
from math import comb


def bits(x, i):
    return (x >> i) & 1


def cost_table():
    n = 0
    for first_fixed in (False, True):
        for n0, n1 in product((1, 2), repeat=2):
            if first_fixed and n0 != 1:
                continue
            edges = [0]*n0 + [1]*n1
            for used in range(1, 1 << len(edges)):
                selected = [b for j, b in enumerate(edges) if bits(used, j)]
                price = sum(2 if first_fixed and b == 0 else 1 for b in selected)
                deficit = len(selected) == 1 and (not first_fixed or 0 not in selected)
                assert price >= 1 and (price < 2) == deficit
                if len(set(selected)) == 1:
                    missed = edges.count(selected[0])-len(selected)
                    assert price <= 2 and missed <= 2-price
                n += 1
    return n


def exposed(b, r, s, stage):
    """One free position per block. z guesses a name and p an occurrence.
    The matching selector sees z only OUTSIDE the live positions.
    """
    m = b*r
    mask = (1 << m)-1
    marks = list(combinations(range(r), s))
    histogram = Counter()
    for live in product(range(b), repeat=r):
        idx = [j*b+live[j] for j in range(r)]
        used = sum(1 << i for i in idx)
        success = 0
        for z in range(1 << m):
            outside = (~z & mask) & ~used
            k = outside.bit_count()+sum(idx)+3*outside
            blocks = marks[k % len(marks)]
            sites = tuple(idx[j] for j in blocks)
            # Arbitrary decisions based on all outside pins and live locations.
            choices = [1 if stage else bits(k, (i+1) % m) for i in sites]
            positions = [bits(k ^ (outside >> 2), i) for i in sites]
            if any(bits(z, i) != name for i, name in zip(sites, choices)):
                continue
            for p in range(1 << m):
                if any(bits(p, i) != edge for i, edge in zip(sites, positions)):
                    continue
                success += 1
                histogram[z, p, blocks, sites] += 1
                # In each marked block the selected site has the guessed
                # singleton and every other site has the opposite pin.
                for j in blocks:
                    assert all(bits(outside, i) == 1-bits(z, i)
                               for i in range(b*j, b*(j+1)) if i != idx[j])
        assert success * 4**s == 4**m
    assert max(histogram.values()) <= b**(r-s)
    rich = max(Counter(key[:3] for key in histogram).values())
    assert rich * 4**s * comb(r, s) >= b**s
    return sum(histogram.values()), rich


def families(b, n):
    """Exhaust families and count the largest product of pairs."""
    words = list(product(range(b), repeat=n))
    masks = [[0]]
    for d in range(1, n+1):
        masks.append([])
        for cols in combinations(range(n), d):
            for pairs in product(combinations(range(b), 2), repeat=d):
                cells = []
                for pattern in product(*pairs):
                    cells.append(sum(1 << i for i, w in enumerate(words)
                                     if tuple(w[j] for j in cols) == pattern))
                masks[d].append(cells)
    bound = [sum(comb(n, j)*comb(b, 2)**j for j in range(d+1))
             for d in range(n+1)]
    for family in range(1 << len(words)):
        d = 0
        for t in range(1, n+1):
            if not any(all(family & bit for bit in cube) for cube in masks[t]):
                break
            d = t
        assert family.bit_count() <= bound[d] <= 2**n * b**(2*d)
    return 1 << len(words)


def rounds():
    n = 0
    b = 2**23
    for t in [1, 2, 3, 4, 5, 8, 16, 23, 31, 64, 100, 256, 512, 1024]:
        for r in [65536*t-1, 65536*t, 65536*t+1]:
            s = (r+65535)//65536
            assert comb(r, s) <= 2**(18*s)
            assert b**s >= 4**s * comb(r, s) * 8**s
            d = (s+22)//23
            m = b*(r+1)-1
            assert 2**45*d >= m and (2**45)*r >= 16*m
            n += 1
    return n


if __name__ == "__main__":
    print("cost rows", cost_table())
    print("families", sum(families(b, n) for b, n in [(2, 3), (3, 2), (4, 2)]))
    for args in [(2, 3, 2), (4, 2, 1), (4, 2, 2)]:
        for stage in range(2):
            print("blocks, stage, (successes, most words)", args, stage, exposed(*args, stage))
    print("rounding checks", rounds())
