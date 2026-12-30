"""Checks for the three sets in (41). Only the entropy comparisons use floats.

All 2-row binary signatures on 6 cells. The three sets have 2 cells each.
The overlap and signatures of the resulting differences use exact integers.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product, combinations
from math import log


def entropy(counts):
    n = sum(counts.values())
    return sum((v/n)*log(n/v) for v in counts.values())


def h(p):
    return -p*log(p)-(1-p)*log(1-p)


@lru_cache(None)
def noise(a, b):
    c = Counter()
    for j in range(4):
        s = (a if j & 1 else 0) ^ (b if j & 2 else 0)
        c[s] += 2**(2-j.bit_count())
    return c


@lru_cache(None)
def gain(a, b, v, den):
    z = noise(a, b)
    shifted = Counter()
    for k, count in z.items():
        shifted[k] += (den-1)*count
        shifted[k ^ v] += count
    return entropy(shifted)-entropy(z)


@lru_cache(None)
def cost(a, b, v, w, x, y):
    return sum(gain(j, k, i, 3) for i in (a, b) for j, k in ((v, w), (x, y)))


def check(cols):
    vals = range(64)
    sig = [0]*64
    for j, v in enumerate(cols):
        for x in vals:
            if x & (1 << j):
                sig[x] ^= v
    tol = 1e-12
    # Average both p-gains over *all* ordered partitions of a given signature.
    parts = 0
    for a, b in combinations(range(6), 2):
        rest = [j for j in range(6) if j not in (a, b)]
        for u in combinations(rest, 2):
            z = tuple(j for j in rest if j not in u)
            parts += cost(*(cols[j] for j in ((a, b) + u + z)))
    assert parts / 90 <= 2*(2/3)*log(len(set(sig))) + tol
    # For the fixed partition the two conditional noise variables are independent.
    counts = Counter()
    groups = defaultdict(list)
    for t in vals:
        x, y, z = t & 3, t & 12, t & 48
        obs = sig[x ^ y], sig[x ^ z]
        counts[obs] += (4**(2-x.bit_count())) * (2**(4-(y | z).bit_count()))
        groups[obs].append((x, y, z))
    a, b, u, v, w, z = cols
    info = entropy(counts)-entropy(noise(u, v))-entropy(noise(w, z))
    qgain = sum(gain(j, k, i, 5) for i in (a, b) for j, k in ((u, v), (w, z)))
    assert -tol <= info <= qgain + tol
    assert qgain <= cost(*cols)*h(1/5)/h(1/3) + tol
    seen = 0
    for triples in groups.values():
        for (x, y, z), (i, j, k) in combinations(triples, 2):
            e, f = x ^ i ^ y ^ j, x ^ i ^ z ^ k
            assert sig[e] == sig[f] == 0 and (e & f) == (x ^ i)
            seen += 1
    return seen


if __name__ == "__main__":
    total = sum(check(cols) for cols in product(range(4), repeat=6))
    print("4096 binary signatures, 90 partitions each, equal observations", total,
          "entropy tolerance", 1e-12)
