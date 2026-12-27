"""Checks for the adaptive partition, raw masking and relative estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, e, log


def local():
    count = 0
    for b in range(3, 7):
        for h in range(1, 1 << b):
            pivot = h.bit_length()-1
            for delta in range(1 << b):
                projected = delta ^ (h if delta & (1 << pivot) else 0)
                for first in set(range(b)) - {pivot}:
                    test = (projected >> first) & 1
                    for noise in (0, 1):
                        c, second = ((noise, noise) if test else
                                     (0, int(projected == 0)))
                        assert c == test * noise
                        assert (c ^ second) == (delta in (0, h))
                        count += 1
    print("local mask tests", count)


def groups():
    # Fourteen word bits plus two parities, with any seven independent.
    # Enumerate the short relations against every rank-one prefix.
    words = 14
    basis = [1 << i for i in range(words)] + [127, 127 << 7]
    ends = {14: (1, 4), 15: (9, 13)}
    relations = {}
    for k in (1, 2):
        for s in combinations(range(len(basis)), k):
            v = sum(basis[i] for i in s) if k == 1 else basis[s[0]] ^ basis[s[1]]
            assert v not in relations and v != 0
            relations[v] = s
    tests = 0
    for mask in range(1, 1 << words):
        dropped = set(relations.get(mask, ()))
        dropped.update(i for j in list(dropped) for i in ends.get(j, ()))
        span = {0, mask}
        for i in dropped:
            span |= {x ^ basis[i] for x in span}
        for row, s in relations.items():
            if dropped.isdisjoint(s):
                assert row not in span
                tests += 1
    print("joint closure tests", tests)


def adaptive():
    # Ordered lists of four 4-bit words, pairing and selection based on
    # the parity answers. Include cells that force a collision.
    pairs = list(combinations(range(4), 2))
    by_path, equal, distinct, unique = Counter(), Counter(), Counter(), Counter()
    selected = Counter()
    for data in product(range(16), repeat=4):
        left = data[0] == data[1]
        second = (data[2] ^ data[3]) & 1 if left else (data[1] >> 1) & 1
        path = left, second
        fixed = {0, 1} if not left else {0, 1, 2, 3}
        key = path, tuple(data[i] for i in sorted(fixed))
        by_path[key] += 1
        hits = [i for i, (a, b) in enumerate(pairs) if data[a] == data[b]]
        for i in hits:
            equal[key, i] += 1
        if not hits:
            distinct[key] += 1
        if len(hits) == 1:
            unique[key, hits[0]] += 1
        choices = (int(left), 3+second)
        for i in choices:
            a, b = pairs[i]
            selected["length"] += 1
            selected["hit"] += (data[a] ^ data[b]) in (0, i+1)
    outside_u = outside_v = 0
    for key in by_path:
        fixed = set(range(len(key[1])))
        for i, (a, b) in enumerate(pairs):
            if fixed.isdisjoint((a, b)):
                assert by_path[key] == 16*equal[key, i]
                assert F(16*16, 16-3) * distinct[key] == 16*16*unique[key, i]
            else:
                outside_u += by_path[key]
                outside_v += 16*equal[key, i]
    assert outside_v == outside_u
    # Prefix tests all four bits of a difference, then one parity.
    # The first pair is always marked. The last pair is marked only
    # if the first difference is zero. There is one index per pair here.
    marked = 16**4 + 16**3
    assert 16*selected["hit"] <= 2*(selected["length"] + marked)
    print("adaptive prefix cells", len(by_path), "outside mass numerator", outside_u)


def tails():
    # Eight symbols with the last equal to the XOR of seven independent ones.
    counts = Counter()
    for x in product(range(4), repeat=7):
        last = 0
        for a in x:
            last ^= a
        y = x + (last,)
        counts[y[0], y[1], y[2] == 0, all(y[i] != 0 for i in range(3, 8))] += 1
    for a, b in product(range(4), repeat=2):
        denom = sum(counts[a, b, True, event] for event in (False, True))
        assert denom == 4**4
        actual = F(counts[a, b, True, True], denom)
        assert abs(actual - F(3, 4)**5) <= comb(5, 4)*F(1, 4)**4
    print("fixed-atom relative controls", 16)
    for w in (256, 512, 1024, 2048):
        m = 1 << w
        L = w**3
        K = 10*L
        a = 2*w-2*(w-1).bit_length()
        assert a <= 2*w-2
        assert w-6+4*w*m//64 - 2*w*m//16 < 0
        assert 3*K*((1 << (w//2))+1) <= m//64
        assert (4*w+w**3//8)*2*w <= w**4
        assert L*log(4*e*w*w/L) + 8*w*w < -w*w
        assert 2*L+2*(10*w)+2 <= 4*L
    print("parameter checks", 4)


if __name__ == "__main__":
    local()
    groups()
    adaptive()
    tails()
