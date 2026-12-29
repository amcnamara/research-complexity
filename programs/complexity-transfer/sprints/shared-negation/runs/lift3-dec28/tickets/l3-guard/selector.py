"""Finite rank and simultaneous pad tests. No asymptotic hardness is tested."""
from collections import Counter
from functools import cache
from itertools import permutations, product

V = 320
ALL = (1 << 16) - 1
OFFSETS = (-2, -1, 1, 2)
D = 3*V
L = 12  # two groups, six boundary incidences apiece
BLOCKS = range(3)


def bit(word, i):
    return word >> i & 1


def keep(i, value):
    return sum(1 << x for x in range(16) if bit(x, i) == value)


def drop(x, i):
    return (x >> (i+1) << i) | (x & ((1 << i)-1))


@cache
def group(left, right):
    # A group consists of adjacent vertices 2g and 2g+1 in the square of a cycle.
    strings = {8*drop(x, 2)+drop(y, 1) for x in range(16) if bit(left, x)
               for y in range(16) if bit(right, y) and bit(x, 2) == bit(y, 1)}
    if not strings:
        return 0, False
    p = next(iter(strings))
    span = {0}
    for q in strings:
        span |= {x ^ p ^ q for x in span}
    return len(span).bit_length()-1, True


def score(word):
    return sum(group(word[i], word[i+1])[0] for i in range(0, V, 2))


def change(base, block, row=None, slope=None):
    # The only internal edge of the active pair joins different groups.
    out = base.copy()
    i = 4*block+1
    if row is not None:
        out[i], out[i+1] = 1 << (4*row), 1 << (2*row)
    elif slope:
        out[i], out[i+1] = keep(2, 1), keep(1, 0)
    else:
        out[i], out[i+1] = 0, ALL
    return out


def lock(base, block, count):
    out = base.copy()
    assert 0 <= count <= 4*L
    for j in range(count):
        out[2*(6+block*4*L+j)] = keep(0, 0)
    return out


def positive(word, saved):
    for i, mask in enumerate(word):
        t = 0
        for block, row in saved.items():
            u = 4*block+1
            if i == u:
                t |= 4*row
            if i == u+1:
                t |= 2*row
        assert bit(mask, t)


def negative(word, block, slope):
    anchor = 4*block+1
    table = {}
    for i in range(V):
        for j in (1, 2):
            p = int(j == 1 and i < anchor)  # path from charged vertex 0
            b = int(j == 1 and i == anchor) * slope
            table[frozenset((i, (i+j) % V))] = (p, p ^ b)
    for i, mask in enumerate(word):
        star = [table[frozenset((i, (i+j) % V))] for j in OFFSETS]
        for a in range(16):
            if bit(mask, a):
                assert sum(t[bit(a, j)] for j, t in enumerate(star)) % 2 == (i == 0)


def selector(width):
    bins = D//width+1
    k = (bins-1).bit_length()
    q = 1 << k
    def padded(a, b, size):
        if b-a == 1:
            return [a]*size
        mid = (a+b)//2
        return padded(a, mid, size//2)+padded(mid, b, size//2)
    indexes = padded(0, bins, q)
    # Under a singleton bin the remaining path always takes zero.
    result = []
    for s in range(D+1):
        flags, label, count = [True], 0, 0
        for depth in range(k):
            span = q >> depth
            terms = []
            for i, active in enumerate(flags):
                midpoint = i*span+span//2
                test = indexes[midpoint] > indexes[midpoint-1] and s >= width*indexes[midpoint]
                terms.append(active and test)
            p = any(terms)
            count += len(terms) + len(terms)-1 + 1 + 2*len(terms)
            label = 2*label+p
            flags = [f and child for f in flags for child in (not p, p)]
        assert count == 4*(q-1) and sum(flags) == 1 and flags[label]
        assert indexes[label] == s//width and label == indexes.index(s//width)
        result.append(label)
    return result


def exact_ranks(codes, width, stats):
    # Use the first data pair. Fix its other group members to the zero tuple.
    # Release crossing incidences in the untouched groups, one at a time.
    context = [1]*V
    levels = [context.copy()]
    for vertex in range(4, V):
        internal = 1 if vertex % 2 else 2
        for i in range(4):
            if i != internal:
                context[vertex] |= context[vertex] << (1 << i)
                levels.append(context.copy())
    assert len(levels) == D-L+1
    assert all(score(w) == i for i, w in enumerate(levels))
    bins = D//width+1
    k = (bins-1).bit_length()
    for j in range(1, k+1):
        if width*((bins >> j)-1) < L:
            break
        for i in range(1 << (j-1)):
            low = codes.index((2*i) << (k-j))
            high = codes.index((2*i+1) << (k-j))
            assert high-low >= L and D-high >= L
            for row in range(2):
                pos = change(levels[low], 0, row=row)
                assert score(pos) == low
                positive(pos, {0: row})
            for slope in range(2):
                contribution = score(change(levels[0], 0, slope=slope))
                neg = change(levels[high-contribution], 0, slope=slope)
                assert score(neg) == high
                negative(neg, 0, slope)
                assert all((x & y) == x for x, y in zip(levels[low], levels[high-contribution]))
            stats['early_splits'] += 1


def test():
    stats = Counter()
    labels = {w: selector(w) for w in (4, 7, 8)}
    for width, codes in labels.items():
        exact_ranks(codes, width, stats)
    for order in permutations(BLOCKS):
        for choices in product(range(2), repeat=len(BLOCKS)):
            base = [ALL]*V
            saved = {}
            used = {w: set() for w in labels}
            for stage, current in enumerate(order):
                top = score(base)
                assert top >= 4*L
                for block in order[stage:]:
                    common = lock(base, block, 2*L)
                    for sign, value in product(range(2), repeat=2):
                        w = (change(base, block, row=value) if sign else
                             change(base, block, slope=value))
                        loss = top-score(w)
                        assert 0 <= loss <= L
                        if sign:
                            positive(w, {**saved, block: value})
                        else:
                            negative(w, block, value)
                            stats["empty" if not value else "live"] += 1
                        for target in (range(3*L, 4*L+1) if sign else range(L, 2*L+1)):
                            pad = target-loss
                            v = lock(w, block, pad)
                            assert score(v) == top-target
                            assert (pad >= 2*L if sign else pad <= 2*L)
                            if sign:
                                positive(v, {**saved, block: value})
                            # Negative legality passes to every deletion.
                            assert all((a & b) == a for a, b in zip(v, w))
                            assert all((a & b) == (a if sign else b)
                                       for a, b in zip(lock(base, block, pad), common))
                            stats["specializations"] += 1
                for width, codes in labels.items():
                    cuts = set()
                    for a, b in product(range(3*L, 4*L+1), range(L, 2*L+1)):
                        x, y = codes[top-a], codes[top-b]
                        assert x < y
                        j = (x ^ y).bit_length()-1
                        split = y >> j << j
                        assert x < split <= y
                        cuts.add(split)
                        stats["pairs"] += 1
                    assert not used[width] & cuts
                    used[width].update(cuts)
                saved[current] = choices[current]
                base = lock(change(base, current, row=choices[current]), current, 4*L)
                assert score(base) <= top-4*L
    print(dict(stats))


if __name__ == "__main__":
    test()
