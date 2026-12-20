"""Exact selector checks on uniform binary blocks, without simulating asymptotics."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def parity(x):
    return x.bit_count() % 2


def fibers(m):
    size = 1 << m
    full = size-1
    patterns = range(size)
    fixed = [0,0]
    best = 0
    for mask,seen in product(patterns,repeat=2):
        outcomes = [0,0]
        for d,j in product(patterns,range(2)):
            images = Counter()
            repairs = set()
            for missing in patterns:
                g = (seen & mask) | (missing & ~mask)
                h = (missing & mask) | (seen & ~mask)
                header = (g^h)&1
                output = (g^h) ^ (full*(parity(d&h) ^ (j*header)))
                images[output] += 1
                repairs.add((output,header))
            assert len(repairs)==size
            assert set(images.values())=={1+(j^parity(mask&d))}
            outcomes[j] += len(images)
            fixed[j] += len(images)
        best += max(outcomes)
    expected = [F(3,4)+F(1,4*size),F(3,4)-F(1,4*size)]
    assert [F(count,size**4) for count in fixed]==expected
    assert F(best,size**4)==expected[0]
    return 2*size**4


def two_blocks():
    # For k=m=2 test all binary advice rules (partitions of 16 masks).
    # Grant the two label words to Alice and Bob before advice.
    rows = []
    for d in range(16):
        row = [0]*4
        for mask in range(16):
            v = d&mask
            target = parity(v&3)+2*parity(v>>2)
            row[target] |= 1<<mask
        rows.append(row)
    best = 0
    for advice in range(1<<16):
        wins = 0
        for row in rows:
            wins += max((a&advice).bit_count() for a in row)
            wins += max((a&~advice).bit_count() for a in row)
        best = max(best,wins)
    print('best all-good prediction with one bit',F(best,256))
    assert best < 256
    # Direct Walsh column orthogonality on every nonempty subset.
    for support in (3,12,15):
        for u,v in product(range(16),repeat=2):
            corr = sum((-1)**parity((u^v)&mask&support) for mask in range(16))
            assert corr==16*(not ((u^v)&support))


if __name__ == '__main__':
    print('word and branch cases',sum(fibers(m) for m in range(1,6)))
    two_blocks()
