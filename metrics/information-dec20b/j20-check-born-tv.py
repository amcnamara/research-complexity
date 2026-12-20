"""Independent controls for shared-order block tests and adverse interleavings."""
from fractions import Fraction as F
from itertools import permutations, product


def gap(m):
    # Select all configurations honestly, retaining only one candidate test pair.
    dist = {}
    for bits in product((0, 1), repeat=m):
        survival = F(1, 2**(1+sum(bits)))
        for y in [0, 1]:
            dist[bits+(y,)] = (survival if y else 1-survival)/2**m
    assert sum(dist.values()) == 1 and min(dist.values()) > 0
    for i in range(m):
        weights = [sum(w for v, w in dist.items() if v[i] == x and v[-1])
                   for x in [0, 1]]
        assert weights[0] == 2*weights[1] > 0
    # For every background count, the inverse pair gives a negative entry.
    for k in range(m-1):
        a, c = F(1, 2**(m+1+k)), F(1, 2**m)
        p, q = c-a/2, c-a/4
        assert (3*p-2*q, p) == (c-a, c-a/2)
        x = p/(q-p)
        for _ in range(k+3):
            x = x/2-1
        assert x == -1
    return len(dist)


def intervals(order):
    # Three blocks on labelled sites, and one stray site.
    spans = []
    for sites in ((0,1), (2,3,4), (5,6)):
        positions = [order.index(i) for i in sites]
        spans.append((min(positions), max(positions)))
    peak = max(sum(a < cut <= b for a,b in spans) for cut in range(1,8))
    end, count = -1, 0
    for a,b in sorted(spans, key=lambda s:s[1]):
        if a > end:
            end, count = b, count+1
    assert count*peak >= 3
    return count, peak


def advance(v, t, symbol):
    a,b = v
    if symbol == t % 2:
        return a+1j*b, b-a
    return a+b, 1j*(a+b)  # singular


def norm2(v):
    return int(sum(x.real**2+x.imag**2 for x in v))


def gram_test():
    # Single complex scalar at the end. All entries remain small Gaussian
    # integers, exactly represented in binary64, including singular futures.
    def walk(v, start, bits):
        for i, bit in enumerate(bits, start):
            v = advance(v, i, bit)
        return v
    cases = 0
    for split in range(1, 7):
        for subset in product((0, 1), repeat=8-split):
            # Keep a sparse selection of suffix rows, sometimes none.
            rows = []
            for y in product((0,1), repeat=8-split):
                if sum(k*b for k,b in zip(subset,y)) % 2:
                    rows.append(tuple(walk(v,split,y)[0] for v in ((1,0),(0,1))))
            gram = [[sum(r[i].conjugate()*r[j] for r in rows)
                     for j in range(2)] for i in range(2)]
            for x in product((0,1), repeat=split):
                v = walk((1,1j),0,x)
                a = norm2([r[0]*v[0]+r[1]*v[1] for r in rows])
                b = sum(v[i].conjugate()*gram[i][j]*v[j] for i,j in product(range(2),repeat=2))
                assert a == b and abs(b)<2**50
                cases += 1
    return cases


if __name__ == "__main__":
    print("block cells",sum(gap(m) for m in range(1,10)))
    counts = {}
    for order in permutations(range(8)):
        key = intervals(order)
        counts[key] = counts.get(key,0)+1
    print("orders",sum(counts.values()),sorted(counts.items()))
    print("Gram sums",gram_test())
