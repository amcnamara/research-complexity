"""Small late-calibration stress test. Natural logs, no dependencies."""
from itertools import combinations
from math import fsum, log, log1p, isclose
from collections import defaultdict

# The analytical tail comparison at the minimum allowed k.
assert 32 * 50**200 <= 51**200
assert 51 * (19 * 96 + 20) <= 49 * 20 * 96
assert 8 * 49**200 <= 50**200

# Six sites, two marked and r=1. Reduce the amplitude to 1/4.
words = range(64)
layouts = [sum(pair) for pair in combinations([1 << j for j in range(6)], 2)]


def perturb(x, layout):
    # 100 times real part, with the complement-centering rotation -1.
    a, b = [1 - 2 * bool(x & (1 << j)) for j in range(6) if layout >> j & 1]
    return int((-1j**x.bit_count() * (100 - (9+3j*a)*(9+3j*b))).real)


def noisy(y, layout):
    return sum(3**(2-z.bit_count()) * perturb(y ^ z, layout)
               for z in words if z & layout == z)


scale = 400 * 16
density = [[noisy(y, layout) for y in words] for layout in layouts]
assert all(sum(row) == 0 and max(map(abs, row)) < scale / 2 for row in density)
# The high-degree modulation itself has mean zero before taking real parts.
for layout in layouts:
    value = 0j
    for y in words:
        a, b = [1 - 2 * bool(y & (1 << j)) for j in range(6) if layout >> j & 1]
        g = (15+5j*a)*(15+5j*b) - (15+9j*a)*(15+9j*b)
        value += g
        assert int((-1j**y.bit_count() * g).real) * 4 == noisy(y, layout)
    assert value == 0


def setting(mask):
    groups = defaultdict(list)
    for y in words:
        groups[(y.bit_count(), (mask & y).bit_count() % 2)].append(y)
    return [(len(ys) / 64, [sum(row[y] for y in ys)/(scale*len(ys))
                             for row in density]) for ys in groups.values()]


bank = list(map(setting, layouts))
cost = max(fsum(u * x*x for u, xs in rows for x in xs)/len(layouts)
           for rows in bank)
# Real-history layout posterior from both signs, then target its mode.
# Null expectation still pays only the uniform layout average.
seen = set()
leaves = 0


def walk(depth, prob, pos, neg, accum):
    global leaves
    if not depth:
        leaves += 1
        final = -fsum(log(a*b) for a, b in zip(pos, neg))/(2*len(layouts))
        assert isclose(final, accum, abs_tol=2e-15)
        return prob * final
    index = max(range(len(layouts)), key=lambda j: pos[j]+neg[j])
    seen.add(index)
    total = 0.
    for u, xs in bank[index]:
        step = -fsum(log1p(-x*x) for x in xs)/(2*len(layouts))
        total += walk(depth-1, prob*u, [a*(1+x) for a, x in zip(pos, xs)],
                      [b*(1-x) for b, x in zip(neg, xs)], accum+step)
    return total


initial = [1.]*len(layouts)
total = walk(4, 1., initial, initial, 0.)
assert 0 < total <= 8*cost and len(seen) > 1
print("layouts, selected maps, leaves:", len(layouts), len(seen), leaves)
print("paired reverse divergence, cap:", total, 8*cost)
