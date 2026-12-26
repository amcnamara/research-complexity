"""Small checks of the covering charge, finite assignment and controls."""
from itertools import combinations, product
from math import comb


def mask(cols):
    return sum(1 << i for i in cols)


def covers():
    triples = hidden = 0
    # Translate the central support to zero. A fixed alternative is
    # covered by a packing centre of the same weight.
    for m in range(4, 10):
        for size in range(4, m+1):
            y = (1 << size)-1
            for z in map(mask, combinations(range(m), size)):
                if 4*(z ^ y).bit_count() > size:
                    continue
                for union in range(1 << m):
                    triples += 1
                    if y & ~union:
                        continue
                    hidden += 1
                    assert z & ~union & ~(z ^ y) == 0
                    assert 4*(z & union).bit_count() >= 3*size
    print("cover triples and hidden cases", triples, hidden)


def assign():
    # A finite public list. Detect a hidden change of a given distance
    # from membership only. Rarity is measured against this whole list.
    m = 7
    family = list(map(mask, combinations(range(m), 3)))
    partitions = list(product(range(3), repeat=m))
    by_change = {}
    for y in family:
        for z in family:
            diff = y ^ z
            if not diff or diff in by_change:
                continue
            places = [i for i in range(m) if diff >> i & 1]
            by_change[diff] = {j for j, labels in enumerate(partitions)
                               if len({labels[i] for i in places}) <= 1}
    rare = common = surviving = 0
    for y in family:
        occurrences = {}
        for z in family:
            if z != y:
                d = (z ^ y).bit_count()
                occurrences.setdefault(d, set()).update(by_change[y ^ z])
        exclude = set()
        for samples in occurrences.values():
            if len(samples)*2*m <= len(partitions):
                rare += 1
                exclude.update(samples)
            else:
                common += 1
        assert 2*len(exclude) <= len(partitions)
        for z in family:
            if y == z or not by_change[y ^ z]-exclude:
                continue
            surviving += 1
            assert len(occurrences[(y ^ z).bit_count()])*2*m > len(partitions)
    assert rare and common and surviving
    print("partitions, rare and frequent distances, surviving ordered pairs",
          len(partitions), rare, common, surviving)


def price():
    cases = 0
    for p, r in product(range(1, 9), range(1, 8)):
        blocks = (1 << (2*p+8))*r
        for t in range(4*r, 12*r+1):
            u = (3*t+3)//4
            # Integer version with the exact number of r-block unions.
            lhs = (1 << ((p+1)*t))*comb(blocks, r)*r**u
            assert lhs*(1 << t) <= blocks**u
            cases += 1
    print("tail bounds", cases)


def control():
    points = pairs = 0
    for ell in range(3, 11):
        for r in range(2, 6):
            s = r-1
            m = 40*(ell+r)
            p = m//3
            a = m-ell
            for used in range(2*ell+1):
                for free in range(s+2):
                    # At full retention. With the last free bit disabled
                    # the total only decreases and is still at least used.
                    for total in range(used, used+free+1):
                        truth = used >= ell
                        bit = (total+a > m+s) or (total+a >= m and truth)
                        assert truth == bit
                        points += 1
            for j in range(1, ell):
                # Common active core of ell-j. One active profile on
                # positives and one smaller on negatives.
                w = [ell-j+j, ell-j+j-1]
                child = [w[0], w[1]+s+1]
                orig = [child[0]+p-ell, child[1]+p-ell+1]
                assert orig == [p, p+r] and child == [ell, ell+s]
                assert w[1] < ell <= w[0]
                assert min(orig[1]-orig[0], child[1]-child[0]) == s
                assert a-(m-p) == p-ell
                pairs += 1
    print("threshold local cases and profiles", points, pairs)


if __name__ == "__main__":
    covers()
    assign()
    price()
    control()
