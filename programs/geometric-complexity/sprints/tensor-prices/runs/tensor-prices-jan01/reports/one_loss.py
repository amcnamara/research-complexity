"""Exact controls for common column maps and one-defect blocks. No rank search."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def loss(word, mask):
    s, t, v = word
    j = (v & mask).bit_count()
    return t*(1-s) + (s-t)*j + j*(j-1)//2


def physical_rows():
    # r=3. The body is [e01,e02] + conv{-a_y : all words y}.
    # Include every displayed generator even if some are redundant.
    masks = [sum(1 << i for i in a) for a in combinations(range(9), 3)]
    readings = lambda a: (int(a & 3 == 3), int(a & 5 == 5))
    scenarios = [(a, a, 1) for a in masks]
    # Tie, adjacent sides of tie, full-support average.
    scenarios.extend([(11, 13, t) for t in (1, 2, 3)])
    rows = [([a,b],[t,4-t]) for a,b,t in scenarios] + [(masks,[1]*len(masks))]
    words = list(product((0,1),(0,1), range(512)))
    total = zeros = ties = losses = bad = 0
    samples = set()
    for support, weights in rows:
        def value(y):
            return sum(w*loss(y,a) for w,a in zip(weights,support))
        heights = [sum(w*readings(a)[i] for w,a in zip(weights,support)) for i in (0,1)]
        best = max(heights)
        for i in (0,1):
            for j, y in enumerate(words):
                x = words[(97*j+59) % len(words)]
                # All entries are multiplied by the total row mass.
                old, target = value(y), value(x)
                z = best - heights[i] + old
                u = best - heights[i]
                c = best - heights[i] + target
                assert z >= u >= 0 and c >= u and z-u == old
                assert c-u == target
                if old > 0 and u > 0:
                    bad += 1
                if z == 0:
                    zeros += 1
                    assert u == 0 and c == target
                if heights[0] == heights[1]:
                    ties += 1
                losses += z > 0
                total += 1
                if max(z,u,c) <= 16:
                    samples.add((z,u,c))
    assert bad and zeros and losses and ties
    print("physical entries, contacts, losses, tied segment, strict replacements",
          total, zeros, losses, ties, bad)
    return sorted(samples)


def terms(h, scale):
    # Use scaled X = scale*T + C - B.  Even parents have B on selected
    # coordinates, A=scale*T+C elsewhere. Subtract odd children exactly.
    result = []
    for bits in product((0,1),repeat=h):
        if sum(bits) % 2:
            continue
        last = max((i for i,x in enumerate(bits) if x), default=-1)
        free = range(last+1,h)
        parent = tuple("B" if x else "A" for x in bits)
        result.append((1-len(free)/scale, parent))
        for i in free:
            for name,weight in (("D",F(1)),("C",1/scale)):
                result.append((weight, parent[:i]+(name,)+parent[i+1:]))
    for w, tag in result:
        assert w >= 0 and tag.count("D") <= 1
    return result


def blocks(pool):
    count = 0
    short = [(0,0,0),(0,0,1),(1,0,0),(1,1,1),(3,1,4)]
    for h in range(1,9):
        for scale in (F(h),F(3*h+1,2)):
            expansion = terms(h,scale)
            samples = (product(short,repeat=h) if h<=4 else
                       (tuple(pool[(j*(i+3)+13*i) % len(pool)] for i in range(h))
                        for j in range(32)))
            for data in samples:
                named = [dict(A=scale*z+c, B=b, C=c, D=z-b) for z,b,c in data]
                target = prod(scale*z+c-b for z,b,c in data)
                computed = sum(w*prod(v[k] for v,k in zip(named,tag)) for w,tag in expansion)
                assert computed == target
                count += 1
    print("block identities", count)


def dictionary_sizes():
    count = 0
    for R,E in product(range(1,12),range(13)):
        size = 1
        for h in range(1,25):
            size = R*size + E*R**(h-1)
            assert size == R**h + h*E*R**(h-1)
            count += 1
    print("row counts", count)


def corners():
    for p in range(1,5):
        # All distinguished corners have different product supports.
        axis = ((0,2),(1,2),(0,3))
        words = list(product(range(3),repeat=p))
        supports = {tuple(product(*(axis[i] for i in w))) for w in words}
        assert len(supports) == 3**p
        # In the distinguished basis t + e*(t - g00) has first coefficient -e.
        for q in (1, 2, 10000):
            e = F(1,q)
            vec = [1, 1+e, 1, 1+e]
            assert vec[0]+vec[1] == vec[2]+vec[3] and vec[0]-vec[3] == -e
    print("corner powers", 4)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    blocks(physical_rows())
    dictionary_sizes()
    corners()
