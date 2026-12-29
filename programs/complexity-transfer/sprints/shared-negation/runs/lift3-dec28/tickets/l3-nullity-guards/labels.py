"""Tiny exhaustive controls for the positive label operations. No input files."""
from itertools import product


def dot(a, b):
    return (a & b).bit_count() & 1


def transform(rows, combine):
    """Return at u and c the combination of rows[x][c xor <u,x>]."""
    size = len(rows)
    assert size > 0 and size & (size-1) == 0
    bit = 1
    out = list(rows)
    while bit < size:
        for k in range(size):
            if k & bit:
                continue
            a, b = out[k], out[k | bit]
            out[k] = (combine(a[0], b[0]), combine(a[1], b[1]))
            out[k | bit] = (combine(a[0], b[1]), combine(a[1], b[0]))
        bit *= 2
    return out


def spectrum(bits):
    return transform([(x, False) for x in bits], lambda x, y: x or y)


def add_spectra(left, right):
    sums = [((x and u) or (y and v), (x and v) or (y and u))
            for (x, y), (u, v) in zip(left, right)]
    return [z for z, _ in transform(sums, lambda x, y: x and y)]


def affine_tests(q):
    n = 1 << q
    values = range(n)
    sets = [frozenset(j for j in values if mask >> j & 1) for mask in range(1 << n)]
    all_bits = {s: [v in s for v in values] for s in sets}
    spectra = {s: spectrum(b) for s, b in all_bits.items()}
    for s in sets:
        assert all(spectra[s][u][z] == any(dot(u, v) == z for v in s)
                   for u, z in product(values, range(2)))
    affine = [s for s in sets if all(x ^ y ^ z in s for x, y, z in product(s, repeat=3))]
    hull = {s: frozenset.intersection(*(t for t in affine if s <= t)) for s in sets}
    enlarged = 0
    for a, b in product(sets, repeat=2):
        true = frozenset(x ^ y for x in a for y in b)
        out = add_spectra(spectra[a], spectra[b])
        assert out == all_bits[hull[true]]
        if a in affine and b in affine:
            assert out == all_bits[true]
        enlarged += out != all_bits[true]
    print("marginals", q, len(sets)**2, len(affine)**2, enlarged)
    assert enlarged > 0 or q == 1


def label(forms, vector):
    return sum(dot(h, vector) << i for i, h in enumerate(forms))


def flag_rows(forms, vectors, size):
    out = {}
    for v in vectors:
        key = label(forms, v)
        row = out.setdefault(key, [set() for _ in range(size)])
        for i in range(size):
            row[i].add((v >> i) & 1)
    return out


def mix(old, new, h):
    return new[:h] + old[h:]


def staged(old, new, extra, vectors, size):
    """Enumerate dual-rail values on three toy wires after each collision."""
    assert len(old) == len(new)
    state = flag_rows(old + extra, vectors, size)
    for i in range(len(new)):
        nxt = {}
        for key, signs in state.items():
            possible = {dot(new[i], sum(s << j for j, s in enumerate(v)))
                        for v in product(*signs)}
            for bit in possible:
                dest = (key & ~(1 << i)) | (bit << i)
                target = nxt.setdefault(dest, [set() for _ in range(size)])
                for j in range(size):
                    target[j].update(signs[j])
        state = nxt
    out = {}
    for key, row in state.items():
        target = out.setdefault(key % (1 << len(new)), [set() for _ in range(size)])
        for j in range(size):
            target[j].update(row[j])
    return out


def route_tests():
    size = 3
    old = (1, 2)
    sets = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 5, 6), (2, 5), (0, 7)]
    good = wrong = merged = repaired = 0
    for vectors, new in product(sets, product(range(8), repeat=2)):
        expected = flag_rows(new, vectors, size)
        failed = staged(old, new, (), vectors, size) != expected
        wrong += failed
        for extra in product(range(8), repeat=2):
            if not all(len(flag_rows(mix(old, new, h) + extra, vectors, size))
                       == len(vectors) for h in range(3)):
                continue
            good += 1
            merged += len(expected) < len(vectors)
            repaired += failed
            assert staged(old, new, extra, vectors, size) == expected
    assert wrong and repaired and merged
    print("routing", good, merged, wrong, repaired)


if __name__ == "__main__":
    for width in (1, 2, 3):
        affine_tests(width)
    route_tests()
