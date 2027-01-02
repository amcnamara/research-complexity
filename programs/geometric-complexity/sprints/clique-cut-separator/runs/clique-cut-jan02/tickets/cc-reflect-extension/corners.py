"""Signed controls and a limitation of the guarded count plus degree tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, lcm
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from controls import block_pairs, field_size, table  # noqa: E402


def scaled_loss(y, s, r):
    return sum(z*(2-r*((i in s)+(j in s))+r*(r-1)*(i in s and j in s))
               for (i, j), z in y.items())


def name(y, rng=None):
    out = {}
    for e, z in y.items():
        t = 2 if rng is None else rng.getrandbits(300)
        out[e] = max(z, 0)+t, max(-z, 0)+t
    return out


def decode(x):
    return {e: a-b for e, (a, b) in x.items()}


def hamming(x, y):
    return sum((a ^ b).bit_count() for e in x for a, b in zip(x[e], y[e]))


def weight(x):
    return sum(a.bit_count()+b.bit_count() for a, b in x.values())


def nearest(r, rng):
    chosen = set(range(r))
    L = r*(r-1)
    # K copies of all one- or two-hit masks through each named edge.
    power = 12
    tie = {}
    for i, j in combinations(range(3*r), 2):
        t = (i in chosen)+(j in chosen)
        tie[i, j] = sum(comb(r-t, a-t)*comb(2*r-2+t, r-a-2+t)
                        for a in (1, 2) if a >= t) << power
    assert scaled_loss(tie, chosen, r) == 0 and min(tie.values()) > 0
    original = name(tie)
    near = original.copy()
    a, b = near[0, r]
    near[0, r] = a+1, b
    assert hamming(near, original) == 1
    assert scaled_loss(decode(near), chosen, r) == 2-r
    trade = {(0, 1): 1, (r, r+1): 1, (0, r+1): -1, (1, r): -1}
    cases = [original, near]
    for sign in (1, -1):
        shifted = original.copy()
        for e, coefficient in trade.items():
            a, b = shifted[e]
            shifted[e] = a+int(coefficient == sign), b+int(coefficient != sign)
        assert hamming(original, shifted) == 4
        assert weight(shifted) % 2 == weight(original) % 2
        assert scaled_loss(decode(shifted), chosen, r) == sign*L
        cases.append(shifted)
    before = None
    for i, word in enumerate(cases):
        y = decode(word)
        assert decode(name(y, rng)) == y
        deg = Counter()
        for (a, b), w in y.items():
            deg[a] += w
            deg[b] += w
        if i == 0:
            before = deg
        elif i > 1:
            assert before == deg
        if r >= 11:
            assert any({j for j in deg if deg[j] <= t} == chosen
                       for b in range(max(deg.values()).bit_length()+1)
                       for t in (1 << b, (3 << b)//2))
    return len(cases)


def small():
    size = field_size(5)
    free = block_pairs(Q(5, 2))
    assert min(table(free).values()) == Q(1, 16)
    tie, bad = block_pairs(Q(2)), block_pairs(Q(3, 2))
    assert min(table(tie).values()) == 0
    for b in (0, 1, 37, 257, 2048):
        eps = Q(1, 2**b)
        vals = [(1-eps)*s+eps*t for s, t in zip(tie, bad)]
        denominator = lcm(*(q.denominator for q in vals))
        y = {(i, j): int(denominator*vals[(i >= 5)+(j >= 5)])
             for i, j in combinations(range(15), 2)}
        assert all(z.bit_length()+2 < size for z in y.values())
        assert scaled_loss(decode(name(y)), set(range(5)), 5) == -20*denominator*eps/8
    # All names at toy width five on one pair, including the zero diagonal.
    for a, b in product(range(32), repeat=2):
        val = decode({(0, 1): (a, b)})[0, 1]
        assert (val < 0) == (a < b) and (val == 0) == (a == b)


def missed(r):
    total = (Q(3, 2), Q(3, 2), Q(r-3))
    h = [v/r for v in total]
    inside = [v*(v-1)/(r*(r-1)) for v in total]
    scale = 4*r*r*(r-1)
    pairs = [(i, j) for i, j in combinations(range(3), 2)]
    cross = {(i, j): h[i]*h[j] for i, j in pairs}
    assert all(z > 0 and (scale*z).denominator == 1 for z in inside+list(cross.values()))
    assert all((r-1)*inside[i]+sum(r*h[i]*h[j] for j in range(3) if j != i)
               == (r-1)*h[i] for i in range(3))
    assert h[0] == h[1] < h[2]
    # Eight times scale clears the denominators in the cut expression.
    unit = 8*scale
    singleton = [int(unit*z) for z in h]
    diagonal = [int(unit*z) for z in inside]
    between = {e: int(unit*z) for e, z in cross.items()}
    checked = failures = 0
    for p in product(range(r+1), repeat=3):
        value = unit+sum(comb(x, 2)*diagonal[i]-x*singleton[i] for i, x in enumerate(p))
        value += sum(p[i]*p[j]*between[i, j] for i, j in pairs)
        if 3*(p[0]+p[1]) <= 2*r or (p[0] == p[1] and p[0] in (0, r)):
            assert value >= 0
            checked += 1
        if value < 0:
            failures += 1
        if p in ((r, 0, 0), (0, r, 0)):
            assert 8*value == -unit
    assert failures
    return checked, failures


if __name__ == "__main__":
    rng = Random(3181)
    print("boundary arrays", sum(nearest(r, rng) for r in (4, 5, 11, 17, 32)))
    small()
    print("one-pair names", 32**2)
    for size in (11, 12, 17, 32):
        print("r, passing controls, negative profiles", size, *missed(size))
