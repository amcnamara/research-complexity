"""Finite structural checks for the collision-image and projection arguments."""
from itertools import combinations, combinations_with_replacement, product
from math import isqrt, prod


def subsets(mask):
    original = mask
    yield 0
    while mask:
        yield mask
        mask = (mask - 1) & original


def degree(w):
    m, b = 1 << w, 2 * w
    alphabet = range(1 << b)
    coeff = [len(set(words)) == m for words in product(alphabet, repeat=m)]
    for bit in range(m * b):
        step = 1 << bit
        for x in range(len(coeff)):
            if x & step:
                coeff[x] ^= coeff[x ^ step]
    weights = [x.bit_count() for x, val in enumerate(coeff) if val]
    assert max(weights) == m*w
    assert min(weights) == sum(sorted(map(int.bit_count, alphabet))[:m])
    # Each distinct choice of complementary pairs and placement gives a top term.
    top = prod(range(1, m, 2)) * prod(len(alphabet)-i for i in range(0, m, 2))
    assert weights.count(m*w) == top
    mono = sum((i if i % 2 == 0 else (i-1) ^ (len(alphabet)-1)) << (b*i)
               for i in range(m))
    assert coeff[mono] and mono.bit_count() == m*w
    print("width, min degree, full degree, top terms", w, min(weights), max(weights), top)


def greedy_basis(labels, width):
    pivots, basis = {}, set()
    for mask in range(1 << width):
        col = sum(1 << j for j, x in enumerate(labels) if x & mask == mask)
        while col:
            k = col.bit_length()
            if k not in pivots:
                pivots[k] = col
                basis.add(mask)
                break
            col ^= pivots[k]
    assert len(basis) == len(labels)
    assert all(sub in basis for mask in basis for sub in subsets(mask))
    return sum(map(int.bit_count, basis))


