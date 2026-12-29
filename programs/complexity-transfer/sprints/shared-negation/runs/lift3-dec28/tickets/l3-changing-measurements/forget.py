"""Small exact-set check of the effect of a single deleted coordinate.

The column mask and codes never enter. Test the old list additions, shift
of the last right side, auxiliary replacement and activation separately.
"""
from collections import Counter

units = (1, 2, 4)
names = (0, *units)
lists = names  # One auxiliary bit, multiplied by this 3-bit vector.
words = range(8)


def subspaces():
    result = []
    for mask in range(1, 256, 2):
        W = {i for i in words if mask >> i & 1}
        if all(x ^ y in W for x in W for y in W):
            result.append(W)
    return result


def exact(C, W, r):
    mask = (1 << r) - 1
    return {(j, name): {(y, z) for y in W for z in (0, 1)
                        if (C[y] ^ z*j ^ name) & mask == 0}
            for j in lists for name in names}


def covers(table, j):
    return all(table[j, name] for name in names)


def add(A, B):
    return {(a ^ b, s ^ t) for a, s in A for b, t in B}


def step(old, r, phi, decrease):
    new = {k: set() for k in old}
    frozen = {k: set() for k in old}
    fixed = {k: set() for k in old}
    for prev in lists:
        for j in lists:
            for c in (0, 1):
                for shift in ([0, 1 << (r-1)] if decrease else [0]):
                    correction = old[prev, 0]
                    for e in units:
                        if (c*j ^ shift) & e:
                            correction = add(correction, old[prev, e])
                    for name in names:
                        joined = add(old[prev, name], correction)
                        rows = {(y, c) for y, z in joined if not z and not (y & phi)}
                        new[j, name] |= rows
                        if prev == j:
                            frozen[j, name] |= rows
                        if not shift:
                            fixed[j, name] |= rows
    return new, frozen, fixed


def check(C, W, r, stats):
    rho = len(W).bit_length() - 1
    full = exact(C, W, r)
    if not any(covers(full, j) for j in lists):
        return
    assert r <= rho + 1
    partial = {k: {(y, z) for y, z in rows if (y + z + k[0]) % 3}
               for k, rows in full.items()}
    for phi in units:
        K = {y for y in W if not y & phi}
        drop = (K != W)
        assert len(K) << int(drop) == len(W)
        for exact_source, old in ((True, full), (False, partial)):
            if not any(covers(old, j) for j in lists):
                continue
            hit = any(y & phi for rows in old.values() for y, _ in rows)
            assert not hit or drop
            if exact_source:
                assert hit == drop
                if r == rho and hit and not any(y & phi for j in lists for y, _ in old[j, 0]):
                    stats["zero name misses"] += 1
            for decrease in range(1 + int(hit and r > 0)):
                new, frozen, fixed = step(old, r, phi, decrease)
                target = exact(C, K, r-decrease)
                assert all(new[k] <= target[k] for k in target)
                assert not exact_source or new == target
                stats["transitions"] += 1
                stats["partial"] += new != target
                active = any(covers(new, j) for j in lists)
                if active:
                    assert r-decrease <= rho-int(drop)+1
                else:
                    stats["inactive"] += 1
                if exact_source and r == rho and decrease == drop and active:
                    stats["true arrivals"] += 1
                    stats["frozen list loses row"] += frozen != target
                    stats["fixed last bit loses row"] += fixed != target
                    stats["new coverage"] += any(covers(new, j) and not covers(old, j)
                                                 for j in lists)


if __name__ == "__main__":
    counts = Counter()
    spaces = subspaces()
    assert len(spaces) == 16
    for a, b, c in ((1, 2, 4), (0, 0, 0), (1, 1, 3), (1, 3, 5),
                    (3, 5, 6), (2, 7, 2), (4, 6, 1), (7, 7, 7)):
        values = [(a if y & 1 else 0) ^ (b if y & 2 else 0) ^ (c if y & 4 else 0)
                  for y in words]
        for space in spaces:
            for rank in range(4):
                check(values, space, rank, counts)
    print(dict(counts))
    assert len(counts) == 8 and min(counts.values()) > 0
