"""Finite tests for outer-functions.md. Python 3, assertions enabled."""
from itertools import product


def increasing_tables(n):
    if n == 0:
        return (0, 1)
    prev = increasing_tables(n-1)
    return tuple(lo | (hi << (1 << (n-1)))
                 for lo in prev for hi in prev if not lo & ~hi)


def minors(n):
    seen = 0
    types = set()
    for bits in increasing_tables(n):
        def on(x):
            return bits >> x & 1

        mins = {x for x in range(1 << n) if on(x) and
                not any(on(x ^ (1 << i)) for i in range(n) if x >> i & 1)}
        if len(mins) < 2 or max(map(int.bit_count, mins)) < 2:
            continue
        seen += 1
        for s in mins:
            if s.bit_count() < 2:
                continue
            for t in mins - {s}:
                i = (s & ~t) & -(s & ~t)
                assert i and t & ~s

                def h(a, b, c):
                    return on((t & ~s)*a | i*b | (s ^ i)*c)

                assert [h(a, 0, 1) for a in (0, 1)] == [0, 1]
                assert [h(0, b, 1) for b in (0, 1)] == [0, 1]
                assert [h(0, 1, c) for c in (0, 1)] == [0, 1]
                types.add(tuple(h(*abc) for abc in product(range(2), repeat=3)))
    return seen, len(types)


def cover(rows, cols):
    ms, ns = rows.bit_length(), cols.bit_length()
    count = 0
    for mask in range(1 << (rows*cols)):
        def red(i, j):
            return mask >> (cols*i+j) & 1

        x = list(range(rows))
        y = list(range(cols))
        left, right = [], []
        while x and y:
            col = min(y, key=lambda j: sum(red(i, j) for i in x))
            if 2*sum(red(i, col) for i in x) <= len(x):
                left.append(col)
                x = [i for i in x if red(i, col)]
            else:
                row = max(x, key=lambda i: sum(red(i, j) for j in y))
                assert 2*sum(red(row, j) for j in y) >= len(y)
                right.append(row)
                y = [j for j in y if not red(row, j)]
        assert len(left) <= ms and len(right) <= ns
        # One list works alone, including the cases in which we used both.
        assert (all(any(not red(i, j) for j in left) for i in range(rows))
                or all(any(red(i, j) for i in right) for j in range(cols)))
        count += 1
    return count


def ambiguous():
    # Use every pair of increasing proof predicates on four labels.
    m = 4
    words = range(1 << m)
    full = (1 << m)-1
    sets = [tuple(i for i in words if t >> i & 1) for t in increasing_tables(m)]
    checked = 0
    for a, b in ((1, 1), (1, 2), (2, 1)):
        d = m-1-a-b
        for u, v in product(sets, repeat=2):
            good = [i for i in u if i.bit_count() <= a]
            bad = [j for j in v if j.bit_count() <= b]
            if not good or not bad or any(not (i & j) for i in good for j in bad):
                continue
            # Both erroneous endpoint predicates fire. Check each nested pair.
            for low in u:
                if not any(not (low & j) for j in bad):
                    continue
                for inv in v:
                    high = full ^ inv
                    if low & inv or not any(not (i & inv) for i in good):
                        continue
                    assert (high ^ low).bit_count() < d
                    checked += 1
    assert checked == 0  # d <= 1 forces identical endpoints, forbidden here.
    # Larger compatible examples use bit zero for the two short proofs.
    # All other acceptances of U and V require two or more distinct labels.
    tight = 0
    for m in range(5, 9):
        d = m-3
        full = (1 << m)-1
        for low in range(0, full+1, 2):
            if low.bit_count() < 2:
                continue
            for inv in range(0, full+1, 2):
                if inv.bit_count() < 2 or low & inv:
                    continue
                high = full ^ inv
                free = high ^ low
                assert free.bit_count() < d and free & 1
                tight += free.bit_count() == d-1
                for mid in range(full+1):
                    if low & ~mid or mid & ~high:
                        continue
                    # The decoder sees only the free coordinates.
                    assert bool(mid & 1) == bool((mid & free) & 1)
                checked += 1
    assert tight
    return checked, tight


if __name__ == "__main__":
    for n in (3, 4, 5):
        print("arity, eligible functions and ternary types", n, minors(n))
    print("four by four tables", cover(4, 4))
    print("mixed endpoint pairs and tight cases", ambiguous())
