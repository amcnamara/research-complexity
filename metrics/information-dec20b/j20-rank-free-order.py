"""Free-order finite tests for the slot extraction and conditional bounds."""
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import isqrt
from random import Random

import numpy as np


def copies():
    # All interleavings and reversals of four two-letter intervals.
    cases = [0, 0]
    for order in permutations(range(8)):
        spans = [sorted([order.index(i), order.index(i+1)]) for i in range(0, 8, 2)]
        count, right, hit = 0, -1, 0
        for a, b in sorted(spans, key=lambda p: p[1]):
            if a > right:
                right = b
                count += 1
                hit = max(hit, sum(x < b <= y for x, y in spans))
        assert count*hit >= len(spans)
        cases[int(count < isqrt(len(spans)))] += 1
    print("interval cases, disjoint or crossing:", cases)


def cuts(order):
    # Crossing counts using odd and even starting labels in zero indexing.
    pair = [0, 0]
    seen = set()
    peak = 0
    for x in order:
        for y in (x-1, x+1):
            if 0 <= y < len(order):
                pair[min(x, y) % 2] += -1 if y in seen else 1
        seen.add(x)
        peak = max(peak, sum(pair))
        assert 2*max(pair) >= sum(pair)
    assert pair == [0, 0]
    return peak


def slot_case(order, groups, slots, length, quota, w, generator):
    n = groups*slots
    assert len(order) == n*length and set(order) == set(range(len(order)))
    a, b = [len(order)]*n, [-1]*n
    for j, x in enumerate(order):
        i = x//length
        a[i] = min(a[i], j)
        b[i] = max(b[i], j)
    assert cuts(order) <= w
    depth, edges = 0, 0
    for j, x in enumerate(order):
        i = x//length
        if a[i] == j:
            edges += depth
            depth += 1
        if b[i] == j:
            depth -= 1
        assert 0 <= depth <= w
    assert edges*2*(groups*quota)**2 <= slots**2
    for attempt in range(100):
        chosen = [i for g in range(groups)
                  for i in generator.sample(range(g*slots, (g+1)*slots), groups*quota)]
        chosen.sort(key=a.__getitem__)
        if all(b[x] < a[y] for x, y in zip(chosen, chosen[1:])):
            break
    else:
        raise AssertionError("no disjoint sample")
    out = {}
    while chosen:
        bins = [[] for _ in range(groups)]
        for idx, x in enumerate(chosen):
            g = x//slots
            bins[g].append(x)
            if len(bins[g]) == quota:
                break
        assert len(bins[g]) == quota and g not in out
        need = isqrt(quota)
        out[g] = next(z for z in combinations(bins[g], need)
                      if tuple(sorted(z)) in (z, z[::-1]))
        chosen = [x for x in chosen[idx+1:] if x//slots != g]
    assert len(out) == groups
    mask = set(x for z in out.values() for x in z)
    emitted = [i//length for i in order if i//length in mask]
    for group in out.values():
        for j in range(1, len(group)+1):
            labels = set(sorted(group)[-j:])
            positions = [p for p, x in enumerate(emitted) if x in labels]
            assert max(positions)-min(positions)+1 == len(positions) == j*length
    return edges


def slots():
    # Two different natural groups. Adversarial orders can alternate whole
    # halves, yielding a scattered original prefix despite small cuts.
    g, q, length, w = 2, 9, 3, 16
    m = 2*g*(w+1)*(g*q)**2
    n = g*m*length
    gen = Random(20261220)
    print("slots per group:", m)
    natural = list(range(n))
    for pieces in [1, 2, 4, 8]:
        ranges = [range(i*n//pieces, (i+1)*n//pieces) for i in range(pieces)]
        order = [x for row in zip(*ranges, strict=True) for x in row]
        if pieces == 2:
            assert sum(x < n//2 <= y for x, y in zip(order, order[1:])) == n//2
        edges = slot_case(order, g, m, length, q, w, gen)
        print("interleaving, peak, conflicts:", pieces, cuts(order), edges)
    slot_case(natural[::-1], g, m, length, q, w, gen)
    # Scramble within small batches, including order inside each slot.
    for i in range(0, n, 9):
        row = natural[i:i+9]
        gen.shuffle(row)
        natural[i:i+9] = row
    slot_case(natural, g, m, length, q, w, gen)
    gen.shuffle(natural)
    assert cuts(natural) > w


def affinity():
    rng = np.random.default_rng(173)
    checks = 0
    for pairs in range(1, 6):
        size = 2**pairs
        # Target square-root matrix is identity divided by sqrt(size).
        for rank, terminal in product([1, 2, 3], [1, 2, 5]):
            def rand(shape):
                return rng.normal(size=shape) + 1j*rng.normal(size=shape)
            a = np.einsum('il,ljk->ijk', rand((size, rank)), rand((rank, size, terminal)))
            a /= np.linalg.norm(a)
            aff = np.trace(np.linalg.norm(a, axis=2))/np.sqrt(size)
            assert aff**2 <= rank/size + 1e-12
            checks += 1
    # Exact count of successful split checks averaged over all three headers.
    for j in range(1, 9):
        assert sum(F(1, 2**z.count(0)) for z in product(range(3), repeat=j))/3**j == F(5, 6)**j
    print("complex terminal tests, header averages:", checks, j)


if __name__ == "__main__":
    copies()
    slots()
    affinity()
