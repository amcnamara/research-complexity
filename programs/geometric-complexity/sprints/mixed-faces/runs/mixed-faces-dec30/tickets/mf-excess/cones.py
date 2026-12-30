"""Exact controls for cones.md. No external packages."""
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter

def bits(n):
    return tuple(product(range(2), repeat=n))

def pooled():
    count = 0
    for p in (1, 2, 3):
        for words in product(range(4), repeat=2*p):
            caps = [min(x, y) for x, y in zip(words[::2], words[1::2])]
            totals = {sum(z) for z in product(*(range(c+1) for c in caps))}
            for z in range(-1, 3*p+2):
                assert (z in totals) == (0 <= z <= sum(caps))
                count += 1
    return count

def incompatible():
    pairs = [((1, 0), (1, 0)), ((0, 1), (0, 0)), ((0, 0), (0, 1)), ((0, 0), (0, 0))]
    signs = [1, 1, 1, -1]  # use units of half mass
    zeros = set()
    for i, j in bits(2):
        cell = Counter()
        for (x, y), w in zip(pairs, signs):
            cell[x[i], y[j]] += w
        for v in bits(2):
            assert cell[v] >= 0
            if cell[v] == 0:
                zeros.add((i, j, v))
    allowed = [(x, y) for x, y in product(bits(2), repeat=2)
               if all((x[i], y[j]) != v for i, j, v in zeros)]
    assert not allowed
    assert all(x[0]+x[1]+y[1] <= 1 for x, y in pairs)
    assert sum(w*(x[0]+x[1]+y[1]) for (x, y), w in zip(pairs, signs)) == 3
    return len(allowed)

def tag_embedding():
    # Each data pair is fair on its chosen parity, independently per edge.
    # Odd cycle parity excludes one global distribution. Work at two labels.
    count = 0
    for tags in (1, 2, 3):
        unit = [tuple(int(t == i) for i in range(tags)) for t in range(tags)]
        zero = (0,)*tags
        for banks in product(bits(4), repeat=tags):
            for parity in ((0, 0, 0, 1), (1, 0, 1, 1)):
                assert sum(parity) % 2 == 1
                marg = {}
                totals = Counter()
                for label, mass in enumerate((F(1, 3), F(2, 3))):
                    for u, v in bits(2):
                        e = 2*u + v
                        # Add a convex fraction of the desired tables to the mean anchor.
                        for alpha in (F(1, 3), F(1)):
                            table = {(zero, x, zero, x ^ (parity[e] ^ label)): alpha*mass/2
                                     for x in range(2)}
                            for t, tag in enumerate(unit):
                                table[tag, banks[t][u], tag, banks[t][2+v]] = (1-alpha)/(2*tags)
                            for side, port in enumerate((u, v)):
                                key = (label, side, port, alpha)
                                gross = Counter()
                                for row, w in table.items():
                                    gross[row[2*side:2*side+2]] += w
                                assert marg.setdefault(key, gross) == gross
                            # Visible readings after subtracting the prescribed contributions.
                            corrected = [F(0)]*4
                            for (a, x, b, y), w in table.items():
                                assert a == b and sum(a) <= 1
                                for t, on in enumerate(a):
                                    assert not on or (x, y) == (banks[t][u], banks[t][2+v])
                                for i, read in enumerate((1, x, y, x*y)):
                                    corrected[i] += w*read
                                    for t, on in enumerate(a):
                                        left, right = banks[t][u], banks[t][2+v]
                                        corrected[i] -= w*on*(1, left, right, left*right)[i]
                            assert [z/alpha for z in corrected[:3]] == [mass, mass/2, mass/2]
                            totals[alpha, e] += corrected[3]/alpha
                            count += 1
                for (alpha, e), reading in totals.items():
                    assert reading == (F(1, 6) if parity[e] == 0 else F(1, 3))
    return count

def correlation():
    # h=2 anchors in one 3-bit block. Exhaust every support on that block.
    k = 3
    law = Counter()
    for tags in permutations(range(k), 2):
        for first in range(1 << k):
            for free in (0, 1):
                diff = sum(1 << j for j in tags) + free*(1 << (3-sum(tags)))
                law[first, first ^ diff] += 1
    n = sum(law.values())
    assert all(sum(w for (i, _), w in law.items() if i == z) == n//8 for z in range(8))
    for mask in range(256):
        u = F(mask.bit_count(), 8)
        hit = lambda i: mask >> i & 1
        both = F(sum(w*hit(i)*hit(j) for (i, j), w in law.items()), n)
        some = F(sum(w*(hit(i) | hit(j)) for (i, j), w in law.items()), n)
        assert abs(both-u*u) <= F(2, 3)*u*(1-u)
        assert some >= 2*u/(1+u+F(2, 3)*(1-u))
    return 256

if __name__ == "__main__":
    print("pooled totals", pooled())
    print("allowed atom pairs in the failed repair", incompatible())
    print("support laws", correlation())
    print("fractional tagged tables", tag_embedding())
