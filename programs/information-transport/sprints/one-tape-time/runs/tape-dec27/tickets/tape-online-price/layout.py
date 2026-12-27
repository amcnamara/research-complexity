"""Audit position ownership, padding and paid passes, independent of input data.

This compares sets of ordered index pairs. It has no query evaluator or
recognition routine. Artificial small block sizes exercise partial blocks.
"""
from collections import Counter
from itertools import product


def check(n, h, b, counts, query_h):
    span = 1 << h
    m = 1 << query_h
    d = b + 1
    assert span//2 < n <= span and m <= span and m % b == 0 and d <= m//2
    observed = Counter()
    for e, q in product(range(h), range(span//b)):
        a = q*b
        lag = 1 << e
        # Each selection is made in a fresh forward sweep of 2*span cells.
        # Each sweep has a return, including the fourth.
        selections = ((a, b), (d, m//2-d),
                      (a+lag, b), (m//2+d, m//2-d))
        slots = []
        for lo, size in selections:
            line = [i for i in range(2*span) if lo <= i < lo+size]
            assert len(line) == size
            slots.append(line)
        x, first, z, second = slots
        assert first == list(range(d, m//2))
        assert second == list(range(m//2+d, m))
        # Each half also has one fixed header bit.
        assert 1+len(x)+len(first) == 1+len(z)+len(second) == m//2
        for j, (i, k) in enumerate(zip(x, z)):
            assert i == a+j and k == i+lag and k < 2*span
            if i < n and k < n:
                observed[i, k] += 1
            else:
                counts["padded lanes"] += 1
        counts["queries"] += 1
        counts["append slots"] += m
        counts["macro sweep moves"] += 16*span
    expected = Counter((i, k) for k in range(n) for i in range(k)
                       if (k-i).bit_count() == 1)
    assert observed == expected
    assert max(observed.values(), default=0) <= 1
    counts["layouts"] += 1
    counts["lag edges"] += sum(observed.values())


if __name__ == "__main__":
    counts = Counter()
    shorter = Counter()
    for h in range(2, 7):
        for n in range((1 << (h-1))+1, (1 << h)+1):
            for j in range(h-1):
                check(n, h, 1 << j, counts, h)
            for query_h in range(2, h):
                for j in range(query_h-1):
                    check(n, h, 1 << j, shorter, query_h)
    assert counts["macro sweep moves"] == 16 * counts["append slots"]
    print(dict(counts))
    assert shorter["macro sweep moves"] > 16 * shorter["append slots"]
    print("shorter:", dict(shorter))
