"""Small structural identities for (9)-(12). Plain bit vectors over F_2."""

from itertools import product
from math import comb


def bit(mask, value):
    return (mask & value).bit_count() & 1


def pair(masks, value):
    return bit(masks[0], value) + 2 * bit(masks[1], value)


def partial():
    """D keeps two bits. Its kernel is the last bit. Vary H,c arbitrarily."""
    trials = exact = lost = 0
    for H in product(range(8), repeat=2):
        if not pair(H, 4):
            continue
        labels = [pair(H, x) for x in range(8)]
        for c in range(8):
            for masks in product(range(4), repeat=3):
                names = (0, 1, 2)
                reads = [[r + 4*z for z in (0, 1) if mask >> z & 1]
                         for mask, r in zip(masks, names)]
                checks = []
                for u in range(4):
                    signs = [{bit(c, x) ^ bit(u, labels[x]) for x in row}
                             for row in reads]
                    if 1 in signs[0]:
                        assert bit(c, 4) != bit(u, labels[4])
                        continue
                    checks.append((u, signs))
                assert checks
                for x in range(8):
                    answers = {0, 1}
                    for u, signs in checks:
                        possible = {bit(u, labels[x])}
                        for r in (1, 2):
                            if r & x:
                                possible = {a ^ b for a in possible for b in signs[r]}
                        answers &= possible
                    trials += 1
                    assert answers <= {bit(c, x)}
                    if masks == (3, 3, 3):
                        exact += 1
                        assert answers == {bit(c, x)}
                    lost += not answers
    assert lost > 0
    return trials, exact, lost


def charts():
    """Y has two bits and z one. Each projection changes the second row.
    For (9) keep all bijections and test the unique lifted unit readings."""
    good = []
    for A, E, K in product(((1, 2), (1, 3)), range(4), range(8)):
        def encode(x):
            y, z = x & 3, x >> 2
            return pair(A, y ^ (E*z)) | (bit(K, x) << 2)

        values = [encode(x) for x in range(8)]
        if len(set(values)) < 8:
            continue
        G = {(r, k): values.index(pair(A, r) | (k << 2))
             for r, k in product(range(4), range(2))}
        good.append((E, K, G))
    total = dense = 0
    for (E, _, Gi), (_, K, Gj) in product(good, repeat=2):
        for name in (0, 1, 2):
            target = Gi[name, 0]
            y, z = target & 3, target >> 2
            delta = y ^ name ^ E*z
            ans = Gj[name, 0] ^ (Gj[1, 0] ^ Gj[2, 0] if E == 3 else Gj[E, 0])*z
            ans ^= Gj[0, bit(K, y)]
            for r in (1, 2):
                if r & delta:
                    ans ^= Gj[r, 0]
            assert ans == y
            total += 1
            dense += E == 3 and z == 1
    assert dense
    return total, dense


def clash():
    """Off by one in the projection. Check visibility throughout the shifted tail."""
    n = 0
    for length in range(2, 13):
        a0 = 1
        a1 = 1 ^ 2 ^ (1 << length)
        assert a0 & 1 == a1 & 1 and a0 >> length != a1 >> length
        shift = [(1 << i) ^ (1 << (i+1)) for i in range(1, length)]
        for start in ((a0,), (a1,), (a0, a1)):
            space = {0}
            for x in (*start, *shift, 1 << length):
                space |= {x ^ y for y in space}
                # The number of elements is 2^rank.
                assert {y % len(space) for y in space} == set(range(len(space)))
                n += 1
            assert len(space) == 2**(1+length)
    return n


def lane():
    # Fix the reliable first row to zero and the right factor to diag(1,0).
    # Independent uses of d by the two products in the first output.
    def first(flags):
        return {d ^ e for d in flags for e in flags}
    assert first((0, 1)) == {0, 1}
    assert first(()) == set()
    assert {d ^ d for d in (0, 1)} == {0}


def average():
    """Exact integer test of (13) and the local repair option."""
    trials = 0
    for p in range(2, 33):
        for e, k in product(range(1, p), repeat=2):
            total = comb(p, e)
            strict = comb(p-k, e)
            local = sum(comb(k, j)*comb(p-k, e-j)
                        for j in range(k*e//(2*p) + 1))
            for degree in range(1, min(k, 6)+1):
                rank = sum(comb(k, j) for j in range(1, degree+1))
                assert strict * rank * e**degree <= total * p**degree
                assert local * rank * e**degree <= total * (8*p)**degree
                trials += 1
    return trials


def route():
    """Test closure with a deliberately bad predecessor list, on a small cube.
    The thresholds exercise the rule, outside its asymptotic calibration."""
    p, levels = 32, 5
    vertices = set(range(p))
    paths = {(x, y): {x ^ ((x ^ y) & ((1 << j)-1))
                      for j in range(levels+1)}
             for x, y in product(vertices, repeat=2)}
    # Vertex zero repeatedly uses vertex one. Other lists omit just themselves.
    def failed(y, bad):
        if y == 0:
            return 1 in bad
        return 2 * len(bad - {y}) >= p-1

    grew = 0
    for seed in vertices:
        faults = {seed}
        while True:
            marked = {y: sum(bool(paths[x, y] & faults) for x in vertices)
                      for y in vertices}
            assert sum(marked.values()) <= (levels+1)*p*len(faults)
            bad = {y for y in vertices if marked[y] >= 8}
            assert faults <= bad
            more = {seed} | {y for y in vertices if failed(y, bad)}
            assert faults <= more and len(more) <= 2
            if more == faults:
                break
            grew += 1
            faults = more
        assert all(not failed(y, bad) for y in vertices - faults)
    assert grew
    return grew


if __name__ == '__main__':
    lane()
    print(dict(partial_full_silent=partial(), translations_dense=charts(),
               shifted_prefixes=clash(), faulty_lane=True,
               average=average(), closures_growing=route()))
