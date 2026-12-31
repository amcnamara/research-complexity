"""Finite checks for separated histories. No search for lifts or factorizations."""
from itertools import permutations, product
from math import comb


def tail_cuts():
    # Two selectors, two tested controls. An element encodes (selector, 2 bits).
    # At depth one repeat a uniformly chosen suffix twice, and use its
    # complement once. At depth two the entire opposite prefix is known.
    rows = []
    for a, b in product(range(4), repeat=2):
        for suffix in product(range(2), repeat=2):
            masks, pay = [], []
            for h in (1, 2):
                matching, probes = set(), []
                for j, bits in enumerate((a, b)):
                    matching.update(4*j+x for x in range(4)
                                    if x >> (2-h) == bits >> (2-h))
                    if h == 1:
                        mark = 4*j + ((bits & 2) ^ 2) + suffix[j]
                        probes.extend((mark, mark, mark ^ 1))
                    else:
                        probes.extend([4*j + (bits ^ 1)] * 3)
                masks.append(matching)
                pay.append(probes)
            assert all(not q.intersection(p) for q, p in zip(masks, pay))
            rows.append((masks, pay))

    # The best cut disjoint from the matching set stops exactly before
    # the first matching element. Compare all cuts on all strict chains.
    scores = []
    for mask in range(256):
        A = {i for i in range(8) if (mask >> i) & 1}
        scores.append(bytes(max([0]+[sum(x in A for x in probes)
                            for m, probes in zip(masks, pay) if not m & A])
                            for masks, pay in rows))
    n = 0
    for order in permutations(range(8)):
        mask, cuts, ranks = 0, [scores[0]], [0]*8
        for k, i in enumerate(order):
            mask |= 1 << i
            cuts.append(scores[mask])
            ranks[i] = k
        for (masks, pay), levels in zip(rows, zip(*cuts)):
            best = 0
            for m, probes in zip(masks, pay):
                stop = min(ranks[x] for x in m)
                best = max(best, sum(ranks[x] < stop for x in probes))
            assert best == max(levels)
            n += 1
    return n


def windows():
    # Two points in the observation domain, half-unit payments.
    # A row at each entry avoids the matching subset and places arbitrary
    # payments at the other points. The artificial first match is universal.
    cases = [(M, p) for M in range(4) for p in product(range(3), repeat=2)
             if all(v == 0 or not ((M >> x) & 1) for x, v in enumerate(p))]
    n = 0
    for trial in product(cases, repeat=4):
        past = [(3, 0)]
        signed = [0, 0]
        last = 0
        for M, pay in trial:
            nxt = max(d + max([0]+[p for x,p in enumerate(pay)
                                   if (m >> x) & 1]) for m,d in past)
            assert last <= nxt <= last+2
            for x, p in enumerate(pay):
                if (M >> x) & 1:
                    signed[x] = nxt
                assert signed[x] == max(d for m,d in past+[(M,nxt)]
                                        if (m >> x) & 1)
                assert p <= sum(signed[x] < z for z in range(nxt-1, nxt+1))
            past.append((M, nxt))
            last = nxt
        n += 1
    return n


if __name__ == "__main__":
    assert 10**10 < 2**5 * 9**9
    assert 3**5 * 2**2 < 4**5
    for n in range(1, 257):
        assert sum(comb(n,k) for k in range(n//10+1))**2 < 2**n
    print("small balls", 256)
    print("interval lists", windows())
    print("chain and probe cases", tail_cuts())
