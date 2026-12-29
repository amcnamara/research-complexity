"""Exhaust all partial labellings on a small square and check growing banks."""

from itertools import product


def grid(n):
    points = sorted(product(range(n), repeat=2), key=sum)
    good = nonempty = multi = 0
    for labels in product((0, 1, -1), repeat=len(points)):
        pos = [p for p, l in zip(points, labels) if l == 1]
        neg = [p for p, l in zip(points, labels) if l == -1]
        pairs = [(b, d) for a, b in pos for c, d in neg if a <= c]
        if any(b >= d for b, d in pairs):
            continue
        ranks = [0]
        for d in range(1, n):
            ranks.append(max([ranks[-1]] + [1 + ranks[b] for b, e in pairs if e == d]))
        m = ranks[-1]
        # Minimum number of cuts meeting all the intervals, by full search.
        best = min(sum(mask) for mask in product((0, 1), repeat=n - 1)
                   if all(any(mask[b:d]) for b, d in pairs))
        # Longest falling chain of observations, by a different recurrence.
        chain = {}
        for (a, b), label in zip(points, labels):
            if label:
                chain[a, b, label] = max([0] + [
                    v + int(l == 1 and label == -1)
                    for (c, d, l), v in chain.items() if c <= a and d <= b])
        assert m == best == max(chain.values(), default=0)
        cuts = [max([0] + [a + 1 for a, b in neg if ranks[b] == j])
                for j in range(m + 1)]
        for (a, b), label in zip(points, labels):
            r = ranks[b]
            bit = a >= cuts[r]
            if label:
                assert bit == (label == 1)
            for j in range(m + 1):
                assert (2 * r + bit >= 2 * j + 1) == (r > j or (r >= j and a >= cuts[j]))
        good += 1
        nonempty += bool(pos and neg)
        multi += (m >= 2)
    print("valid, both signs, multiple falls", good, nonempty, multi)


def banks():
    trials = slicetests = 0
    for t in range(1, 81):
        for width in range(1, t + 1):
            levels = [0]
            while levels[-1] + 1 + levels[-1] // width <= t:
                levels.append(levels[-1] + 1 + levels[-1] // width)
            opt = [0]
            for end in range(1, t + 1):
                opt.append(max([0] + [1 + opt[b] for b in range(end)
                                      if end >= b + 1 + b // width]))
            q = len(levels) - 1
            assert q == opt[-1]
            trials += 1
            for span in range(1, q // 4 + 1):
                big = q - 3 * span
                sizes = [span, big, span, span]
                offset = 0
                for cell, size in enumerate(sizes):
                    for p in range(size):
                        b = levels[offset + p]
                        a = levels[offset + p + 1]
                        assert a - b == 1 + b // width
                        if p + 1 < size:
                            assert a == levels[offset + p + 1] <= t
                        for bit in (0, 1):
                            index = offset + p + bit
                            # At internal thresholds the local signal is unconstrained
                            # outside its own cell. Check either extreme.
                            for j, block_size in enumerate(sizes):
                                base = sum(sizes[:j])
                                for h in {1, block_size}:
                                    for default in (False, True):
                                        local = p + bit >= h if cell == j else default
                                        assert (index >= base + h) == (cell > j or (cell >= j and local))
                    offset += size
                assert offset == q
                slicetests += 1
    print("bank maxima, four-cell allocations", trials, slicetests)


if __name__ == "__main__":
    grid(3)
    banks()
