"""Finite tests of the nested comparison lemma and ordered programs."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import isclose, log2
from random import Random


def array_test(n, rows, rng):
    # Strictly increasing in both variables. Add a random sum of upper
    # rectangle indicators, including large jumps shared across many rows.
    size, width = 1 << n, n + 2
    rects = [(rng.randrange(size), rng.randrange(rows), rng.randrange(1, 5))
             for _ in range(size // 3)]
    cuts = Counter()
    jumps = defaultdict(list)
    total = 0
    for r in range(rows):
        words = [p + r + sum(d for i, j, d in rects if p >= i and r >= j)
                 for p in range(size)]
        assert words[-1] < 1 << width
        # Average deficiency over the row, summed over all levels.
        loss = 0
        for j in range(1, width + 1):
            nodes = Counter(w >> (width - j) for w in words)
            parents = Counter(w >> (width - j + 1) for w in words)
            loss += 1 - sum(d * log2(parents[z // 2] / d) / size
                            for z, d in nodes.items())
        assert isclose(loss, width - n)
        total += words[-1] - words[0]
        for x in range(1, size):
            left, right = words[x-1:x+1]
            j = width + 1 - (left ^ right).bit_length()
            a = min(j + 2, n)
            if x % (1 << (n-a)) == 0:
                threshold = (right >> (width-j)) << (width-j)
                assert left < threshold <= right
                cuts[j, a] += 1
                jumps[j, x, threshold].append((r, right - left))
    squares = 0
    for values in jumps.values():
        span = values[-1][0] - values[0][0] + 1
        assert min(d for _, d in values) >= span >= len(values)
        squares += len(values)**2
    assert sum(Fraction(d*d, 1 << (j+a)) for (j, a), d in cuts.items()) <= squares
    assert squares <= total < rows * (1 << width)
    return sum(cuts.values())


def programs():
    # Toy scales for the program, not the asymptotic choices of I,L.
    n, limit, group, t = 36, 10, 2, 3
    size, width, w = 1 << n, n + 2, 16
    ref = 2 * (size - 1)
    span = 1 << (n // 3)
    levels = range(2, 7)
    sites = []
    # Full code p' + (R-2M), starting at row r=1, column p*=N-2.
    # A split just inside each block, with the high endpoint at threshold.
    for j in levels:
        i = ((j + 2 * group + group - 1) // group) * group
        boundary = size - (1 << (n + 1 - j))
        low = boundary - (1 << (n + 1 - i))
        high = boundary - 1
        b = i - group
        bank = (i, low >> (n-b))
        assert high >> (n-b) == bank[1]
        if sites:
            prev = sites[-1][3]
            assert ((prev[1]+1) << (n+group-prev[0])) <= bank[1] << (n-b)
        for p, bit in [(low, 0), (high, 1)]:
            for dr in range(2 * span + 1):  # all intermediate odd ranks
                word = 2*p + 2 + dr
                assert word >> (width-j+1) == ref >> (width-j+1)
                assert word >> (width-j) & 1 == bit
        sites.append((j, low, high, bank))
    free = [(i, z, a) for i in range(group, limit+1, group)
            for z in range(1 << (i-group)) for a in range(t)]
    nodes = [(a, z) for a in range(1, limit+1) for z in range(1 << (a-1))]
    assert len(free) + 2*len(nodes) < span
    last = set()
    measured = 0
    for idx, (j, low, high, bank) in enumerate(sites):
        i = bank[0]
        # A node control becomes one at the first face where the node
        # must choose its right child, except at a split driven by a bank.
        u = set()
        v = set()
        for pos, (_, lo, hi, key) in enumerate(sites[:idx+1]):
            split = key[0]
            for p in (lo, hi):
                for a in range(1, limit+1):
                    node = (a, p >> (n-a+1))
                    if a == split:
                        v.add(node)
                        if pos < idx:
                            u.add(node)
                    elif p >> (n-a) & 1:
                        u.add(node)
        earlier = {s[3] for s in sites[:idx]}
        ones = {k for k in free if k[:2] in earlier}
        flags = {('u', *z) for z in u} | {('v', *z) for z in v}
        assert last <= ones | flags
        for bits in product(range(2), repeat=t):
            raw = ones | {(*bank, a) for a in range(t) if bits[a]}
            assert last <= raw | flags
            p = 0
            for a in range(1, limit+1):
                node = (a, p)
                if a % group == 1:
                    chosen = (a+group-1, p)
                    val = sum((*chosen, d) in raw for d in range(t)) >= 2
                bit = node in u or (node in v and val)
                p = 2*p + int(bit)
            p = (p << (n-limit)) + bit*((1 << (n-limit))-1)
            expected = int(sum(bits) >= 2)
            assert p == (high if expected else low)
            dr = len(raw | flags) // w
            word = 2*p + 2 + dr
            assert word >> (width-j+1) == ref >> (width-j+1)
            assert word >> (width-j) & 1 == expected
            measured += 1
        last = raw | flags  # all free values one
    return len(sites), measured


def main():
    rng = Random(801)
    tests = [array_test(n, rows, rng) for n in range(3, 8)
             for rows in (1, 3, 7, 1 << n) for _ in range(6)]
    print(len(tests), "arrays,", sum(tests), "aligned jumps")
    print(*programs(), "ordered faces and evaluations")


if __name__ == "__main__":
    main()
