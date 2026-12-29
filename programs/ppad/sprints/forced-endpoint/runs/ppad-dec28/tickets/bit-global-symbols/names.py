"""The four-block uniqueness comparison and a failed volume surrogate."""
from itertools import combinations
from check import apart, graph_cover, size_bound, words


def boxes(rows, d):
    domain = words(3, d)
    nb = {w: sum(1 << i for i, z in enumerate(domain) if apart(w, z))
          for w in domain}
    union = 0
    for w in rows:
        union |= nb[w]
    return union.bit_count(), sum(b & union == b for b in nb.values())


def test_names():
    codes = words(3, 4)
    centres = list(graph_cover([10, 5, 2, 1]))
    assert len(centres) == 8 and boxes(centres, 4) == (81, 81)
    assert all(any(apart(w, z) and apart(w, y) for w in codes)
               for z, y in combinations(codes, 2))
    # A favourable selector can pick the first compatible word.
    for z in codes:
        name = next(c for c in centres if apart(c, z))
        reply = centres.index(name)//3
        bucket = centres[3*reply:3*reply+3]
        assert reply < 3 and name in bucket and len(bucket) <= 3
    # With one arbitrary witnessed digit, use the first block and
    # all five centres of a ternary cube on the others.
    smaller = [(1,)*3, (2,)*3, (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for z in codes:
        for w in codes:
            if apart(w, z):
                assert any(apart((w[0],)+c, z) for c in smaller)
    u, _ = size_bound(3, 7)
    assert u[7] < 81 and 3*u[4] < 81 and 3*2 < 8
    print("Free disagreement, persistent or changing, designated, supplied:", 8, 5, 3, 1)


if __name__ == "__main__":
    test_names()
    domain = words(3, 5)
    rows = [domain[i] for i in [18, 188, 40, 91, 110, 62, 156]]
    counts = boxes(rows, 5)
    assert counts == (174, 7)
    print("Five blocks, seven centres, covered indices and entire boxes:", *counts)

    sample = [words(3, 3)[i] for i in (0, 1, 12, 24)]
    assert boxes(sample, 3)[1] == 11
    # First eligible block, listing the all-ineligible residual individually.
    count = sum(16**i * 27**(7-i) for i in range(8)) + 16**8
    assert count == 29579928131 < 3**22
    print("Persistent codes in the eight-block counting example:", count)
