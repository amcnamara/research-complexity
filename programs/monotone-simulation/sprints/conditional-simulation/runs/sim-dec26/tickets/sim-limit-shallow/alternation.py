"""Exact small read-once trees and product-bias parameters for alternation.md."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
from math import comb, perm
from random import Random


def evaluate(values, fanins):
    for i, size in enumerate(fanins):
        op = any if (len(fanins)-1-i) % 2 == 0 else all
        values = [int(op(values[j:j+size])) for j in range(0, len(values), size)]
    assert len(values) == 1
    return values[0]


def semantic(pattern, fanins):
    free = [i for i, x in enumerate(pattern) if x == 1]
    values = [x//2 for x in pattern]
    outputs = []
    for mask in range(1 << len(free)):
        for j, pos in enumerate(free):
            values[pos] = (mask >> j) & 1
        outputs.append(evaluate(values, fanins))
    return sum(any(y != outputs[x ^ (1 << i)] for x, y in enumerate(outputs))
               for i in range(len(free)))


def mark(pattern, fanins):
    # State 0 forced low, 1 free, 2 forced high.
    layer = [(x, int(x == 1)) for x in pattern]
    for i, size in enumerate(fanins):
        op = max if (len(fanins)-1-i) % 2 == 0 else min
        prev, layer = layer, []
        for j in range(0, len(prev), size):
            group = prev[j:j+size]
            value = op(x for x, _ in group)
            layer.append((value, sum(c for _, c in group) if value == 1 else 0))
    return layer[0][1]


def pattern_weight(high, free, low, v):
    # All high slots: HH, HD or DH. Free: DD. All low: one or two Z.
    # With i mixed high and j double-Z low edges, remaining low partners
    # take arbitrary non-Z colours, after removing the high/free endpoints.
    total = 0
    for i in range(high+1):
        ways = comb(high, i)*2**i * perm(v, 2*high-i)*perm(v, 2*free+i)
        for j in range(low+1):
            total += (ways * comb(low, j)*2**(low-j) *
                      perm(v, low+j) * perm(2*v-2*(high+free), low-j))
    return Q(total, perm(3*v, 2*(high+free+low)))


def exact():
    v = 16
    weights = {(h, f): pattern_weight(h, f, 8-h-f, v)
               for h in range(9) for f in range(9-h)}
    mass = mean = slots = 0
    for pattern in product(range(3), repeat=8):
        weight = weights[pattern.count(2), pattern.count(1)]
        val = semantic(pattern, [2, 2, 2])
        assert val == mark(pattern, [2, 2, 2])
        mean += weight*val
        mass += weight
        slots += 1
    assert mass == 1
    rng = Random(31)
    for _ in range(300):
        pattern = [rng.randrange(3) for _ in range(16)]
        assert semantic(pattern, [2]*4) == mark(pattern, [2]*4)
    return slots, mean


def parameters(d, ell):
    with localcontext() as ctx:
        ctx.prec = 170
        p = D(7)/18
        beta = p if d % 2 == 0 else 1-p
        q = beta**ell
        ratio, size = D(ell)/beta, ell
        for i in range(2, d):
            c = d+1 if i == d-1 else 1
            r = int(c*ell/q)
            ratio *= r*q/(1-q)
            size *= r
            q = (1-q)**r
        m = int(D(2).ln()/q)
        assert m > size and D("0.68") < m*q < D("0.70")
        # Ratio of predicted corrected charge to ell^(d-1), excluding
        # the disjointness factor which tends to one.
        scaled = m*q*ratio/(ell**(d-1))
        assert D("0.5") < scaled < 50
        return round(scaled, 5)


if __name__ == "__main__":
    print("depth 3 patterns and exact mean", *exact())
    print("depth 4 seeded cases", 300)
    for depth in range(3, 7):
        print("depth", depth, "scaled charges", [parameters(depth, e) for e in (10, 20, 40)])
