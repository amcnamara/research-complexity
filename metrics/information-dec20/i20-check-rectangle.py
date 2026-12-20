"""Exact selected seed and shifted-noise test with a zero prior cell."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import prod


def prob(v, q):
    return prod(q if b else 1-q for b in v)


def trial(n, q):
    # Prior (1/2,1/2,0), first two rows BSC(q). Use BSC(c) then BSC(d).
    d = q/2
    c = (q-d)/(1-2*d)
    assert c*(1-d)+(1-c)*d == q
    words = list(product((0, 1), repeat=n))
    counts = defaultdict(F)
    anchored = defaultdict(F)
    joint = defaultdict(F)
    for x in words:
        # Exact acceptance enforces seed == X1. Message carries n-1 differences.
        j = (x[0], tuple(a ^ x[0] for a in x[1:]))
        for u, v, last in product(words, words, (0, 1)):
            t = tuple(a ^ b for a, b in zip(x, u))
            noise = tuple(a ^ b for a, b in zip(u, v))
            report = noise[1:]+(last,)
            mass = prob(u, c)*prob(v, d)*prob((last,), q)/2**n
            joint[x, report] += mass
            for i in range(n):
                context = (j, x[:i], t[i+1:])
                counts[i, context] += mass
                anchored[i, context, report[i]] += mass
    for x, z in product(words, repeat=2):
        assert joint[x, z] == prob(z, q)/2**n
    for (i, context), total in counts.items():
        j, _, future = context
        if future:
            noise_t = future[0] ^ j[0] ^ j[1][i]
            assert anchored[i, context, 1] == total*(1-d if noise_t else d)
        else:
            assert anchored[i, context, 1] == total*q
        # An independent conditional report copy has unshifted mass.
        x = (j[0],)+tuple(j[0] ^ a for a in j[1])
        assert sum(joint[x, z] for z in words if z[i]) == q/2**n
    return len(counts)


def product_check():
    # Both contexts have one tiny atom. Use the independent refresh lower bound.
    gamma = F(1, 2)
    k = 8
    num = 0
    for r in (F(1, 3), F(1, 2**40)):
        for a, b in product(range(5), repeat=2):
            x = (F(a, 2), F(1))
            y = (F(1), F(b, 2))
            avg = lambda w: (1-r)*w[0]+r*w[1]
            power = lambda w: [z**k for z in w]
            independent = avg(power(x))*avg(power(y))
            paired = avg(power([s*t for s, t in zip(x, y)]))
            assert gamma*independent+(1-gamma)*paired >= (avg(x)*avg(y))**k
            num += 1
    return num


if __name__ == "__main__":
    print("histories", sum(trial(3, F(1, m)) for m in (4, 2**40)))
    print("power checks", product_check())
