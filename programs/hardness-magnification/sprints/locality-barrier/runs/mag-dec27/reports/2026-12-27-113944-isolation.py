"""Finite controls for the local isolation bound and advice price."""
from itertools import combinations


def degrees(k, fiber):
    # Bit vectors encode evaluations of squarefree monomials, not coefficients.
    pivots = {}
    def reduce_word(v):
        while v and (v.bit_length() in pivots):
            v ^= pivots[v.bit_length()]
        return v

    out = {}
    for d in range(k + 1):
        for positions in combinations(range(k), d):
            mask = sum(1 << j for j in positions)
            word = sum(1 << i for i, x in enumerate(fiber) if x & mask == mask)
            val = reduce_word(word)
            if val:
                pivots[val.bit_length()] = val
        for i, x in enumerate(fiber):
            if x not in out and not reduce_word(1 << i):
                out[x] = d
    assert len(out) == len(fiber)
    return out


def fibers(k):
    for bits in range(1, 1 << (1 << k)):
        yield tuple(x for x in range(1 << k) if bits >> x & 1)


def checks():
    count = points = 0
    small = {}
    for k in range(1, 5):
        for s in fibers(k):
            a = degrees(k, s)
            if k == 2:
                small[s] = a
            # Kraft bound with p=1/3. Directly implies the uniform average
            # inequality by the arithmetic-geometric mean inequality.
            assert sum(2 ** (k - i) for i in a.values()) <= 3 ** k
            count += 1
            points += len(s)
    print("nonempty fibers and distinguished points", count, points)
    products = entries = 0
    for s, a in small.items():
        for t, b in small.items():
            d = degrees(4, tuple(x + 4 * y for x in s for y in t))
            assert all(d[x + 4 * y] == a[x] + b[y] for x in s for y in t)
            products += 1
            entries += len(d)
    print("products and points", products, entries)


def lookup():
    # An affine address into eight bins, two active. Correlations across
    # blocks are allowed. Count a hit only if alone in its own support.
    from itertools import product
    groups = [(0, 1, 2, 3), (4, 5, 6, 7)]
    samples = hits = 0
    for a, b, c, offset in product(range(8), repeat=4):
        def h(x):
            return (offset ^ (a if x & 1 else 0) ^ (b if x & 2 else 0)
                    ^ (c if x & 4 else 0))
        for group in groups:
            labels = [h(x) for x in group]
            hits += sum(i < 2 and labels.count(i) == 1 for i in labels)
            samples += len(group)
    assert hits * 8 >= samples
    print("private active hits and opportunities", hits, samples)


def swap():
    from itertools import product
    def part(a, b, c, d, e, repaired):
        fixed = (not c and e and not d) if repaired else (c and e)
        return bool((a != b and c and d and not e) or (a and b and fixed))
    for repaired in (False, True):
        changed = [''.join(map(str, (a, b, c, d, e)))
                   for a, b, c, d, e in product((0, 1), repeat=5)
                   if part(a, b, c, d, e, repaired) != part(a, c, b, e, d, repaired)]
        assert changed == (['01101', '01110'] if repaired else
                           ['01101', '01110', '10110', '11001', '11101', '11110'])
        print("repaired", repaired, changed)


if __name__ == "__main__":
    checks()
    lookup()
    swap()