def cubes():
    for w in (1, 2, 3):
        m = 1 << w
        points = list(product(*(subsets(i) for i in range(m))))
        assert len(points) == 1 << (m*w//2)
        assert [x for x in points if len(set(x)) == m] == [tuple(range(m))]
    sums = [greedy_basis(labels, 4) for labels in combinations(range(16), 4)]
    assert set(sums) == {3, 4}
    print("bases, lower and upper endpoint counts", len(sums), sums.count(3), sums.count(4))


def odd_support():
    bits = range(16)
    # Smallest order of an odd fiber among all partial prescriptions.
    fibers = sorted((mask.bit_count(), sum(1 << x for x in bits if x & mask == pattern))
                    for mask in bits for pattern in subsets(mask))
    for family in range(1, 1 << 16):
        order = next(o for o, f in fibers if (f & family).bit_count() % 2)
        assert family.bit_count() >= 1 << order
    zero_sides = [sum(1 << x for x in bits if (x & a).bit_count() % 2 == 0)
                  for a in range(1, 16)]
    for diffs in range(2, 1 << 16, 2):
        remaining, steps = diffs, 0
        while remaining:
            smaller = min((remaining & z for z in zero_sides), key=int.bit_count)
            assert 2 * smaller.bit_count() < remaining.bit_count()
            steps += 1
            remaining = smaller
        assert 1 << steps <= 1 + diffs.bit_count()
    print("odd families, nonempty difference sets", 65535, 32767)


def projections():
    # Every onto map from three bits to two bits. Test monomial independence
    # after restriction to images of balls at all four possible radii.
    tested = 0
    for outputs in product(range(4), repeat=8):
        if len(set(outputs)) != 4:
            continue
        degrees = []
        for mask in range(4):
            vals = [int(y & mask == mask) for y in outputs]
            degrees.append(max(x.bit_count() for x in range(8)
                               if sum(vals[z] for z in subsets(x)) % 2))
        for radius in range(4):
            terms = [a for a in range(4) if degrees[a] <= radius]
            image = {y for x, y in enumerate(outputs) if x.bit_count() <= radius}
            signatures = set()
            for poly in range(1 << len(terms)):
                signatures.add(tuple(sum((poly >> i) & 1 for i, a in enumerate(terms)
                                         if y & a == a) % 2 for y in image))
            assert len(signatures) == 1 << len(terms)
            assert len(terms) <= len(image)
            tested += 1
    print("onto map and radius cases", tested)


def minimal():
    heavy = [x for x in range(16) if x.bit_count() > 1]
    count = 0
    for family in range(1, 1 << len(heavy)):
        rejected = {x for j, x in enumerate(heavy) if family >> j & 1}
        hard = min(rejected, key=int.bit_count)
        assert hard.bit_count() > 1
        for deletion in subsets(hard):
            assert ((hard ^ deletion) in rejected) == (deletion == 0)
            count += 1
    # Testing all single deletions alone can miss a bad simultaneous deletion.
    bad = {15, 3}
    assert all((15 ^ (1 << i)) not in bad for i in range(4))
    assert (15 ^ 12) in bad
    print("nonempty rejection families, deletion cases", family, count)


def adjacent(groups, i, j):
    records = sorted((label, a) for a in {i, j} for label in groups[a])
    return any(x == y and (i == j or a != b)
               for (x, a), (y, b) in zip(records, records[1:]))


def flags():
    count = 0
    for g in range(1, 6):
        edges = list(combinations_with_replacement(range(g), 2))
        for pattern in range(1 << len(edges)):
            groups = [[] for _ in range(g)]
            for e, (i, j) in enumerate(edges):
                if pattern >> e & 1:
                    groups[i].append(e)
                    groups[j].append(e)
            fresh = len(edges)
            for row in groups:
                assert len(row) <= g + 1
                while len(row) < g + 1:
                    row.append(fresh)
                    fresh += 1
            actual = {e for e, (i, j) in enumerate(edges) if adjacent(groups, i, j)}
            assert sum(1 << e for e in actual) == pattern
            assert bool(pattern) == (len(set().union(*groups)) < g*(g+1))
            count += 1
    # Triple coincidences and repeated labels on both sides of a merge.
    for words in product(range(3), repeat=6):
        groups = [words[:3], words[3:]]
        assert adjacent(groups, 0, 1) == bool(set(groups[0]) & set(groups[1]))
        for i in range(2):
            assert adjacent(groups, i, i) == (len(set(groups[i])) < 3)
    print("flag patterns, repeated-label cases", count, 3**6)


def partitions(mask):
    if mask == 0:
        yield ()
        return
    for block in subsets(mask):
        if block & (mask & -mask):
            for rest in partitions(mask ^ block):
                yield (block,) + rest


def components():
    # Adapt the forward cofactor test to images of colliding lists.
    inputs = [x for x in range(512) if len({x & 7, x >> 3 & 7, x >> 6}) < 3]
    messages = {}
    for mask in range(1, 512):
        table = {}
        for x in inputs:
            fixed = x & mask
            table[fixed] = table.get(fixed, 0) | (1 << (x & ~mask))
        messages[mask] = [table[x & mask] for x in inputs]
    count = small_failures = 0
    for blocks in partitions(511):
        k = len(set(zip(*(messages[mask] for mask in blocks))))
        a = k.bit_length()-1
        assert len(blocks) <= a+6
        if any(sum(word & mask == word for word in (7, 56, 448)) >= 2
               for mask in blocks):
            assert len(blocks) <= a+1
        if len(blocks) > a+1:
            small_failures += 1
        count += 1
    assert len(inputs) == 176 and len(inputs) < 1 << 8
    # Within the stated alphabet schedule, the identity at w = 2
    # violates the stronger conclusion if the size hypothesis is dropped.
    k = (1 << 16) - prod(range(13, 17))
    assert k == 21856 and k.bit_length() == 15
    print("component partitions, failures of unconditional strengthening", count, small_failures)


def budgets():
    for ell in [*range(128, 513), 16384, 32768, 65536]:
        n = 1 << ell
        s = n*n
        r = (4*s*ell-1).bit_length()
        block = 1 << r
        assert r < n and 4*s*ell <= block < 8*s*ell
        assert 1+5*s+(s+1)*(s+n+1).bit_length() < block
        rows, cols = n, block // n
        u = 64 * ell
        q = u // 4096
        intervals = (cols+u-1) // u
        radius = s*ell // 1024
        assert 128*q >= ell
        cost = (2*(rows+cols) + 3*n + 8 + intervals*u*(1 << ((u+127)//128))
                + rows*intervals + radius//q + 2*rows + 3)
        assert cost <= s
        g = isqrt(s*ell) // 32
        assert g*(g+1)//2 <= radius
        if ell >= 32768:
            assert 4*n < g
    print("integer budget checks", 388)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for width in (1, 2):
        degree(width)
    cubes()
    odd_support()
    projections()
    minimal()
    flags()
    components()
    budgets()
