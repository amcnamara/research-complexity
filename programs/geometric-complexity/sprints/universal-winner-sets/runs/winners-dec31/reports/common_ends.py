"""Exact cross-check of all dual and endpoint choices for small contacts."""
from itertools import product


def label(a, rows):
    key = sum(((a & row).bit_count() % 2) << i for i, row in enumerate(rows))
    return key + ((len(rows)-key.bit_count()) << len(rows))


def switches(d, rows, shape):
    u, v = shape
    assert u*v >= len(rows)+len(rows).bit_length()
    words = range(1 << d)
    labels = [label(a, rows) for a in words]
    trials = successes = 0
    for x in words:
        for c in words:
            if (x & c).bit_count() != 1:
                continue
            i = (x & c).bit_length()-1
            # Both ends depend on x, c and a column, never the measurement.
            ends = []
            for col in range(v):
                pair = []
                for r in range(u*v):
                    bit = labels[c] >> r & 1
                    y = int(r % v == col)
                    # main, helper, fallback, first reserve, second reserve
                    pair.append((y*(1-bit), y*(1-bit), y*bit,
                                 (1-bit)*(1-y), 1-bit))
                ends.append(pair)
            for a in words:
                f = (a >> i) & 1
                active = labels[a] & ~labels[c]
                for row, col in product(range(u), range(v)):
                    paid = []
                    for r in range(u*v):
                        bit = labels[a] >> r & 1
                        z = int(r//v == row)
                        weights = (z*bit, z*(1-f)*(1-bit), z*(1-f),
                                   z*f*bit, (1-z)*f*bit)
                        top = ends[col][r]
                        bottom = (0, 0, 0, top[-1], top[-1])
                        assert sum(w*b for w, b in zip(weights, bottom)) == f*bit*top[-1]
                        paid.extend(w*(s-t) for w, s, t in zip(weights, top, bottom))
                    assert sum(paid) == 1-f
                    trials += 1
                    pos = row*v+col
                    if a and not a & x and (active >> pos) & 1:
                        assert paid[5*pos] == 1 and sum(map(abs, paid)) == 1
                        successes += 1
                assert bool(active) == (labels[a] != labels[c])
    return trials, successes


def fiber_count(d, m):
    words = range(1 << d)
    checked = 0
    for rows in product(words, repeat=m):
        lab = [label(a, rows) for a in words]
        for x in range(1, 1 << d):
            outside = [a for a in words if not a & x]
            k0 = sum(lab[a] == lab[0] for a in outside)
            assert k0.bit_count() == 1
            for a in outside:
                n = 0
                for i in range(d):
                    if x >> i & 1:
                        same = sum(lab[c | (1 << i)] == lab[a] for c in outside)
                        assert same in (0, k0)
                        n += same
                assert n <= x.bit_count() * k0
                checked += 1
    return checked


def parameters():
    count = 0
    for d in range(64, 1025):
        k = d//8-(d-1).bit_length()
        e = d//k+2
        for j in (1, d//3, d//2, d-1, d):
            m = max(1, d-j-k+e)
            assert d+(d-j)*k < m*k+k*(k-1)
            assert d*2**(k-1) < 2**(d//8)
            count += 1
    return count


if __name__ == "__main__":
    for shape in ((1, 5), (5, 1), (2, 3), (3, 2)):
        print(shape, "all pairs, selected units", switches(4, (3, 12, 5), shape))
    print("simultaneous fiber counts", fiber_count(4, 2))
    print("parameters", parameters())
