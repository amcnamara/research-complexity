"""Exact common interpolation and pivot check for the frequently switching table."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import prod
from random import Random
from blocks import rank, signs, weighted

H, B = 3, 8
M = H*B
N = 2**(H-1)
OFFSETS = (0, 1, 0, 1)


def block(start):
    return [(start+i) % M for i in range(H)]


def check():
    full = (1 << M)-1
    masks = [sum(1 << r for r in range(M) if ((r//H) >> bit) & 1) for bit in range(3)]
    labels = [sum(1 << i for i, v in enumerate(z) if v) for z in product((0, 1), repeat=3)]
    shifts = {sum(1 << r for r in range(M) if ((r//H) & a).bit_count() % 2)
              for a in labels}
    shifts |= {full ^ shift for shift in shifts}
    assert len(shifts) == 16 and min(v.bit_count() for v in shifts if v) == 12

    # Assemble the four ordinary lookup tables for one output, times N in Fourier space.
    # Each sign block uses all odd characters as a basis.
    branches = []
    for offset in OFFSETS:
        rows = {}
        for t in range(B):
            bits = block(H*t + offset)
            for subset in ((0,), (1,), (2,), (0, 1, 2)):
                key = sum(1 << bits[i] for i in subset)
                row = rows[key] = [0]*(B*N)
                for k, w in enumerate(signs(H-1)):
                    row[N*t+k] = prod(((1,)+w)[i] for i in subset)
        branches.append(rows)
    low = sorted(set.union(*(set(rows) for rows in branches)))
    assert len(low) == M+2*B

    # Exact test for all singletons. On even anchors a character and its
    # complement agree, so a row sign and column order are the only changes.
    spectrum = {s ^ w for s in low for w in shifts}
    assert len(spectrum) == 16*len(low)
    for r in range(M):
        assert len([v for v in spectrum if v & (1 << r)]) == 8*len(low)
        assert all(full ^ v in spectrum for v in spectrum)

    rng = Random(2026)
    groups = defaultdict(list)
    for _ in range(2048):
        x = rng.randrange(1 << M)
        if x.bit_count() % 2 == 0:
            tag = tuple((x & w).bit_count() % 2 for w in masks)
            groups[tag].append([(-1)**(x & s).bit_count() for s in low])
    assert len(groups) == 8 and all(rank(g) == len(low) for g in groups.values())
    print("anchor group counts", sorted(map(len, groups.values())),
          "total interpolation rank", 8*len(low))

    # The nonconstant contrasts all shift to a singleton at every r.
    # Each extra shift with both selector bits absent is a sum of those contrasts.
    contrasts = []
    for key in low:
        for a, b in [(-1, 1), (1, -1), (-1, -1)]:
            contrasts.append([w*v for arm, w in zip(branches, (1, a, b, a*b))
                              for v in arm.get(key, [0]*(B*N))])
    costs = [Fraction(p, 16*N) for p in (13, 1, 1, 1) for _ in range(B*N)]
    assert sum(costs) == B
    assert rank(contrasts) == 4*B*N-M
    price = weighted(contrasts, costs)
    assert price == B - M*costs[0]
    loss = M*(M-1)*price
    assert loss == 1725
    print("all outputs", M, "cost", B*M, "pivot price", price*M,
          "sample loss", loss, "ordinary loss", M*M//2-B*M)


if __name__ == "__main__":
    assert __debug__
    check()
