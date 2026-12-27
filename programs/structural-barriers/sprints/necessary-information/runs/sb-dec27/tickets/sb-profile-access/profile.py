"""Small signed profiles. Store a column with its xth bit at address x."""

from itertools import combinations, product

a, k, m, w = 6, 3, 64, 36
c = a+1+w
active = range(a+1, a+1+a)
full = (1 << m)-1


def bit(v, i):
    return (v >> i) & 1


def vec(f):
    return sum(f(i) << i for i in range(m))


def table(index, restrict=False):
    names = [vec(lambda x: bit(x, i)) for i in reversed(range(a))] + [0]
    for j in range(a):
        def entry(x):
            s, t, v = x >> 4, bit(x, 3), x & 7
            f = (v.bit_count() ^ bit(v, index[s]) ^ t) & 1
            if restrict and j >= 4 and s == j-4:
                return 0
            return f ^ bit(2*j, s)
        names.append(vec(entry))
    # The 30 other columns only see (s,t).
    for mask in range(2, 256, 2):
        col = vec(lambda x: bit(mask, x >> 3))
        if col not in names and col ^ full not in names:
            names.append(col)
            if len(names) == c:
                break
    assert len({min(q, q ^ full) for q in names}) == len(names) == c
    return tuple(names)


def profile(T):
    # All-ones inclusion counts give all pattern counts by inclusion-exclusion.
    # The upper half below consists of flipped copies.
    cols = [v | ((v ^ full) << m) for v in T]
    for size in range(k+1):
        for J in combinations(cols, size):
            z = (1 << (2*m))-1
            for v in J:
                z &= v
            yield (z & full).bit_count(), z.bit_count()


def mask(T, x):
    return sum(bit(T[z], x) << j for j, z in enumerate(active))


def describe(A, B, first, stop):
    # One representative pair per block in this finite control. Empty blocks
    # use two zero words. At each row choose the cheaper of the two matchings.
    changed = [x for x in range(first, stop) if mask(A, x) != mask(B, x)]
    centers = [mask(t, changed[0]) for t in (A, B)] if changed else [0, 0]
    for x in range(first, stop):
        u, v = mask(A, x), mask(B, x)
        if u == v:
            yield centers, False, 0, []
            continue
        d = min((0, 1), key=lambda i:
                (centers[i] ^ u).bit_count() + (centers[1-i] ^ v).bit_count())
        errors = [(side, z) for side, word in enumerate((u, v))
                  for j, z in enumerate(active) if bit(centers[side ^ d] ^ word, j)]
        yield centers, True, d, errors


def controls():
    family = list(product(range(3), repeat=4))
    for restrict in (False, True):
        tables = [table(i, restrict) for i in family]
        A = tables[0]
        key = list(profile(A))
        assert all(list(profile(T)) == key for T in tables[1:])
        counts = [len({T[z] ^ A[z] for T in tables}) for z in active]
        assert counts == [81]*4 + ([27]*2 if restrict else [81]*2)
        assert len(set(tables)) == 81
        assert all(len({T[z] for T in tables}) == 1 for z in set(range(c))-set(active))
        print("restricted, tables, counts, column sizes, separate bits, joint bits",
              restrict, len(tables), len(key), counts,
              sum((n-1).bit_length() for n in counts), (len(tables)-1).bit_length())
        stats = [0]*4
        for B in tables:
            for start in (0, 32):
                for x, (center, change, d, errors) in enumerate(
                        describe(A, B, start, start+32), start):
                    assert change == (mask(A, x) != mask(B, x))
                    stats[0] += a
                    if not change:
                        continue
                    recovered = [center[d], center[1 ^ d]]
                    stats[1] += 1
                    stats[2] += d
                    stats[3] += len(errors)
                    for side, z in errors:
                        recovered[side] ^= 1 << (z-active.start)
                    assert recovered == [mask(A, x), mask(B, x)]
        print("queries, changed, reversals, corrections", *stats)
        mix = list(A)
        mix[active[1]] = tables[-1][active[1]]
        for size in range(k):
            for digits in combinations(A[:a], size):
                keep = full
                for v in digits:
                    keep &= v
                assert (keep & mix[active[1]]).bit_count() == (keep & A[active[1]]).bit_count()
        joint = [(T[active[0]] & T[active[1]]).bit_count() for T in (A, mix)]
        assert joint[0] != joint[1]
        print("joint count before/after mixing", joint)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    controls()
