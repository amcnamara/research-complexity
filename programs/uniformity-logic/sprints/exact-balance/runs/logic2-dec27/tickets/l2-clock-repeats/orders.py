"""Gap counts, repeat orders and the cost of an unknown initial offset."""
from collections import Counter
from itertools import accumulate, combinations, product
from math import comb

from windows import aliases, intervals


def compositions():
    total = 0
    for m in range(1, 17):
        for s in range(1, m+1):
            groups = Counter()
            h = (s+1)//2
            for subset in combinations(range(1, m+1), s):
                stops = (0, *subset, m+1)
                gaps = [v-u for u, v in zip(stops, stops[1:])]
                groups[sum(gaps[1::2])] += 1
                total += 1
            # h odd-index gaps and s+1-h even-index gaps, all positive.
            expected = Counter({d: comb(d-1, h-1)*comb(m-d, s-h)
                                for d in range(h, m+1-(s-h))})
            assert expected == groups and sum(groups.values()) == comb(m, s)
    print("positive gap compositions", total)


def tails():
    checks = nonzero = 0
    for m in (2**13+1, 2**16, 2**18+1, 2**20):
        dmax = (m-1)//4096
        for s in range(1, 130):
            h = (s+1)//2
            bad = sum(comb(d-1, v-1)*comb(m-d, s-v)
                      for v in (h, s+1-h) for d in range(v, dmax+1))
            assert (bad << (4*s)) <= comb(m, s)
            nonzero += int(bad > 0)
            checks += 1
    print("tail tests, nonzero tails", checks, nonzero)


def reordered():
    m = 7
    orders = [[(i*j+i*i+b) % m for j in range(m)]
              for b in range(2) for i in range(1, m)]
    B = len(orders)
    # Use actual, ordered bins. Each active bin contributes one
    # prescribed population at n=5, a=7.
    entire = sorted(aliases(), key=lambda v: (len(v), v))
    keys = entire[:B*m]
    k = len(keys[0])
    assert all(len(e) == k for e in keys)
    amp, ell = 32, 2*k+2*5+7+2
    Q = intervals(keys[0], ell)[2]
    last = 0
    for b in range(B):
        block = [intervals(e, ell) for e in keys[b*m:(b+1)*m]]
        assert all(x[2] == Q for x in block)
        for t in [z[0] for z in block]+[block[-1][1]]:
            assert t >= last
            last = t+Q
    minimum = B*(m+1)
    tested = 0
    for signs in product((-1, 0, 1), repeat=m):
        if not any(signs):
            continue
        good = 0
        charge = 0
        for order in orders:
            diff = list(accumulate((signs[i] for i in order), initial=0))
            odd = sum(v % 2 for v in diff)
            pairs = min(odd, len(diff)-odd)
            good += int(pairs >= 2)
            # Choose the best incoming discrepancy for this block alone.
            mid = sorted(diff)[len(diff)//2]
            best = sum(abs(v-mid) for v in diff)
            assert best >= pairs
            charge += best*amp*Q
        assert 2*good >= B and charge >= (B//2)*2*amp*Q
        minimum = min(minimum, charge//(amp*Q))
        tested += 1
    print("signed patterns, blocks, slots, minimum distance in window units",
          tested, B, m*B, minimum)


def quantized_singletons():
    checked = 0
    # Gaps with highly unequal weights, total weight 1000.
    weights = (1, 2, 1, 240, 2, 3, 1, 400, 1, 12, 1, 335, 1)
    assert sum(weights) == 1000
    cum = list(accumulate(weights))
    slots = range(1, len(weights))
    # Matching bucket counts guarantee proximity even across heavy gaps.
    by_bucket = {}
    for copies in range(1, 5):
        for pos in combinations(slots, copies):
            bucket = tuple(cum[p-1]//50 for p in pos)
            vals = [sum(u <= j for u in pos) for j in range(len(weights))]
            if bucket in by_bucket:
                other = by_bucket[bucket]
                price = sum(w*abs(a-b) for w, a, b in zip(weights, vals, other, strict=True))
                assert price < 50*copies
                checked += 1
            by_bucket[bucket] = vals
    print("unequal-weight collisions checked", checked)


if __name__ == "__main__":
    compositions()
    tails()
    reordered()
    quantized_singletons()
