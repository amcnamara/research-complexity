"""Check every permitted carry-scan state and both moves at small widths.

The state enumerator works after the local legality constraints have fixed
the head code and suffix summaries uniquely. It does not run an endpoint
algorithm on unknown inputs.
"""
from itertools import product


def test(n, mask):
    q = n

    def waits(i):
        return mask >> i & 1

    def leave(i):
        return "W" if waits(i) else "U"

    legal = {("E", j, 0) for j in range(q)}
    for i in range(n):
        for x in range(0, 1 << n, 1 << i):
            legal.add(("U", i, x))
            if x:
                legal.add(("R", i, x))
            if waits(i):
                legal.add(("W", i, x))

    def up(p, i, x):
        if p == "E":
            return ("E", i+1, 0) if i+1 < q else None
        if p == "R":
            return ("R", i-1, x) if i else ("U", 0, x)
        if p == "U" and waits(i):
            return ("W", i, x)
        if (x >> i) & 1:
            return ("U", i+1, x ^ (1 << i)) if i+1 < n else ("E", 0, 0)
        return "R", i, x | (1 << i)

    def down(p, i, x):
        if p == "E":
            if i:
                return "E", i-1, 0
            return leave(n-1), n-1, 1 << (n-1)
        if p == "W":
            return "U", i, x
        if p == "U":
            if i:
                return leave(i-1), i-1, x | (1 << (i-1))
            return ("R", 0, x) if x else None
        if (x >> i) & 1:
            return leave(i), i, x ^ (1 << i)
        return "R", i+1, x

    start = "U", 0, 0
    end = "E", q-1, 0
    for node in legal:
        y = up(*node)
        z = down(*node)
        assert (y is None) == (node == end)
        assert (z is None) == (node == start)
        if y is not None:
            assert y in legal and down(*y) == node
        if z is not None:
            assert z in legal and up(*z) == node
    x = start
    seen = set()
    while x is not None:
        assert x not in seen
        seen.add(x)
        x = up(*x)
    assert seen == legal
    first = 4*((1 << n)-1)-n+sum(waits(i) << (n-i) for i in range(n))
    assert first + q == len(legal)
    return first, len(legal)


def local_validation():
    """Exhaust data and proposed summaries at each head through five cells."""
    count = 0
    for n in range(2, 6):
        for i in range(n+1):
            for data, flags in product(range(1 << n), repeat=2):
                valid = not ((data | flags) & ((1 << i)-1))
                for j in range(i, n):
                    valid &= (((data >> j) | (flags >> (j+1))) & 1) == (flags >> j & 1)
                intended = sum(int(data >> j > 0) << j for j in range(i, n))
                assert valid == (data % (1 << i) == 0 and flags == intended)
                count += 1
    return count


if __name__ == "__main__":
    print("summary assignments", local_validation())
    total = cases = 0
    for n in range(2, 9):
        r = n-(n-1).bit_length()
        windows = set()
        for mask in range(1 << n):
            start, size = test(n, mask)
            total += size
            cases += 1
            if mask < 1 << r:
                window = set(range(start, start+n))
                assert not windows.intersection(window)
                windows.update(window)
        assert len(windows) == n * (1 << r)
    print("masks", cases, "legal states", total)
