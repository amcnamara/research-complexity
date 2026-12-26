"""Check the two edge implications on all labelled graphs through six vertices."""
from itertools import combinations


def parts(n, k):
    if k < 0:
        return range(1 << n)
    return [sum(1 << x for x in xs) for xs in combinations(range(n), k)]


def control(n):
    all_v = (1 << n) - 1
    pairs = list(combinations(range(n), 2))
    inside = [sum(1 << e for e, (i, j) in enumerate(pairs) if s >> i & 1 and s >> j & 1)
              for s in parts(n, -1)]
    stars = [sum(1 << e for e, ij in enumerate(pairs) if i in ij) for i in range(n)]
    tests = regular = successful = tied = unmarked = 0
    for x in range(1 << len(pairs)):
        deg = [(x & star).bit_count() for star in stars]
        # T ranges over the complements of all independent half sets.
        covers = [t for t in parts(n, n//2) if not (x & inside[t ^ all_v])]
        for r in range(1, min(deg) + 1):
            twice_m = n*r
            delta = 2*x.bit_count() - twice_m
            if delta and not covers:
                continue
            high = sum(1 << i for i in range(n) if deg[i] > r)
            assert high.bit_count() <= delta
            # Compute the flags directly from the two incident stars.
            flags = sum(1 << e for e, ij in enumerate(pairs)
                        if all((x & stars[i] & ~(1 << e)).bit_count() >= r for i in ij))
            assert (x & flags) == (x & inside[high])
            for red in parts(n, -1):
                witnesses = [t for t in covers if (t ^ red) & high == 0]
                if delta and not witnesses:
                    continue
                masks = inside[red]
                flagged = masks & flags
                blue = (x & inside[red ^ all_v]).bit_count()
                keep = sum(1 << e for e in range(len(pairs))
                           if x >> e & 1 and
                           2*(r*red.bit_count() + flagged.bit_count() + blue)
                           >= twice_m + 2*masks.bit_count() + (flagged >> e & 1))
                margin = 2*(r*red.bit_count() + flagged.bit_count() + blue - masks.bit_count()) - twice_m
                excess = sum(deg[i]-r for i in range(n) if red >> i & 1)
                assert margin == delta + 2*(flagged & x).bit_count() - 2*excess
                tests += 1
                if delta == 0:
                    assert keep == x
                    regular += 1
                for t in witnesses:
                    internal = x & inside[t]
                    assert not (internal & keep)
                    assert not (x & inside[red ^ all_v] & inside[high])
                    assert margin <= 0
                    if n % 2:
                        assert margin < 0
                    if margin == 0 and internal:
                        tied += 1
                    if internal & ~flagged:
                        unmarked += 1
                        assert margin < 0
                    successful += 1
    return tests, regular, successful, tied, unmarked


def half_cycles():
    # Each spanning labelled cycle has weight 1/2 per edge, r=1.
    # Include every possible subset of extra chords at order five.
    n = 5
    pairs = list(combinations(range(n), 2))
    support = {e for e in pairs if e[1]-e[0] in (1, n-1)}
    chords = sorted(set(pairs) - support)
    tested = sharp = 0
    for subset in parts(len(chords), -1):
        x = support | {e for i, e in enumerate(chords) if subset >> i & 1}
        for mask in parts(n, -1):
            reds = {i for i in range(n) if mask >> i & 1}
            red = {e for e in pairs if set(e) <= reds}
            blue = {e for e in pairs if not set(e) & reds}
            margin = 2*(len(reds) + len(red) + len(blue & x) - len(red)) - n
            # All vertices have at least two neighbours, so all flags fire.
            assert len(red & support) - len(blue & support) == 2*len(reds) - n
            for e in support:
                assert margin >= int(e in red)
                tested += 1
                sharp += int(e in red and margin == 1)
    assert sharp > 0
    return tested, sharp


if __name__ == "__main__":
    out = [control(n) for n in range(2, 7)]
    totals = tuple(map(sum, zip(*out)))
    assert min(totals) > 0
    print("tests, regular, covers, internal ties, unmarked:", totals)
    print("half-integral edge checks and sharp cases:", half_cycles())
