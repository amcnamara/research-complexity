"""Replay the partition and gate counts. All intervals in this file are half open."""

from itertools import groupby


def ceildiv(n, d):
    return (n + d - 1) // d


def optimum(ends):
    """ends[i] is the exclusive upper limit of certificates starting at i."""
    n = len(ends)
    best = [n + 1] * (n + 1)
    best[0] = 0
    for i, stop in enumerate(ends):
        for j in range(i + 1, stop + 1):
            best[j] = min(best[j], best[i] + 1)
    return best[n]


def interruptions(limit):
    count = 0
    for n in range(1, limit + 1):
        for d in range(1, n + 1):
            values = [set() for _ in range(n + 1)]
            for mask in range(1 << n):
                forced = [(mask >> i) & 1 for i in range(n)]
                e = sum(forced)
                runs = [len(list(rows)) for bit, rows in groupby(forced) if not bit]
                # Form the legal intervals independently by clipping at the next defect.
                barrier = n
                ends = [n] * n
                for i in reversed(range(n)):
                    if forced[i]:
                        barrier = i
                        ends[i] = i + 1
                    else:
                        ends[i] = min(i + d, barrier)
                k = optimum(ends)
                assert k == e + sum(ceildiv(length, d) for length in runs)
                values[e].add(k)
                count += 1
            for e, costs in enumerate(values):
                g = n - e
                r = min(e + 1, g)
                assert min(costs) == e + ceildiv(g, d)
                assert max(costs) == e + r + (g - r) // d
                assert max(costs) < 2 * min(costs)
            if n == 10 and d == 4:
                print("n=10 d=4 e=2 costs", sorted(values[2]))
    print("interrupted profiles", count)


def menus(n, previous=0, ends=()):
    # Closure under restriction is exactly nondecreasing right endpoints.
    if len(ends) == n:
        yield ends
    else:
        for stop in range(max(len(ends) + 1, previous), n + 1):
            yield from menus(n, stop, ends + (stop,))


def overlapping(limit):
    count = tests = 0
    for n in range(1, limit + 1):
        maxima = {}
        for ends in menus(n):
            count += 1
            k = optimum(ends)
            pivots = []
            j = 0
            while j < n:
                pivots.append(j)
                j = ends[j]
            assert len(pivots) == k
            assert all(sum(i <= p < stop for p in pivots) == 1
                       for i, stop in enumerate(ends) if i in pivots)
            assert all(sum(i <= p < stop for p in pivots) <= 1
                       for i, stop in enumerate(ends))
            widest = [max(stop - i for i, stop in enumerate(ends) if i <= x < stop)
                      for x in range(n)]
            for d in range(1, n + 1):
                g = sum(w >= d for w in widest)
                assert n - g <= (d - 1) * k
                maxima[d, g] = max(k, maxima.get((d, g), 0))
                tests += 1
        for (d, g), k in maxima.items():
            h, rem = divmod(g, d + 1)
            assert k == n - g + 2 * h + (rem == d), (n, d, g, k)
    print("interval menus", count, "menu/width pairs", tests)


class Gates:
    """Evaluate all 2**n words at once, one bit per assignment."""

    def __init__(self, n):
        self.one = (1 << (1 << n)) - 1
        self.binary = self.nots = 0

    def meet(self, a, b):
        self.binary += 1
        return a & b

    def join(self, a, b):
        self.binary += 1
        return a | b

    def invert(self, a):
        self.nots += 1
        return self.one ^ a

    def thresholds(self, wires):
        cuts = [self.one, wires[0]]
        for x in wires[1:]:
            middle = [self.join(cuts[i], self.meet(x, cuts[i-1]))
                      for i in range(2, len(cuts))]
            cuts = [self.one, self.join(x, cuts[1]), *middle, self.meet(x, cuts[-1])]
        return cuts

    def complements(self, cuts):
        # cuts[0] is a placeholder. Pad to a power of two before calling.
        if len(cuts) == 1:
            return [0]
        h = len(cuts) // 2
        a = self.invert(cuts[h])
        folded = [self.one] + [self.join(cuts[h+i], self.meet(a, cuts[i]))
                               for i in range(1, h)]
        rest = self.complements(folded)[1:]
        return [0, *(self.meet(a, z) for z in rest), a,
                *(self.join(a, z) for z in rest)]


def selectors(limit):
    count = words = 0
    for n in range(1, limit + 1):
        inputs = [sum(1 << x for x in range(1 << n) if (x >> i) & 1)
                  for i in range(n)]
        for marks in range(1 << (n - 1)):
            starts = [1] + [i + 2 for i in range(n - 1) if (marks >> i) & 1]
            k = len(starts)
            q = (k - 1).bit_length()
            padded = 1 << q
            c = Gates(n)
            t = c.thresholds(inputs)
            cuts = [c.one] + [t[i] for i in starts[1:]] + [0] * (padded - k)
            neg = c.complements(cuts)
            assert neg[1:] == [c.one ^ u for u in cuts[1:]]
            ends = starts[1:] + [n + 1]
            answer = 0
            for j, (a, b) in enumerate(zip(starts, ends)):
                # An arbitrary correct bit on this block, positive answer above it.
                # Checking masks separately makes off-block answers immaterial.
                target = inputs[0]
                local = target | (t[b] if b <= n else 0)
                mask = t[a] if j + 1 == k else c.meet(t[a], neg[j+1])
                promised = sum(1 << x for x in range(1 << n)
                               if a <= x.bit_count() < b)
                assert mask == promised
                piece = c.meet(mask, local)
                answer = c.join(answer, piece) if j else piece
            assert answer == target
            assert c.nots == q
            assert c.binary == n * (n - 1) + 4 * (padded - 1 - q) + 3 * k - 2
            count += 1
            words += 1 << n
    print("partitions", count, "partition/word pairs", words)


if __name__ == "__main__":
    interruptions(12)
    overlapping(9)
    selectors(10)
