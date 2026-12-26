"""All parity-mask orbits on nine raw inputs spanning three blocks.
Raw marginals are for n=2 and are only a stress test. The lifted array
is built on all 2^18 assignments before any constraints are imposed.
"""

from collections import Counter
from fractions import Fraction as F
from math import lcm, prod

from optional import assignments
from panel import hadamard, panel


def integerize(v):
    scale = lcm(*(x.denominator for x in v))
    a = [int(x*scale) for x in v]
    assert sum(a) == scale
    return a


def raw_tables():
    # Count block. First activity and the first two facing internal cuts.
    m = panel(2)
    a = [sum(m[j::8]) for j in range(8)]
    a = hadamard([v if j.bit_count() <= 2 else F(0)
                  for j, v in enumerate(hadamard(a))])
    a = integerize([v/8 for v in a])
    # Optional link. Both right activities and the first two facing cuts.
    b = [0]*16
    for r, v, _ in assignments(2):
        b[r & 15] += v
    # Pyramid. Source pair with moments 1, 1, 1, 0.
    p = [-1, 1, 1, 0]
    return a, b, p


def lift(tables):
    a, b, p = tables
    law = [a[t & 7] * b[t >> 3 & 15] * p[t >> 7] for t in range(512)]
    parity = [0, 1, 1, 0]
    arr = [law[sum(parity[(x >> (2*i)) & 3] << i for i in range(9))]
           for x in range(4**9)]
    denominator = sum(arr)
    assert denominator == (prod(map(sum, tables)) << 9)
    # 0 untouched, 1 one bit zero, 2 fixed 00, 3 fixed 01.
    # Both bit swaps and simultaneous complements preserve XOR.
    for i in range(9):
        step = 4**i
        for start in range(0, len(arr), 4*step):
            for j in range(start, start+step):
                u, v, w, z = arr[j:j+4*step:step]
                assert u == z and v == w
                arr[j:j+4*step:step] = (u+v+w+z, u+v, u, v)
    return arr, denominator


def local(table, width):
    result = []
    for words in range(4**width):
        mask = [(words >> (2*i)) & 3 for i in range(width)]
        value = sum(w for x, w in enumerate(table)
                    if all(b < 2 or (x >> i & 1) == b-2 for i, b in enumerate(mask)))
        if width == 3:
            left, right = (mask[0], mask[1]), (3, mask[2])
            hit = left == (2, 3)
        elif width == 4:
            left, right = (3, mask[2]), (mask[0], mask[3])
            hit = right == (2, 3)
        else:
            left = right = ()
            hit = 2 in mask
        if left and min(left+right) >= 2:
            hit |= (left == (3, 2)) != (right == (3, 2))
        result.append((value, hit, width-mask.count(0), mask.count(1),
                       prod((1, 4, 2, 2)[v] for v in mask)))
    return result


def audit():
    tables = raw_tables()
    data, den = lift(tables)
    a, b, p = [local(t, k) for t, k in zip(tables, (3, 4, 2))]
    stats = Counter()
    peak = [0]*4
    for x, value in enumerate(data):
        aa, bb, pp = a[x & 63], b[(x >> 6) & 255], p[x >> 14]
        touched = aa[2]+bb[2]+pp[2]
        partial = aa[3]+bb[3]+pp[3]
        assert value == aa[0]*bb[0]*pp[0] << (9-touched)
        witnesses = aa[1]+bb[1]+pp[1]
        assert abs(value) << (2*witnesses+partial) <= den
        peak[witnesses] = max(peak[witnesses], abs(value))
        stats["masks"] += aa[4]*bb[4]*pp[4]
        if witnesses and aa[2] and bb[2] and pp[2]:
            stats["mixed orbits"] += 1
            stats["mixed with singletons"] += partial > 0
            stats["triple nonzero"] += witnesses == 3 and value != 0
    assert stats["masks"] == 9**9 and stats["triple nonzero"]
    print("orbits", len(data), dict(stats))
    print("absolute peaks by number of blocks hit", *(F(x, den) for x in peak))


if __name__ == "__main__":
    audit()
