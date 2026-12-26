"""Exercise the circuit construction on full tables using bit-parallel gate values."""

from functools import cache, reduce
from itertools import combinations


class Gates:
    def __init__(self, n):
        self.n = n
        self.one = (1 << (1 << n)) - 1
        self.inputs = [sum(((x >> i) & 1) << x for x in range(1 << n))
                       for i in range(n)]
        self.binary = self.nots = 0

    def meet(self, x, y):
        self.binary += 1
        return x & y

    def join(self, x, y):
        self.binary += 1
        return x | y

    def invert(self, x):
        self.nots += 1
        return self.one ^ x

    def thresholds(self, word):
        row = [self.one] + [0] * (self.n + 1)
        for i, x in enumerate(word):
            for k in range(i + 1, 0, -1):
                row[k] = self.join(row[k], self.meet(row[k - 1], x))
        return row

    def evaluate(self, table, pos, neg, odd):
        # A supplied DNF for f, or its De Morgan dual for (not f).
        inner, outer = (self.meet, self.join) if odd else (self.join, self.meet)
        answer, start = (0, self.one) if odd else (self.one, 0)
        for m, bit in enumerate(table):
            if bit:
                term = reduce(inner, (pos[i] if bool(m & (1 << i)) == odd else neg[i]
                                      for i in range(self.n)), start)
                answer = outer(answer, term)
        return answer

    def band(self, table, a, b, slots):
        """The 2*slots local cuts, including the lower weight boundary."""
        @cache
        def node(deleted):
            high = b - deleted.bit_count()
            word = [0 if deleted & (1 << i) else x for i, x in enumerate(self.inputs)]
            thresholds = self.thresholds(word)
            if high < a:
                return [thresholds[a]] * (2 * slots)
            children = {i: node(deleted | (1 << i)) for i in range(self.n)
                        if not (deleted & (1 << i))}
            out = [thresholds[a]]
            for k in range(1, 2 * slots):
                rails = [children[i][k] if i in children else self.one for i in range(self.n)]
                inherited = reduce(self.join, (self.meet(word[i], child[k])
                                               for i, child in children.items()), 0)
                last = self.evaluate(table, word, rails, bool(k & 1))
                here = self.join(inherited, self.meet(last, out[-1]))
                out.append(self.join(thresholds[high + 1], self.meet(thresholds[a], here)))
            return out

        return node(0)

    def decode(self, cuts):
        # Locate the last true even cut. Share one NOT across the entire depth.
        assert not self.nots and len(cuts) % 2 == 0
        slots = len(cuts) // 2
        levels = (slots - 1).bit_length()
        cuts = cuts + [0] * (2 * ((1 << levels) - slots))
        flags = [self.one]
        for j in reversed(range(levels)):
            right = reduce(self.join,
                           (self.meet(flag, cuts[(2 * i + 1) << (j + 1)])
                            for i, flag in enumerate(flags)), 0)
            left = self.invert(right)
            flags = [self.meet(flag, turn) for flag in flags for turn in (left, right)]
        result = reduce(self.join, (self.meet(flag, cuts[2 * i + 1])
                                    for i, flag in enumerate(flags)), 0)
        assert self.nots == levels
        return result


def reference(table, a, b):
    """Independent longest-fall count on the induced subposet of the band."""
    ranks = {}
    for x, fx in enumerate(table):
        if a <= x.bit_count() <= b:
            ranks[x] = max((d + (table[y] > fx) for y, d in ranks.items() if (x & y) == y),
                           default=0)
    return ranks


def test(n, table, ends):
    g = Gates(n)
    start, slots = 0, 0
    score, cuts = {}, []
    for end in ends:
        ranks = reference(table, start, end)
        width = 1 + max(ranks.values())
        cuts.extend(g.band(table, start, end, width))
        for x, rank in ranks.items():
            score[x] = 2 * (slots + rank) + table[x]
        slots += width
        start = end + 1
    assert start == n + 1
    for k, wire in enumerate(cuts):
        assert wire == sum((s >= k) << x for x, s in score.items())
    assert g.decode(cuts) == sum(bit << x for x, bit in enumerate(table))
    return len(cuts), g.binary, g.nots


def all_partitions(n):
    for k in range(n + 1):
        for edges in combinations(range(n), k):
            yield edges + (n,)


