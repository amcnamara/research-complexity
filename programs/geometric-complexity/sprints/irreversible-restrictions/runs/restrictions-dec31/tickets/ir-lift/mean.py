"""Exact numerical bookkeeping for (8)-(9), including a disjoint spike."""

from fractions import Fraction as F
from itertools import product
from math import comb


def check(s=8):
    masks = range(1 << s)
    layer = [a for a in masks if a.bit_count() == s // 4]
    selected = set(layer[::3])
    p = F(len(selected) * 3**(s - s // 4), 4**s)
    eta = F(1, 128)

    def table(a, b):
        if a not in selected:
            return 0
        h = (a & b).bit_count()
        if h:
            return eta if h == 1 else 10**30
        spike = (a | b) == (1 << s) - 1
        return 1 + eta * 3**(s - s // 4) * int(spike)

    # Use ordered patterns 00, 10, 01. For each coordinate, the other
    # coordinates are independent under the same three-pattern law.
    def pairs(skip=None):
        bits = [1 << i for i in range(s) if i != skip]
        for seq in product(range(3), repeat=len(bits)):
            a = sum(v for v, t in zip(bits, seq, strict=True) if t == 1)
            b = sum(v for v, t in zip(bits, seq, strict=True) if t == 2)
            mass = F(2**seq.count(0), 4**len(bits))
            yield a, b, mass

    vals = list(pairs())
    assert sum(prob for a, b, prob in vals if a in selected) == p
    assert sum(prob * abs(table(a, b) - int(a in selected)) for a, b, prob in vals) == eta * p
    assert max(table(a, b) for a, b, _ in vals) > 6
    total, hits, hit_rows = 0, 0, 0
    for i in range(s):
        bit = 1 << i
        for a, b, prob in pairs(i):
            total += prob * (table(a | bit, b) + table(a, b | bit) - table(a, b))
            hits += prob * table(a | bit, b | bit)
            hit_rows += prob * int((a | bit) in selected)
    assert hit_rows == p * s and hits == p * s * eta
    # Regrouping (9) by original disjoint entries yields this same sum.
    assert total == sum(prob * (6 * (a | b).bit_count() - 2 * s) * table(a, b)
                        for a, b, prob in vals)
    assert (total - hits) / 8 >= (1 - 5 * eta) * s * p / 8
    assert (1 - 29 * eta) / (8 * (1 + eta)) == F(33, 344) > F(1, 11)
    assert p >= F(len(selected), comb(s, s // 4) * (s + 1))
    print(f"s={s}, selected {len(selected)}/{len(layer)}, row mass {p} under both laws")


if __name__ == "__main__":
    check()
