"""Finite checks of the late-shift counting argument. No machine assumptions."""

from itertools import product


def partitions(n):
    def grow(row, fresh):
        if len(row) == n:
            yield row
        else:
            for v in range(fresh + 1):
                yield from grow(row + (v,), max(fresh, v+1))
    yield from grow((), 0)


def intact(row):
    m = len(row) // 2
    return tuple(sum(row[i] == row[m+(i+s) % m] for i in range(m))
                 for s in range(m))


def ownership(m):
    count = 0
    for row in partitions(2*m):
        a = intact(row)
        sizes = [(row[:m].count(c), row[m:].count(c)) for c in set(row)]
        h = max(x+y for x, y in sizes)
        assert sum(a) == sum(x*y for x, y in sizes)
        assert 2*sum(a) <= m*h
        count += 1
    return count


def projections(d):
    """After translation by a base point, test every left projection.

    The largest right projection consists of the vectors orthogonal to
    all left vectors. Its subsets can only decrease the product.
    """
    size = 1 << d
    right = [sum(1 << y for y in range(size) if (x & y).bit_count() % 2 == 0)
             for x in range(size)]
    for a in range(1, 1 << size, 2):  # contain zero
        compatible = (1 << size) - 1
        for x in range(size):
            if a >> x & 1:
                compatible &= right[x]
        assert a.bit_count() * compatible.bit_count() <= size
    return 1 << (size - 1)


def products(m):
    """Enumerate all nonempty products for all partitions of 2m positions."""
    count = 0
    for row in partitions(2*m):
        patterns = []
        for c in sorted(set(row)):
            basis = [1 << i for i, label in enumerate(row) if label == c]
            values = [0]
            for bit in basis:
                values += [a + bit for a in values]
            patterns.append([[v for j, v in enumerate(values) if mask >> j & 1]
                             for mask in range(1, 1 << len(values))])
        for s, co in enumerate(intact(row)):
            ones = 0
            for a in range(1 << (2*m)):
                parity = sum((a >> i) & (a >> (m + (i+s) % m)) & 1
                             for i in range(m)) % 2
                ones |= parity << a
            for choices in product(*patterns):
                block = sum(1 << sum(t) for t in product(*choices))
                if block & ones in (0, block):
                    assert block.bit_count() <= 1 << (m+co)
                count += 1
    return count


def menu(m):
    """Exhaust all pairs of ownership profiles, including adaptive assignment."""
    profiles = {(max(row.count(j) for j in set(row)), intact(row))
                for row in partitions(2*m)}
    count = 0
    for (h1, a), (h2, b) in product(profiles, repeat=2):
        # Taking the better count separately for each shift dominates all choices.
        h = max(h1, h2)
        upper = sorted(map(max, a, b), reverse=True)
        assert sum(upper) <= 2*m*h
        for k in range(1, m+1):
            assert sum(upper[:k]) <= 2*m*h
        count += 1
    return count


def offset_check():
    """A fixed favorable offset for each shift need not be shared.

    For each offset the intact counts must satisfy a row budget. Give the
    low and high positions opposite offsets and charge the actual column sums.
    """
    m = 4
    # Two partitions keep disjoint cyclic matchings intact.
    rows = [tuple(range(m)) + tuple((j-s) % m for j in range(m))
            for s in (0, 1)]
    a, b = map(intact, rows)
    assert a == (4, 0, 0, 0) and b == (0, 4, 0, 0)
    assert min(max(a[:2]), max(b[:2])) == m
    assert sum(max(x, y) for x, y in zip(a, b)) == 2*m

    # Capacity two implies a sum of at most four intact pairs per row.
    # Relax to all profiles with that bound, independently at both offsets.
    profiles = [p for p in product(range(m+1), repeat=m) if sum(p) <= m]
    count = 0
    for a, b in product(profiles, repeat=2):
        # One forced charge when at least m/2 pairs split.
        paid = [(x <= 2) + (y <= 2) for x, y in zip(a, b)]
        assert sum(paid) >= 6
        assert max(paid) == 2
        count += 1
    return count


if __name__ == "__main__":
    print("ownership partitions", [ownership(m) for m in range(1, 5)])
    print("translated projections", [projections(d) for d in range(1, 5)])
    print("product/shift tests", [products(m) for m in (1, 2)])
    print("two-entry profile pairs", [menu(m) for m in range(1, 5)])
    print("offset tables", offset_check())