def controls():
    # Raising the second control already destroys monotonicity.
    assert [a and not z or x for a, z, x in ((1, 0, 0), (1, 1, 0))] == [1, 0]
    for r in range(12):
        for m in range(1, (1 << r) + 1):
            length = 2 * ((1 << r) - 1) + m
            assert length.bit_length() == r + 1 + (m > 1)
    # One fall in each of several disjoint bands can occur on different chains.
    table = [int(not ((x & 3 == 1 and x.bit_count() == 2) or
                      (x & 3 == 2 and x.bit_count() == 4))) for x in range(32)]
    assert max(reference(table, 0, 5).values()) == 1
    assert [max(reference(table, *pair).values()) for pair in [(0, 2), (3, 5)]] == [1, 1]
    test(5, table, (2, 5))
    # For each fixed pair of parameters test both sides of budget jumps after the onset.
    for d in range(6):
        for c in range(1, 9):
            D = (d + 1) * (1 << c) + 1
            for p in range(c, c + 16):
                for n in ((1 << p) - 1, 1 << p, (1 << p) + 1):
                    if n >= D * D:
                        slots = (d + 1) * ((n + D) // D)
                        assert slots <= 1 << ((n - 1).bit_length() - c)


def shifted_scores(n, table, shift, heights):
    ranks = [max(heights[x], (x.bit_count() + 1 - table[x]) // 2 - shift)
             for x in range(1 << n)]
    scores = [2 * h + b for h, b in zip(ranks, table)]
    for x, s in enumerate(scores):
        assert x.bit_count() - 2 * shift <= s <= x.bit_count() + 1
        assert all(scores[x & ~(1 << i)] <= s for i in range(n))
    return max(ranks)


def boundary():
    feasible = total = 0
    for n in (2, 4):
        capacity = n // 2
        for bits in range(1 << (1 << n)):
            table = [(bits >> x) & 1 for x in range(1 << n)]
            heights = reference(table, 0, n)
            maximum = shifted_scores(n, table, 1, heights)
            allowed = heights[(1 << n) - 1] < capacity
            assert (maximum < capacity) == allowed
            total += 1
            feasible += allowed
    print("Power lengths two and four (tables, feasible):", total, feasible)
    # At five bits the unadjusted shift overruns two slots even for zero.
    table = [0] * 32
    heights = reference(table, 0, 5)
    assert shifted_scores(5, table, 1, heights) == 2
    assert shifted_scores(5, table, 2, heights) == 1
    # Check all threshold choices for the increasing branch at small lengths.
    examples = 0
    for n in range(2, 10):
        capacity = 1 << (n.bit_length() - 2)
        mask = (1 << (2 * capacity - 2)) - 1
        for k in range(n):
            table = []
            for word in range(1 << n):
                payload, tag = divmod(word, 4)
                table.append(int((0, payload.bit_count() >= k,
                                  (payload & mask).bit_count() % 2 == 0, 1)[tag]))
            assert max(reference(table, 0, n).values()) == capacity - 1
            examples += 1
    print("Two-selector examples:", examples)


def sparse_prefix():
    # The high tail is arbitrary. Above each cutoff use every function of
    # the first three coordinates. The bottom region has one fall per chain.
    tests = 0
    for n in (8, 9):
        delta = n - 8 + 2
        k = delta + 2
        start = k + 1 - delta
        for mask in range(256):
            f = [int(x.bit_count() != 1) if x.bit_count() <= k else (mask >> (x & 7)) & 1
                 for x in range(1 << n)]
            heights = [0] * len(f)
            scores = []
            for x, bit in enumerate(f):
                w = x.bit_count()
                if w <= k:
                    heights[x] = max((heights[x ^ (1 << i)] + (f[x ^ (1 << i)] > bit)
                                      for i in range(n) if x & (1 << i)), default=0)
                    score = 2 * heights[x] + bit
                    assert score <= start
                else:
                    score = w - delta + ((bit - w + delta) % 2)
                    assert score >= start
                assert 0 <= score < 8 and score % 2 == bit
                assert all(scores[x ^ (1 << i)] <= score for i in range(n) if x & (1 << i))
                scores.append(score)
            tests += 1
    print("Sparse-prefix joins:", tests)


def main():
    controls()
    boundary()
    sparse_prefix()
    counts = [0] * 4
    for n in range(4):
        for truth in range(1 << (1 << n)):
            table = [(truth >> x) & 1 for x in range(1 << n)]
            for ends in all_partitions(n):
                result = test(n, table, ends)
                counts = [a + b for a, b in zip(counts, (1, *result))]
    print("Exhaustive through three bits (tables with partitions, cuts, binary, NOT):", *counts)
    # Saturation with three pairs and a two-input seed.
    table = [int(bool(((x >> 3) & 7) & ~(x & 7)) or x >> 6 == 3) for x in range(256)]
    assert max(reference(table, 0, 8).values()) == 3
    print("Eight bits, three control pairs (cuts, binary, NOT):", *test(8, table, (2, 5, 8)))


if __name__ == "__main__":
    main()
