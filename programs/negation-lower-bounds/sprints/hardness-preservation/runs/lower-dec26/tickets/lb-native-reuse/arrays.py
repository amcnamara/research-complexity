"""Small exact structural checks for the control and array arguments.

No search for hard distributions. The words below are fixed test inputs.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def parity_controls():
    # Two disjoint K4 stars. Each component has one dependent row.
    # Their local extension property at 3 pairs can be checked directly.
    edges = [(4*c+i, 4*c+j) for c in range(2) for i, j in combinations(range(4), 2)]
    rows = [sum(1 << e for e, pair in enumerate(edges) if i in pair) for i in range(8)]
    basis = set(range(8)) - {3, 7}
    words = range(1 << len(edges))
    parity = lambda x: x.bit_count() % 2
    for x in words:
        if all(not parity(x & rows[i]) for i in basis):
            assert all(not parity(x & row) for row in rows)
    opts = [[x for x in words if x & row == x and (i not in basis or not parity(x))]
            for i, row in enumerate(rows)]
    for i in [3, 7]:
        for bit in range(2):
            assert sum(parity(x) == bit for x in opts[i]) == len(opts[i]) // 2
    checked = 0
    for p, t in product(range(2), repeat=2):
        diff = (0, 0, 0, p, 0, 0, 0, t)
        for count in range(3):
            for retained in combinations(range(8), count):
                U = 0
                for i in retained:
                    U |= rows[i]
                for shift in words:
                    if shift & ~U or any(parity(rows[i] & shift) != diff[i] for i in retained):
                        continue
                    for j, row in enumerate(rows):
                        # A separate extension for every candidate next row.
                        part = next(x for x in opts[j] if (x ^ shift) & U & row == 0
                                    and parity(x) == diff[j])
                        assert set(x ^ part for x in opts[j]) == set(opts[j])
                        for x in opts[j]:
                            assert parity(x ^ part) ^ diff[j] == parity(x)
                            for i in retained:
                                for y in opts[i]:
                                    overlap = row & rows[i]
                                    new = (x ^ part) ^ (y ^ (shift & rows[i]))
                                    assert (x ^ y) & overlap == new & overlap
                        checked += 1
    print('toy control extensions', checked)


def matching4(x):
    return (x & 9) == 9 or (x & 6) == 6


def inject(x, u):
    return sum((x >> p & 1) << j for j, p in enumerate(u))


def routing():
    # All address-bucket incidences are allowed on this small example.
    # Choose distinct representatives by address order. The bucket can
    # demand just its programmed address. Also test the enabling flag.
    b = 6
    cases = paths = 0
    for enabled in [False, True]:
        n = 4 + int(enabled)
        for u in permutations(range(b), n):
            addr = sorted(u)
            bucket = [addr.index(p) for p in u]
            # Checking the pins to the all-zero option recovers each
            # prescribed parameter among the options asking about it.
            def decode(word, size):
                bits = (size-1).bit_length()
                pins = [tuple((word ^ value) >> i & 1 == 0 for i in range(bits))
                        for value in range(size)]
                return next(i for i in range(size) if all(pins[i]))

            got = [decode(addr[decode(v, n)], b) for v in bucket]
            assert tuple(got) == u
            # For each matching row choice, test the exclusions on columns,
            # then the neighbors required at buckets and addresses.
            options = []
            for i, j in product((0, 1), (2, 3)):
                if i % 2 == j % 2:
                    continue
                required = [bucket[i], bucket[j]] + ([bucket[4]] if enabled else [])
                options.append(sum(1 << addr[r] for r in required))
            for x in range(1 << b):
                actual = any(x & mask == mask for mask in options)
                word = inject(x, u)
                assert actual == (matching4(word) and (not enabled or bool(word >> 4)))
                cases += 1
    # Two sections. Test all 32 possibilities in every unpinned section.
    # Disabled future and failed past at each of the two active pairs.
    def answer(x, y):
        return any((z & 16) and matching4(z) for z in [x, y])

    for first, last in product((9, 6), (3, 12)):
        for z in range(16):
            assert answer(16+z, first) == matching4(z)
            assert answer(16+last, 16+z) == matching4(z)
            paths += 2
        assert not answer(16+last, first) and answer(16+last, 16+first)
    for x, y in product(range(32), repeat=2):
        assert answer(x, y) == any(z & mask == mask for z in (x, y) for mask in (25, 22))
    print('routed words', cases, 'forward restrictions on two sections', paths)


def law(n, b, word, spare):
    # Exact marginal of the active section, counting all injections and
    # all allowed sets of extra ones.
    freq = Counter()
    for u in permutations(range(b), n):
        used = set(u)
        coded = sum((word >> j & 1) << p for j, p in enumerate(u))
        for free in combinations([i for i in range(b) if i not in used], spare):
            x = coded + sum(1 << i for i in free)
            assert inject(x, u) == word
            freq[x] += 1
    assert len(set(freq.values())) == 1
    assert len(freq) == comb(b, word.bit_count()+spare)
    return {x: Fraction(v, freq.total()) for x, v in freq.items()}


def distributions():
    # A four-cycle with d=0 and a six-cycle with d=1. Its two possible
    # full matchings occupy the alternating positions in row order.
    equal = 0
    for m, y, z in [(4, 9, 3), (6, 21, 60)]:
        d = z.bit_count()-y.bit_count()
        if m == 6:
            assert all(z & a != a for a in (21, 42)) and y == 21
        for switch, start in [(0, 0), (1, 1), (1, 0)]:
            add = d + switch - start
            b = m + switch + max(1, add)
            last = law(m+switch, b, z+(switch << m), 0)
            first = law(m+switch, b, y+(start << m), add)
            assert last == first
            equal += 1
    print('exact section boundary equalities', equal)


def counts():
    # Use floor(log2 N) for a safe integer upper bound on T.
    ceil = lambda a, b: (a+b-1)//b
    lg = lambda a: (a-1).bit_length()
    checks = 0
    assert 2 * Fraction(68, 25)**6 * 125 * Fraction(1, 1000)**2 < Fraction(1, 8)
    for p, exponent in product((5, 9, 17, 41), (16, 64, 1 << 20)):
        # For the largest logarithm avoid huge multiplications by bounding
        # the ceiling symbolically after dividing by b.
        d = exponent // (1 << 20)
        if exponent >= 1 << 20:
            assert (Fraction(1 << 21, 2*p*exponent)+Fraction(2, 1 << 32)) * (d+1) < Fraction(3, 4)
            continue
        m = 1 << exponent
        q, b, B = m**(p-4), m**4, m**2
        M = q*b
        V = 2048*M
        N = comb(V, 2)
        assert 9 * (m+1)**6 < B**7 // (2*b)
        assert lg(M)+q*(B*lg(b)+(m+1)*lg(B)) <= M
        r = 512*M+M+q+2*M+q*(B+8*b+(m+1)*B+m+1)
        assert r < V//2
        assert M//8000 == V//16384000
        # This scale needs a smaller c at modest m because switch cost
        # alone is 1 while the data occupy a small fraction of N.
        T = ceil(N, (1 << 19)*q*(N.bit_length()-1))
        assert ceil(T, M)*(d+1) <= b-m-1
        checks += 1
    print('integer parameter checks', checks)


if __name__ == '__main__':
    parity_controls()
    routing()
    distributions()
    counts()
