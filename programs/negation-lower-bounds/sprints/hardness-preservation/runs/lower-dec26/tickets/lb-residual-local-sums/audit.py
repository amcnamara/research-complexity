"""Exact controls for the cover table, its envelope and genuine seed readouts."""
from itertools import product


def star_table():
    # D=2 is a finite scale control. Use score units 1/64, epsilon=1/64
    # and tau=1/32. The ambient arity bound is three.
    q = 2**4
    p, z = 1, 2
    dim = q + 2
    words = range(1 << dim)
    ys = [1 << j for j in range(2, dim)]
    assert 2**16 > q-1

    def direct(x):
        return (x & p) + 64*sum(bool(x & y) or (x & 3) == 3 for y in ys)

    def root_group(x):
        if not x & p:
            return 64*(x >> 2).bit_count()
        # The cover of the star on this branch is {z, y_1}.
        fixed = (q-1)*bool(x & z) + bool(x & (z | ys[0]))
        tail = 0 if x & z else (x >> 3).bit_count()
        return 1 + 64*(fixed+tail)

    real = [direct(x) for x in words]
    assert real == [root_group(x) for x in words]
    # The only nonzero portion is the q singleton terms at p=0.
    table = [real[x] if x & p else 2*q for x in words]
    assert (table[0], table[p]) == (32, 1)
    drops = [(x, x | p) for x in words if table[x] > table[x | p]]
    assert drops == [(0, p)]

    envelope = table.copy()
    for j in range(dim):
        bit = 1 << j
        for x in words:
            if x & bit:
                envelope[x] = max(envelope[x], envelope[x ^ bit])
    assert all(envelope[x] == max(2*q, table[x]) for x in words)
    for x in words:
        # Sparse if all y_i absent. Paid if at least one is present.
        if x >> 2:
            assert envelope[x] <= real[x]
        else:
            assert real[x] <= table[x] <= envelope[x]
    assert envelope[p] == 32
    print("star words, raw decreases, singleton envelope in units of 1/64",
          len(words), len(drops), envelope[p])

    # Second test uses units 1/2. Only p is at the root. z is below p=0.
    scores = [(x & p) + 2*bool(x & (p | z)) for x in range(4)]
    assert scores[z] >= 2 > scores[0] and scores[p] >= scores[z]
    print("descendant control, empty/p/z/both", scores)


def cube():
    m = 13
    words = range(1 << m)
    full = len(words)-1
    images = {sum(1 << ((a*i+b) % m) for i in range(1, 5))
              for a in range(1, m) for b in range(m)}
    h = [any(w & e == e for e in images) for w in words]
    losers = [w for w in words if not h[w] and
              all(w >> i & 1 or h[w | (1 << i)] for i in range(m))]
    assert len(images) == 78 and len(losers) == 247

    bits = []
    for i in range(m):
        center = 1 << i
        pairs = [(1 << ((i+a) % m)) | (1 << ((i-a) % m)) for a in (1, 3, 4)]
        other = full ^ center ^ sum(pairs)
        assert other.bit_count() == 6
        assert all(not e & center or e & other for e in images)
        flags = []
        for x in words:
            score = (22*bool(x & center) + 3*(x & other).bit_count()
                     + sum(bool(x & pair) for pair in pairs))
            wire = bool(x & center) and (bool(x & other) or all(x & pair for pair in pairs))
            assert (score >= 25) == wire
            flags.append(wire)
        assert all(any(not flags[x] and flags[x | (1 << j)] for x in words) for j in range(m))
        bits.append(flags)

    data = [sum(1 << i for i, flags in enumerate(bits) if flags[x]) for x in words]
    assert all(data[e] == e for e in images)
    pins = [3, 3 << 6, 3 << 10]
    answers = [[h[y | pin] for y in data] for pin in pins]
    assert all(all((y | pin).bit_count() >= 2 for pin in pins) for y in data)
    assert all(all(not h[x] or a[x] for x in words) for a in answers)
    root = [sum(flags) >= 2 for flags in zip(*answers)]
    fp = sum(root[x] and not h[x] for x in words)
    fn = sum(h[x] and not root[x] for x in words)
    good = ordered = 0
    for w, n in product(images, losers):
        ordered += all(not (data[w] | pin) & ~(data[n] | pin) for pin in pins)
        good += all(a[w] <= a[n] for a in answers)
    assert (good, ordered, fp, fn) == (9984, 0, 1140, 0)
    print("seed words, extremes, ordered answers, ordered words, root FP, FN",
          len(words), len(images)*len(losers), good, ordered, fp, fn)


if __name__ == "__main__":
    star_table()
    cube()
