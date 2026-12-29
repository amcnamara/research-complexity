"""Adverse phase and addressing tests, and positive interval containments."""
from collections import Counter

stats = Counter()


def groups(r, b, K, s):
    return range(max(0, r-b)//s, (r+b+K+s-1)//s)


for s in (2, 3, 4, 7, 8, 13, 16, 31):
    S = s*s
    small = 8*s
    dist = 8*S
    large = small+dist
    B = 2 + (2*large+S+s-1)//s
    for r in range(large+1, large+3*s+1):
        for K in {1, s-1, s, s+1, S-1, S}:
            for d in (small, large):
                old = groups(r, d, K, s)
                slots = {a % B: a for a in old}
                assert len(old) == len(slots)
                if old.start // B != old[-1] // B:
                    stats["wrap"] += 1
                for e in (0, 1):
                    dst = groups(r+e, d, K-1, s)
                    # A destination slot is the same absolute group
                    # in each possible predecessor.
                    for a in dst:
                        assert slots[a % B] == a
                        assert a in groups(r+e-1, d, K, s)
                        assert a in groups(r+e, d, K, s)
                        stats["survivors"] += 1
                for a in set(old)-set(groups(r, d, 0, s)):
                    lo, hi = a*s+1, (a+1)*s
                    assert r+d < lo <= hi <= r+d+K+s-1
                    if d == small:
                        lo -= dist
                        hi += dist
                    assert r-large < lo <= hi <= r+large+K+s-1
                    stats["new groups"] += 1
            k = min(K, s)
            needed = {(r+small+i)//s for i in range(k)}
            assert len(needed) <= 2 and needed <= set(groups(r, small, K, s))
            if len(needed) == 2:
                stats["straddle"] += 1

    # Global image of the sole nonzero generator of a rank-one span.
    # Two possible instances agree through the nominal end. The final
    # new group extends by exactly s-1 positions.
    end = 1 + large + S
    last = (end+s-1)//s*s
    assert last == end+s-1
    x, y = {1}, {1, last}
    assert {i for i in y if i <= end} == x
    assert (last-1)//s in set(groups(1, large, S, s))-set(groups(1, large, 0, s))
    # Reading the systematic last coordinate separates them.
    assert (last in x) != (last in y)
    stats["truncated wrong"] += 1

    # Two histories: r and r+1 at the old block start, both end
    # at r+1. Relative group zero refers to different absolute data.
    r = large+s-1
    a = groups(r, large, S, s)
    b = groups(r+1, large, S, s)
    same = groups(r+1, large, S-1, s)
    assert a[0]+1 == b[0] == same[0] and same[0] == a[1]
    assert a[0] % B != b[0] % B
    stats["relative shift"] += 1

    # The center on the right swaps rank r and r+1. A literal old
    # name has the wrong projection on the receiving fiber.
    x = 1 << (r-1)
    old_name = x
    other = x << 1
    projected = (1 << r)-1
    assert (other ^ old_name) & projected
    assert not (other ^ (old_name << 1)) & projected
    stats["untranslated name"] += 1

assert all(stats[n] for n in ("wrap", "straddle", "new groups", "survivors"))
print(dict(stats))
