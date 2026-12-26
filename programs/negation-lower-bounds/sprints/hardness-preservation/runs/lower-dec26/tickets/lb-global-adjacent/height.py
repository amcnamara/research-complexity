"""Finite degree-list and omission-permission checks. No graph search."""
from collections import Counter
from itertools import combinations, product
from math import comb


def upper(n):
    edges = list(combinations(range(n), 2))
    stats = Counter()
    for bits in range(1 << len(edges)):
        deg = [0]*n
        y = [e for k, e in enumerate(edges) if bits >> k & 1]
        for u, v in y:
            deg[u] += 1
            deg[v] += 1
        for r in range(1, min(deg)+1):
            high = {i for i in range(n) if deg[i] > r}
            extra = sum(max(0, f-r-1) for f in deg)
            b = len(high)
            hh = sum(i in high and j in high for i, j in y)
            inc = sum(i in high or j in high for i, j in y)
            assert hh+inc == b*(r+1)+extra
            for a in range(b+1):
                if (n*r+a) % 2:
                    continue
                d = len(y)-(n*r+a)//2
                g = b-a
                assert g+extra == 2*d
                stats['lists'] += 1
                stats['positive_tail'] += extra > 0
                for mask in combinations(high, a):
                    slack = [deg[i]-r-(i in mask) for i in range(n)]
                    assert min(slack) >= 0 and sum(slack) == 2*d
                    slots = sum(slack[i] > 0 and slack[j] > 0 for i, j in y)
                    assert slots <= min(hh, (r+2)*d)
                    stats['masks'] += 1
                    stats['ambiguous'] += slots > d
                    stats['equal_list'] += g == 0 and d > 0
    return stats


def lower(n):
    stats = Counter()
    for r in range(1, n):
        for a in range(n+1):
            deg = [r+1]*a + [r]*(n-a)
            if sum(deg) % 2 or max(deg) >= n:
                continue
            counts = Counter()
            for cap in product(*(range(x, n) for x in deg)):
                delta = sum(cap)-sum(deg)
                if delta % 2:
                    continue
                d = delta//2
                g = sum(x > r for x in cap)-a
                extra = sum(max(0, x-r-1) for x in cap)
                assert g+extra == 2*d
                support = sum(x > y for x, y in zip(cap, deg))
                assert comb(support, 2) <= comb(2*d, 2)
                counts[g, extra] += 1
                stats['degree_vectors'] += 1
            for (g, extra), count in counts.items():
                assert count <= comb(n-a, g)*comb(n+extra-1, extra)
                stats['groups'] += 1
    return stats


if __name__ == "__main__":
    print("upper", sum((upper(n) for n in range(2, 7)), Counter()))
    print("lower", sum((lower(n) for n in range(2, 7)), Counter()))
