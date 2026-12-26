"""Finite checks of the three successive choices in review.md. Standard library."""
from functools import cache
from itertools import combinations


def subsets(mask):
    s = mask
    while s:
        yield s
        s = (s - 1) & mask
    yield 0


@cache
def partitions(s):
    """All bucket partitions up to renaming. Empty buckets never get selected."""
    if not s:
        return ((),)
    bit = s & -s
    return tuple((piece | bit,) + tail
                 for piece in subsets(s ^ bit)
                 for tail in partitions(s ^ bit ^ piece))


def selections(bucket_domain, separate, cover):
    """Coloring is injective only on separate. Keep all buckets meeting cover."""
    for groups in partitions(bucket_domain):
        if all((g & separate).bit_count() <= 1 for g in groups):
            yield sum(g for g in groups if g & cover)


def scores(n, active):
    base = active.bit_count() << n
    return base + active, base - active


def crosses(n, x, y, region):
    return any(a > b for a, b in zip(scores(n, x & region), scores(n, y & region)))


def all_pairs(n):
    space = range(1 << n)
    full = (1 << n) - 1
    guards = [0, 0]
    tied = strict = mixed = 0
    for mask in space:
        assert sorted(subsets(mask)) == [x for x in space if not x & ~mask]
    if n == 5:
        assert len(set(partitions(full))) == 52
    for c in space:
        choices = []
        for x in space:
            plus, minus = x & ~c, c & ~x
            masks = tuple(subsets(full ^ (plus | minus)))
            choices.append((plus, minus, masks))
        for x, (px, nx, free_x) in enumerate(choices):
            for y, (py, ny, free_y) in enumerate(choices):
                if not (x & ~y):  # no increasing bit accepts x and rejects y
                    continue
                for lx in free_x:
                    left = px | lx
                    for hy in free_y:
                        right = ny | hy
                        if left & ny:
                            bit = (left & ny) & -(left & ny)
                            assert x & bit and not y & bit
                            guards[0] += 1
                            continue
                        if right & px:
                            bit = (right & px) & -(right & px)
                            assert x & bit and not y & bit
                            guards[1] += 1
                            continue
                        # Vary every coloring on both differences, even when
                        # many extras of x or holes of y share a bucket.
                        for b in selections(right & ~left, nx, ny):
                            for a in selections(left & ~right, py, px):
                                region = a | b
                                assert not ((x & ~y) & ~region)
                                xc, yc = (x & region).bit_count(), (y & region).bit_count()
                                assert xc >= yc and crosses(n, x, y, region)
                                tied += xc == yc
                                strict += xc > yc
                                mixed += bool(px and nx and py and ny)
    assert all(guards) and tied and strict and mixed
    return guards, tied, strict, mixed


def negative_controls():
    # Same pair of unequal counts, under two different centers.
    # c = 000, L = 111, H = 000. Drop injectivity on the extras of y.
    # c = 111, L = 000, H = 111. Drop injectivity on the holes of x.
    for c in [0, 7]:
        x, y = 1, 6
        assert x & ~y and ((y & ~c) | (c & ~x)).bit_count() == 2
        assert not crosses(3, x, y, 7)  # one bucket, both comparisons fail


def antichain():
    """Correlated positive signals, enormous multiplicities and an arbitrary tie rule."""
    bits = 10
    terms = [sum(1 << i for i in s) for s in combinations(range(bits), bits // 2)]
    m = len(terms)
    width = 2 * m
    core = ((1 << m) - 1) << m
    # The two wires in each pair have the same multiplicity.
    copies = [(1 << (160 + (i % 17))) + i for i in range(m)]
    level = sum(copies)
    positive, negative = [], []
    for u in range(1 << bits):
        hits = [i for i, t in enumerate(terms) if u & t == t]
        # Low wires are monomials. High wire i is the OR of all other monomials.
        flags = sum(1 << i for i in hits)
        high = sum(1 << (m + i) for i in range(m) if flags & ~(1 << i))
        z = flags | high
        weight = sum(a * (((z >> i) & 1) + ((z >> (i+m)) & 1))
                     for i, a in enumerate(copies))
        if u.bit_count() != bits // 2:
            assert (weight < level if u.bit_count() < bits // 2 else weight > level)
            continue
        assert weight == level and (z ^ core).bit_count() == 2
        (positive if hits[0] % 2 else negative).append(z)
    # One bucket for low and one for high covers all changes.
    # The counts tie, so the tie-breaking part of the two scores is essential.
    region = (1 << width) - 1
    for x in positive:
        for y in negative:
            assert x.bit_count() == y.bit_count() == m
            assert crosses(width, x, y, region)
    return width, level.bit_length(), len(positive) * len(negative)


if __name__ == "__main__":
    negative_controls()
    print("guards, ties, strict, both mixed", all_pairs(5))
    print("signals, weight bits, antichain pairs", antichain())
