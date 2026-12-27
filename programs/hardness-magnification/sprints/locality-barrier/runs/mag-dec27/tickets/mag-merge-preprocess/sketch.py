"""Finite scope test for one common selector and local record colors."""
from collections import defaultdict
from itertools import combinations_with_replacement


def check():
    masks = list({sum(1 << i for i in range(8) if (a & i).bit_count() % 2 == b)
                  for a in range(1, 8) for b in [0, 1]})
    assert len(masks) == 14
    # Choose the first sample of four giving additive error <= 1/3
    # on the uniform population of one-positions. All 256 words are tested.
    t = 4
    cells = defaultdict(list)
    for row in range(256):
        w = row.bit_count()
        if w == 0:
            cells[w, ()].append(row)
            continue
        for sample in combinations_with_replacement([i for i in range(8) if row >> i & 1], t):
            if all(3*abs(t*(row & a).bit_count() - w*sum(a >> i & 1 for i in sample)) <= t*w
                   for a in masks):
                cells[w, sample].append(row)
                break
        else:
            raise AssertionError(row)

    checked = changed = 0
    for (w, sample), group in cells.items():
        for x in group:
            for y in group:
                for a in masks:
                    out = (x & a) | (y & ~a)
                    assert 3*out.bit_count() <= 5*w
                    checked += 1
                    changed += out.bit_count() > w
    assert changed > 0
    assert any(((x & a) | (y & ~a)).bit_count() > x.bit_count()*5/3
               for x in range(256) for y in range(256) if x.bit_count() == y.bit_count()
               for a in masks)
    print("records, tests, strictly larger weight", len(cells), checked, changed)


if __name__ == "__main__":
    check()
