"""Finite comparison of formal subsets and contiguous changes on chains."""
from itertools import product, accumulate


def compositions(n):
    if not n:
        yield ()
    for i in range(1, n+1):
        for tail in compositions(n-i):
            yield (i,) + tail


def scenario(weights, lengths, stats):
    r = len(weights)
    chains = []
    p = 0
    for u in lengths:
        chains.append(list(accumulate(weights[p:p+u], initial=0)))
        p += u
    levels = list(product(*(range(u+1) for u in lengths)))
    costs = {x: sum(row[i] for row, i in zip(chains, x)) for x in levels}
    # Minimum cost for a change of exactly j positions in the product order.
    cheapest = [None]*(r+1)
    for low in levels:
        for high in levels:
            if all(i <= j for i, j in zip(low, high)):
                n = sum(high)-sum(low)
                if cheapest[n] is None or cheapest[n] > costs[high]-costs[low]:
                    cheapest[n] = costs[high]-costs[low]
    unrestricted = list(accumulate(sorted(weights), initial=0))
    assert all(a <= b for a, b in zip(unrestricted, cheapest))
    spans = range(sum(weights)+1) if r <= 5 else (0, 1, r//2, 97, 98, sum(weights)-1)
    for d in spans:
        t = max(j for j, c in enumerate(cheapest) if c <= d)
        free = max(j for j, c in enumerate(unrestricted) if c <= d)
        stats["cases"] += 1
        stats["fewer"] += t < free
        stats["twice better"] += 2*t < free
        if t == r:
            stats["direct"] += 1
            continue
        k, c = t+1, cheapest[t+1]
        # Cumulative weight in units of c/k. Multiply everything by c.
        assert c > d
        extra = [list(accumulate((k*w-c*i for i, w in enumerate(row)), max))
                 for row in chains]
        width = min(2*t, r)
        for x in levels:
            q = sum(x)
            z = sum(row[i] for row, i in zip(extra, x))
            gap = c*q+z-k*costs[x]
            assert 0 <= gap <= t*c
            stats["levels"] += 1
            stats["tight"] += gap == t*c and t > 0
            # Thresholds on the one grouped real score, counted as bits.
            if width == r:
                continue
            for a in range(-d-1, sum(weights)+2):
                flags = max(0, min(r+width+2, r+1+(z-k*a)//c))
                assert costs[x] < a or q+flags >= r+1
                assert costs[x] > a+d or q+flags <= r+1+width
                stats["endpoints"] += 1


def run():
    stats = dict.fromkeys(("cases", "fewer", "twice better", "direct",
                           "levels", "tight", "endpoints"), 0)
    for r in range(1, 6):
        for lengths in compositions(r):
            for weights in product((0, 1, 3), repeat=r):
                scenario(weights, lengths, stats)
    for j in (3, 9, 32):
        scenario((1, 97)*j, (2*j,), stats)
    assert min(stats.values()) > 0
    return stats


if __name__ == "__main__":
    print(run())
