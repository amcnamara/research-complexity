"""Finite checks for controls.md. Tiny spans only, no hardness claim."""
from itertools import combinations, product
from math import comb


def sums(xs):
    a = {0}
    for x in xs:
        a |= {v ^ x for v in a}
    return a


def switches():
    # Three independent targets with repeated left/right permissions.
    z, left, right, data = (1 << i for i in range(4))
    count = 0
    for a, b in product(range(4), repeat=2):
        for l, r, x in product(range(2), repeat=3):
            bits = [0]*8
            bits[a], bits[b+4] = l, r
            raw = [z ^ right, z ^ left ^ data]
            raw.extend(t for t, on in zip([left]*4+[right]*4, bits) if on)
            if x:
                raw.append(data)
            assert (z in sums(raw)) == bool(r or l and x)
            count += 1
    return count


def interfaces():
    # As in reread.py but use two blocks and test ALL transfer settings.
    z, l, r, h, k, u, v = (1 << i for i in range(7))
    regions = [[u, u ^ z ^ l, u ^ h, z ^ h],
               [v, v ^ z ^ l, v ^ k, z ^ k], [l], [r], [r ^ z]]
    count = 0
    for state in product((0, 1), repeat=sum(map(len, regions))):
        it = iter(state)
        raw = []
        reach = {0}
        for cols in regions:
            part = [x for x in cols if next(it)]
            raw.extend(part)
            # Only the three shared coordinates may remain nonzero.
            effects = {x for x in sums(part) if x < 8}
            reach = {a ^ b for a in reach for b in effects}
        assert reach == {x for x in sums(raw) if x < 8}
        count += 1
    return count


def replicas():
    checks = 0
    for n, d, k in [(3, 3, 2), (4, 3, 3)]:
        choices = [set(i*d+j for i, j in enumerate(y))
                   for y in product(range(d), repeat=n)]
        for m in range(k, 6):
            for support in combinations(range(n*d), m):
                bad = sum(len(x.intersection(support)) >= k for x in choices)
                assert bad*d**k <= comb(m, k)*len(choices)
                checks += 1
    return checks


def padding():
    checks = 0
    for p in range(1, 33):
        for w in range(1, p+1):
            levels = (p+w)//w
            K = 1 << (levels-1).bit_length()
            start = 2*p+3
            for x in range(p+1):
                j = x//w
                enabled = start-(K-1)*w
                for i in range(K.bit_length()-1):
                    if not (j >> i & 1):
                        enabled += w << i
                assert 0 <= enabled <= start
                assert start <= x+enabled < start+w
                checks += 1
    return checks


if __name__ == "__main__":
    for fun in (switches, interfaces, replicas, padding):
        print(fun.__name__, fun())
