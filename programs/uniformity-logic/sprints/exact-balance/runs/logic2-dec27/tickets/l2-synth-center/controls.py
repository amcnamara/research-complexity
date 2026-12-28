"""Small population and clock checks for the separate obstruction claims."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def masks(n, k):
    return [sum(1 << i for i in hits) for hits in combinations(range(n), k)]


def reciprocal(m, k):
    return F(comb(m, k), comb(m//2, k))


def certificates():
    # All DNFs with up to three nonempty terms of width at most two,
    # with two groups of four words. Exhaust the balanced backgrounds.
    terms = masks(8, 1)+masks(8, 2)
    blocks = [15, 240]
    points = [i+(j << 4) for i, j in product(masks(4, 2), repeat=2)]
    scales = [0, 2, 6]
    assert scales[1:] == [reciprocal(4, i) for i in (1, 2)]
    families = cases = 0
    for size in (1, 2, 3):
        for family in combinations(terms, size):
            k = max(t.bit_count() for t in family)
            effects = [0, 0]
            charges = [0, 0]
            for p in points:
                active = any(t & p == t for t in family)
                paid = 0
                for i, mask in enumerate(blocks):
                    enabled = [t for t in family if t & (p | mask) == t]
                    if not enabled:
                        continue
                    d = min((t & mask).bit_count() for t in enabled)
                    if d:
                        effects[i] += 1
                        if active:
                            paid += d
                            charges[i] += scales[d]
                assert paid <= k
                cases += 1
            assert all(x <= y for x, y in zip(effects, charges))
            assert sum(charges) <= len(points)*scales[k]
            families += 1
    return families, cases


def mixed():
    # A literal can also require absence. For each fixed outside half,
    # examine all 16 completions of the other block, including both extremes.
    terms = [(s, p) for d in (1, 2) for s in masks(8, d)
             for p in range(256) if p & s == p]
    blocks = [15, 240]
    outside = [[j << 4 for j in masks(4, 2)], masks(4, 2)]
    full, scales = (1 << 16)-1, [0, 2, 6]
    enabled = {}
    for t, (s, p) in enumerate(terms):
        for i, mask in enumerate(blocks):
            for w in outside[i]:
                valid = sum(1 << j for j in range(16)
                            if (w | (j << (4*i))) & s == p)
                enabled[t, i, w] = valid, (s & mask).bit_count() if valid else 100
    families = cases = 0
    for family in combinations(range(len(terms)), 2):
        k = max(terms[t][0].bit_count() for t in family)
        charges = {x+(y << 4): 0 for x, y in product(masks(4, 2), repeat=2)}
        for i in range(2):
            for w in outside[i]:
                (a, da), (b, db) = (enabled[t, i, w] for t in family)
                if a | b in (0, full):
                    continue
                d = min(da, db)
                assert 1 <= d <= k
                worlds = [w | (j << (4*i)) for j in masks(4, 2) if (a | b) >> j & 1]
                assert len(worlds)*scales[d] >= 6
                for world in worlds:
                    charges[world] += scales[d]
                cases += 1
        assert max(charges.values()) <= scales[k]
        families += 1
    return families, cases


def tails():
    # First-bit isolation and last-bit raw saturation use the same marginal law.
    cases = 0
    for a, b in product((1, 2, 3, 6), (1, 2, 4)):
        B = 1 << (4*a-1).bit_length()
        p = F(1, 1 << a)
        for d in range(5, 11):
            n = 1 << d
            if 2*n < B*B:
                continue
            m = 2*n//B
            for j, h in product(range(B), range(m//B)):
                pos = [j*h+i for i in range(m)]
                assert len(set(pos)) == m and max(pos) < 2*m
            # A hidden exceptional coordinate, with an independent last data bit.
            for t in range(n):
                spike = (7*t+3) % n
                for sign in range(2):
                    counts = [0]*B
                    for i in range(n):
                        if i != spike and (i & t).bit_count() % 2 == sign:
                            counts[(n+i-1)//m] += 1
                    if sign and t == 0:
                        assert sum(counts) == 0
                        continue
                    assert sum(counts) >= n//2-1
                    batches = max(counts)//(b+1)
                    assert batches >= (n//2-1)//(B*(b+1))
                    # The failing probabilities for one fixed qualified tuple.
                    assert (1-p**(b+1))**batches <= (1-p**(b+1)/2)**batches
                    cases += 1
    first = 0
    for a in range(1, 9):
        for n in (4, 8, 16):
            isolate = 0
            for bits in product((0, 1), repeat=a):
                for i in range(n):
                    S = [j for j in range(n) if j == i or all(bits)]
                    isolate += S == [i]
            assert F(isolate, n*2**a) == 1-F(1, 2**a)
            first += 1
    return first, cases


def affine():
    tests = 0
    for k in range(1, 5):
        for n in range(1, k+1):
            for labels in combinations(range(1 << k), n):
                choices = 0
                for z in range(1, 1 << k):
                    for b in range(2):
                        choices += all((z & y).bit_count() % 2 == b for y in labels)
                assert choices >= 1
                tests += 1
    return tests


def threshold():
    cases = 0
    for d in range(1, 8):
        n = 1 << d
        k = d+2
        high = []
        for t in range(n):
            S = [i for i in range(n) if (t & i).bit_count() % 2 == 0]
            assert 1-(1-F(1, 2**k))**len(S) <= F(1, 4)
            high.append(set(S))
        code = [tuple(int(i in S) for S in high) for i in range(n)]
        for i, v in enumerate(code):
            assert sum(v) >= n//2
            for u in code[:i]:
                assert sum(x != y for x, y in zip(u, v)) == n//2
                cases += 1
    return cases


if __name__ == "__main__":
    print("families and balanced backgrounds", *certificates())
    print("mixed families and variable slices", *mixed())
    print("first-bit blocks and last-bit rows", *tails())
    print("affine half controls", affine())
    print("pair distances", threshold())
