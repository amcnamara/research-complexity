"""Check all increasing 3-bit predicates and scores of span at most three."""
from collections import Counter
from itertools import product


def edges(m):
    return [(x, x | (1 << i)) for x in range(1 << m)
            for i in range(m) if not x & (1 << i)]


def isotone(n, es, cap):
    for interior in product(range(cap+1), repeat=n-2):
        values = (0, *interior, cap)
        if all(values[x] <= values[y] for x, y in es):
            yield values


def check(m):
    n = 1 << m
    es = edges(m)
    stats = Counter()
    predicates = list(isotone(n, es, 1))
    for span in (1, 2, 3):
        for s in isotone(n, es, span):
            for h in predicates:
                strict = all(h[x] == h[y] or s[x] < s[y] for x, y in es)
                r0 = [a-b for a, b in zip(s, h)]
                assert strict == all(r0[x] <= r0[y] for x, y in es)
                stats["pairs"] += 1
                if not strict:
                    continue
                stats["strict"] += 1
                for width in range(1, m+2):
                    bands = [x.bit_count()//width for x in range(n)]
                    r = [b+t for b, t in zip(bands, r0)]
                    assert r[0] == 0 and r[-1] == span-1 + m//width
                    assert all(r[x] <= r[y] for x, y in es)
                    assert all(s[x] + bands[x] == r[x] + h[x] for x in range(n))
                    for i in range(r[-1]+1):
                        for x in range(n):
                            odd = any(bands[x] >= j and s[x]+j >= i+1
                                      for j in range(m//width+1))
                            chosen = set()
                            for j in range(m//width+1):
                                clipped = (bands[x] > j or
                                           (bands[x] == j and r0[x]+j >= i))
                                if clipped:
                                    chosen.add(j)
                            even = any(s[x]+j >= i for j in chosen)
                            assert odd == (2*r[x]+h[x] >= 2*i+1)
                            assert even == (r[x] >= i)
                            stats["cut_pairs"] += 1
                            stats["unguarded_error"] += bool(chosen) and not even
                            stats["heavy_equal"] += any(
                                j < bands[x] and s[x]+j == i == r[x] for j in chosen)
    return stats


if __name__ == "__main__":
    print(check(3))
