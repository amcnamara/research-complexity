"""Integer prefix budgets and a common weighted sum for ordered matchings."""

from collections import defaultdict
from itertools import combinations
from random import Random


def matchings(sites):
    if not sites:
        yield ()
        return
    i = sites[0]
    for p, j in enumerate(sites[1:], 1):
        for rest in matchings(sites[1:p] + sites[p+1:]):
            yield ((i, j),) + rest


def packing(k, pairs):
    """The integer time f and the integer 2^F without numerical logarithms."""
    end = {j: i for i, j in pairs}
    assert len(set(sum(pairs, ()))) == 2*len(pairs)
    assert all(0 <= i < j < k for i, j in pairs)
    f, prod = [0], [1]
    closed = set()
    for j in range(k):
        u, v = f[-1], prod[-1]
        if j in end:
            closed.add(end[j])
            for s, i in enumerate(sorted(closed, reverse=True), 1):
                # There are s complete pairs in [i,j].
                u = max(u, f[i] + (1+s).bit_length()-1)
                v = max(v, prod[i]*(1+s))
        f.append(u)
        prod.append(v)
        assert 1 << u <= v <= 1 << (2*u)
    return f, prod


def groups(pairs, f):
    slots = defaultdict(list)
    for i, j in sorted(pairs):
        h = f[j+1] - f[i]
        d = 1 << (h.bit_length()-1)
        u = 3*f[i]
        a = ((u+d-1)//d+1)*d
        assert a-2*d < u <= a-d and a+d <= 3*f[j+1] < a+5*d
        slots[a, d].append((i, j))
    return slots


def structure(pairs, f, slots):
    assert len(slots) <= 6*f[-1]
    budget = defaultdict(int)
    powers = set()
    counts = [0, 0, 0]
    for (a, d), block in slots.items():
        s = len(block)
        assert (1+s)**3 < 1 << (7*d)
        assert max(i for i, j in block) < min(j for i, j in block)
        assert s*(s+1)//2 < 1 << (5*d)
        exp = 6*a+5*d
        assert 0 <= exp < 6*(a+d) and exp not in powers
        assert exp & -exp == d
        powers.add(exp)
        budget[a+d] += (s*(s+1)//2) << (6*a)
        for (p, t), other in slots.items():
            if p+t <= a+d:
                assert max(i for i, j in other) < min(j for i, j in block)
                if p+t <= a and other[0][0] > block[0][0]:
                    counts[0] += 1
            elif p >= a+d:
                counts[1] += 1
            else:
                assert p <= a and t >= 2*d
                assert max(i for i, j in other) < min(i for i, j in block)
                counts[2] += 1
    running = 0
    for b, amount in sorted(budget.items()):
        running += amount
        assert 0 <= running < 1 << (6*b)
    return counts


def labels(pairs, slots):
    """Take starts in order, most significant first. All other bits are free."""
    site = {i: 1 << (len(pairs)-p-1) for p, (i, j) in enumerate(sorted(pairs))}
    return [(sum(site[i] for i, j in block),
             [(site[i], rank << (6*a)) for rank, (i, j) in enumerate(block, 1)])
            for (a, d), block in sorted(slots.items())]


def color(x, lab):
    return (tuple((x & mask).bit_count() % 2 for mask, row in lab),
            sum(w for mask, row in lab for bit, w in row if bit & x))


def safe(x, y, pairs):
    """No suffix choice permits a violation. x,y contain only the starts."""
    diff = (x ^ y).bit_length()
    assert x < y
    i, j = pairs[len(pairs)-diff]
    return any(p < j and ((y & ~x) >> (len(pairs)-1-h)) & 1
               for h, (p, _) in enumerate(pairs) if p > i)


def finite():
    totals = [0, 0, 0, 0]
    for r in range(1, 6):
        for pairs in matchings(tuple(range(2*r))):
            f, prod = packing(2*r, pairs)
            slots = groups(pairs, f)
            structure(pairs, f, slots)
            lab = labels(pairs, slots)
            classes = defaultdict(list)
            for x in range(1 << r):
                classes[color(x, lab)].append(x)
            assert len(classes) <= 1 << (24*f[-1])
            for words in classes.values():
                for x, y in combinations(words, 2):
                    assert safe(x, y, pairs)
                    totals[3] += 1
            totals[0] += 1
            totals[1] += len(classes)
            totals[2] += 1 << r
    print("matchings, classes, start words, within-class comparisons", *totals)


def nested():
    # Zero-based coordinates. The first 12 pairs bridge four local pairs.
    pairs = tuple([(i, i+20) for i in range(12)] +
                  [(12, 13), (14, 17), (15, 18), (16, 19)])
    f, prod = packing(32, pairs)
    slots = groups(pairs, f)
    structure(pairs, f, slots)
    assert slots[4, 4] == [(10, 30), (11, 31)]
    assert slots[4, 1] == [(14, 17), (15, 18)]
    lab = labels(pairs, slots)
    bit = {i: 1 << (15-h) for h, (i, j) in enumerate(pairs)}
    # Losing an inner bit can pay for a single earlier gain without parities.
    x, y = bit[14], bit[10]
    assert color(x, lab)[1] == color(y, lab)[1]
    assert not safe(x, y, pairs) and color(x, lab) != color(y, lab)
    # With parity, both group sums can change in a genuine shared class.
    x, y = bit[11] | bit[14], bit[10] | bit[15]
    assert x < y and color(x, lab) == color(y, lab)
    assert safe(x, y, pairs)
    classes = defaultdict(list)
    for x in range(1 << len(pairs)):
        classes[color(x, lab)].append(x)
    checks = moved = 0
    for words in classes.values():
        for x, y in combinations(words, 2):
            assert safe(x, y, pairs)
            checks += 1
            moved += bool((x ^ y) & (bit[10] | bit[11]))
    assert moved
    print("nested classes, maximum size, comparisons, changing outer pair",
          len(classes), max(map(len, classes.values())), checks, moved)


def scaling():
    rng = Random(0x1229)
    for r in (16, 64, 256, 1024):
        totals = [0, 0, 0]
        for _ in range(12):
            p = list(range(2*r))
            rng.shuffle(p)
            pairs = tuple(sorted(tuple(sorted(z)) for z in zip(p[::2], p[1::2])))
            f, prod = packing(2*r, pairs)
            slots = groups(pairs, f)
            a = structure(pairs, f, slots)
            totals = [x+y for x, y in zip(totals, a)]
        print("r, reversed left, right, containing", r, *totals)


if __name__ == "__main__":
    finite()
    nested()
    scaling()
