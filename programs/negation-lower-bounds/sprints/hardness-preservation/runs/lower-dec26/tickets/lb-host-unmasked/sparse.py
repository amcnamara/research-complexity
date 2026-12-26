"""Exhaustive boundary transfer at small weights using extremal allowed answers."""
from collections import Counter
from itertools import combinations
from math import comb
from consensus import bits


def choose(x, size):
    return [sum(c) for c in combinations(bits(x), size)]


def inspect(m, witnesses, p, low, high, cap):
    u = (1 << m)-1
    d = high-low
    stats = Counter()
    distance = [min((w & ~x).bit_count() for w in witnesses) for x in range(u+1)]
    answer = [t == 0 for t in distance]
    # Minimal and maximal permitted sources at the anchor.
    lower = {x for x in choose(u, p) if answer[x] and
             any(not answer[x ^ v] for v in bits(x))}
    upper = {x for x in choose(u, p) if answer[x] or distance[x] > cap+d}
    assert lower <= upper
    stats["free"] += len(upper-lower)
    menus = {}
    for t in range(low, high+1):
        masks = choose(u, t-p)
        good = [s for s in masks if all((s & w).bit_count() <= cap for w in witnesses)]
        menus[t] = good, masks
        for y in choose(u, t):
            for w in witnesses:
                if y & w != w:
                    continue
                # Exact count of choices inside y avoiding the whole witness.
                count = sum(s & y == s and not (s & w) for s in masks)
                assert count == comb(t-w.bit_count(), t-p)
                assert any(s & y == s and not (s & w) for s in good)
                stats["retained"] += 1

    def up(x, source, unrestricted=False):
        for t, pair in menus.items():
            if t > x.bit_count():
                continue
            for mask in pair[int(unrestricted)]:
                if (x & mask).bit_count() < t-p:
                    continue
                z = x & ~mask
                assert p <= z.bit_count() <= p+d
                if any(q & z == q for q in source):
                    return True
        return False

    for x in range(u+1):
        w = x.bit_count()
        if not low <= w < high or answer[x]:
            continue
        for v in bits(u ^ x):
            y = x | v
            if answer[y]:
                assert up(y, lower) and not up(x, upper)
                stats["edges"] += 1
                stats["cap_drop"] += up(x, upper, True)
    assert stats["edges"]
    return stats


if __name__ == "__main__":
    affine = {sum(1 << ((i*a+b) % 11) for i in range(5))
              for a in range(1, 11) for b in range(11)}
    print(inspect(11, affine, 5, 5, 7, 2))
    single = inspect(10, {15}, 4, 6, 7, 1)
    assert single["cap_drop"]
    print(single)
