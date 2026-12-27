"""Exhaustive small controls for traces.md. Integers are sets of labels."""
from collections import Counter
from functools import cache


def bits(x):
    while x:
        yield x & -x
        x &= x - 1


def inside(x, z):
    return x & int(z) == x


def edges(table, n):
    for x, value in enumerate(table):
        for i in bits(((1 << n) - 1) ^ x):
            assert inside(value, table[x | i])
    return n * (1 << (n - 1))


def small_proofs(test, m, budget):
    return [z for z in range(1 << m) if z.bit_count() <= budget and test(z)]


def side(test, mask, core, budget, depth, traces, s):
    @cache
    def prune(i, v, j):
        if not test(i | v):
            return False
        if not j:
            return True
        return sum(prune(i, v & ~bit, j - 1) for bit in bits(core)) >= (
            core.bit_count() - budget + i.bit_count()
        )

    @cache
    def required(z):
        return min((min(i.bit_count(), s) for i in traces
                    if inside(i, z & mask) and prune(i, z & core, depth)), default=s+1)

    return required


def example(m, a, b, left, right, totals):
    full = (1 << m) - 1
    d = m - 1 - a - b
    assert d == (m - 1).bit_length()
    lhs, rhs = small_proofs(left, m, a), small_proofs(right, m, b)
    assert all(i & j for i in lhs for j in rhs)
    yes = [any(inside(i, z) for i in lhs) for z in range(1 << m)]
    no = [any(not (j & z) for j in rhs) for z in range(1 << m)]
    for mask in range(1 << m):
        core = full ^ mask
        ilist = {i & mask for i in lhs}
        jlist = {j & mask for j in rhs}
        pairs = [(i | j).bit_count() for i in ilist for j in jlist if not i & j]
        if not pairs:
            table = [any(inside(i, z) for i in ilist) for z in range(1 << m)]
            totals["positive"] += 1
            totals["edges"] += edges(table, m)
            assert all((not yes[z] or table[z]) and (not no[z] or not table[z])
                       for z in range(1 << m))
            continue

        e = max(0, d - mask.bit_count() + max(pairs))
        s = mask.bit_count() - d + e
        for h in range(e+1):
            lo = side(left, mask, core, a, h, ilist, s)
            hi = side(right, mask, core, b, e-h, jlist, s)
            table = []
            for word in range(1 << (m+s)):
                z, y = word & full, (word >> m).bit_count()
                accept = y >= lo(z)
                reject = s - y >= hi(z ^ full)
                high = (core & z).bit_count() + y > a + h
                table.append(not reject or (accept and not high))
            totals["switches"] += 1
            totals["switch_words"] += len(table)
            totals["edges"] += edges(table, m+s)
            for z in range(1 << m):
                count = max([0] + [min(i.bit_count(), s) for i in ilist if inside(i, z)])
                value = table[z | (((1 << count) - 1) << m)]
                assert (not yes[z] or value) and (not no[z] or not value)
                totals["prescribed"] += yes[z] + no[z]


def missing_guard():
    # u has four bits, v has three. The only left trace is u_1.
    left = lambda z: z & 1 and (z & 16 or z & 96 == 96)
    right = lambda z: z & 16
    assert small_proofs(left, 7, 2) == [17]
    assert small_proofs(right, 7, 1) == [16]
    lo = side(left, 15, 112, 2, 0, {1}, 1)
    hi = side(right, 15, 112, 1, 0, {0}, 1)

    def values(guard):
        z = 97
        return [int(hi(z ^ 127) > 1-y or (lo(z) <= (y if guard else 1) and y == 0))
                for y in (0, 1)]
    assert values(True) == [0, 0] and values(False) == [1, 0]
    print("with and without the left unary test", values(True), values(False))


def projection(spare, groups, threshold, totals):
    q = spare + 1
    w = groups * q + spare
    ones = ((1 << (w-q*threshold))-1) << w
    zeros = ((1 << (q*threshold))-1) << (2*w-q*threshold)
    blocks = [((1 << q)-1) << (spare + i*q) for i in range(groups)]
    table = []
    for z in range(1 << (2*w)):
        major = z.bit_count() >= w
        word = sum(1 << i for i, group in enumerate(blocks)
                   if inside(ones | group, z) or (major and (group | zeros) & z))
        assert major == (word.bit_count() >= threshold)
        table.append(word)
    for x in range(1 << spare):
        for v in range(1 << groups):
            z = ones | x | sum(block for i, block in enumerate(blocks) if v >> i & 1)
            assert table[z] == v
    totals["projected"] += len(table)
    totals["projection_edges"] += edges(table, 2*w)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    totals = Counter()
    # First and third systems accept every oversized set.
    example(6, 1, 1, lambda z: z & 1 or z.bit_count() > 1,
            lambda z: z & 1 or z.bit_count() > 1, totals)
    example(7, 2, 1, lambda z: z & 1 and (z & 16 or z & 96 == 96),
            lambda z: z & 16, totals)
    example(8, 2, 2, lambda z: (z & 7).bit_count() >= 2 or z.bit_count() > 2,
            lambda z: (z & 7).bit_count() >= 2 or z.bit_count() > 2, totals)
    missing_guard()
    for spare, groups in [(1, 2), (1, 3), (2, 2)]:
        for cut in range(1, groups+1):
            projection(spare, groups, cut, totals)
    print(dict(totals))
