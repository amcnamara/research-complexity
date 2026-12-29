"""Test the incidence relaxation and odd-set clipping on a four-cycle."""
from itertools import product


def bit(v):
    return 1 << (v % 4)


def columns():
    # At vertex i, labels 1 and 2 select the previous and next edge.
    for i in range(4):
        yield bit(i), ((i, 0),)
        yield bit(i) | bit(i+1), ((i, 2), ((i+1) % 4, 1))
        yield bit(i) | bit(i+1) | bit(i+2), (
            (i, 2), ((i+1) % 4, 3), ((i+2) % 4, 1))


def affine(m):
    if m.bit_count() >= 3:
        return 15
    return m


paths = tuple(columns())
labels = [tuple(bool(e & bit(i-1)) + 2*bool(e & bit(i)) for i in range(4))
          for e in range(16)]
short = [row for row in labels if sum(x.bit_count() for x in row) <= 4]


def components(live, enabled):
    while live:
        comp = live & -live
        for _ in range(4):
            for col in enabled:
                if col & comp:
                    comp |= col & live
        yield comp
        live ^= comp


def run(limit):
    counts = [0]*5
    marks = {}
    for lists in product(range(16), repeat=4):
        enabled = [s for s, f in paths if all(lists[i] & 1 << t for i, t in f)]
        span = {0}
        for s in enabled:
            span |= {v ^ s for v in span}
        good = 15 in span
        live = sum(bit(i) for i in range(4) if not (lists[i] & 1))
        parts = list(components(live, enabled))
        bad = sum(p for p in parts if p.bit_count() > limit)
        marks[lists] = bad
        hits = {s for s in range(16) if s.bit_count() & 1 and
                all((s & col).bit_count() % 2 == 0 for col in enabled)}
        assert good == (not hits)
        assert good or any(s & c == s for s in hits for c in parts)
        ok = any(all(affine(x) & 1 << t for x, t in zip(lists, row)) for row in labels)
        raw = any(all(x & 1 << t for x, t in zip(lists, row)) for row in short)
        assert not raw or good
        assert not good or ok
        if not bad:
            assert good == (not any(s.bit_count() <= limit for s in hits))
        for i, condition in enumerate((raw, good, ok, bad, bad and raw)):
            counts[i] += bool(condition)
    tested = 0
    for masks, bad in marks.items():
        for i, t in product(range(4), repeat=2):
            if masks[i] & 1 << t:
                continue
            x = list(masks)
            x[i] |= 1 << t
            upper = marks[tuple(x)]
            change = sum(v.bit_count() for v in x) - sum(v.bit_count() for v in masks)
            for j in range(4):
                assert change >= bool(upper & bit(j)) - bool(bad & bit(j))
            tested += 1
    forced = 0
    for row in short if limit >= 3 else ():
        for words in product(*[range(1, 16, 2) if t == 0 else [1 << t] for t in row]):
            assert marks[words] == 0
            forced += 1
    print("limit", limit, "masks", len(marks), "row, incidence, affine, marked, marked with row", counts,
          "additions", tested, "forced", forced)


if __name__ == "__main__":
    run(2)
    run(3)
