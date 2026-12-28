"""Enumerate the order test and check that each long offset can cancel."""
from collections import Counter
from itertools import permutations, product


def check():
    # Choose two signed pairs of each kind on eight distinct sites.
    # Assign their signs from their order in the permutation.
    counts = Counter()
    for a, b, c, d, e, f, g, h in permutations(range(8)):
        if a > b or c > d or e > f or g > h:
            continue
        rows = ((a, b), (c, d))
        cols = ((e, f), (g, h))
        for width in (1, 2, 3):
            short = [v for v in rows if v[1]-v[0] <= width]
            usable = [v for v in cols if v[1]-v[0] <= width or 8-v[1] <= width]
            p, r = short[0] if short else max(rows)
            c1, c2 = usable[0] if usable else min(cols, key=lambda v: v[1])
            stored = not short and not usable and p < c2
            if usable:
                # Use a local pair when possible, else a terminal second bit.
                local = c2-c1 <= width
                hi = c2 if local else c1
                if any(c1 <= x <= hi or 8-x <= width for x in (p, r)):
                    counts["literal"] += 1
                    continue
            preseen = (c1 if usable else c2) < p
            second_col_first = short or not usable or c1 < r
            if stored:
                assert not preseen
                counts["stored"] += 1
                continue
            if short:
                # Two signals after the first-list column. If learned late
                # and no earlier source hit, its own signal times the pattern.
                assert second_col_first
                if preseen:
                    assert c1 < p
                    branch = "known"
                elif c1 < p:
                    branch = "discard"
                else:
                    branch = "receive"
                after = (c1 > r)+(c2 > r)
                timed_pattern = int(c1 < p)
                assert after+timed_pattern <= 2
                counts["short "+branch] += 1
            else:
                if preseen:
                    assert second_col_first
                    assert c1 < p and (c2 < p or 8-c2 <= width)
                    real, source = "CR#", "pr#"
                    counts["long early"] += 1
                else:
                    assert usable and p < c1
                    real = "CR#" if second_col_first else "RC#"
                    source = "cr#" if c1 < r else "rc#"
                    counts["long late "+real] += 1
                # Match the coefficients of the hidden late positions on
                # both boundaries of every remaining gap.
                assert [x == "R" for x in real] == [x == "r" for x in source]
    assert len(counts) == 8 and sum(counts.values()) == 7560
    for alpha, beta, u, v, entry, parity in product(range(2), repeat=6):
        source_positive = int((entry ^ u ^ v) == 0)
        invert = alpha ^ beta ^ parity ^ u ^ v
        assert source_positive ^ invert == int((entry ^ alpha ^ beta) == parity)
    print(dict(counts), "sign cases", 64)


if __name__ == "__main__":
    check()
