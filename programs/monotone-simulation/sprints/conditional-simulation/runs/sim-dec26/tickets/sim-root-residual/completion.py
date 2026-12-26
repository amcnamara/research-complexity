"""Exact small count, packing and histogram checks. No seed realization assumed."""
from itertools import combinations, product
from math import comb, prod


def price():
    checks = 0
    for low in product(range(1, 4), repeat=4):
        for delta in product(range(1, 3), repeat=4):
            high = [a+b for a, b in zip(low, delta)]
            raw = [comb(a, b) for a, b in zip(high, delta)]
            for mask in range(16):
                outside = [i for i in range(4) if mask >> i & 1]
                gap = sum(delta[i] for i in outside)
                assert prod(raw[i] for i in outside) <= comb(sum(high), gap)
                checks += 1
    return checks


def doubling():
    checks = 0
    for n in range(1, 11):
        # Two coordinates per pair, with choices represented as one bit.
        words = [sum(1 << (2*i+((x >> i) & 1)) for i in range(n))
                 for x in range(1 << n)]
        for i, j in combinations(range(len(words)), 2):
            assert (words[i] ^ words[j]).bit_count() == 2*(i ^ j).bit_count()
            checks += 1
    for d in range(1, 601):
        assert sum(comb(d, j) for j in range(d//4+1)) ** 8 <= 1 << (7*d)
    return checks


def cover():
    # Four blocks of three positions. In each choose one low bit or
    # two high bits. The centre and the high row need not agree.
    blocks = [tuple(range(3*j, 3*j+3)) for j in range(4)]
    lows = list(product(*blocks))
    highs = [set(range(12))-set(word) for word in lows]
    near = far = compared = 0
    for center in highs:
        for radius in (0, 1, 2, 3):
            groups = {}
            for x in lows:
                extra = sorted(set(x)-center)
                if len(extra) <= radius:
                    assert len(set(x) ^ center) <= 2*radius+4
                    near += 1
                else:
                    selected = extra[:radius+1]
                    hist = tuple(sum(i in block for i in selected) for block in blocks)
                    groups.setdefault(hist, []).append(x)
                    far += 1
            assert len(groups) <= comb(4+radius, radius+1)
            for y in highs:
                if len(y ^ center) > radius:
                    continue
                for needs, rows in groups.items():
                    # The test permits a different row for each block.
                    j = next(j for j, group in enumerate(blocks)
                             if len((y-center).intersection(group)) < needs[j])
                    assert all(row[j] not in y for row in rows)
                    assert not all(any(row[i] in y for row in rows) for i in range(4))
                    compared += 1
    return near, far, compared


if __name__ == "__main__":
    print("remaining costs", price())
    print("doubled distances", doubling())
    print("near, far, failed histogram matches", *cover())
