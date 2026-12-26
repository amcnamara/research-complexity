"""Finite stationary faces, common addresses, and order compensation.

All cube ranks with codomain {0,1,2} in four dimensions. Separate from
the seed draw and the prefix sampling proof.
"""
from collections import Counter
from itertools import combinations, permutations

from exchange import bits, choose, sets


def monotone(dim, levels):
    ranks = [(a,) for a in range(levels)]
    for _ in range(dim):
        ranks = [a + b for a in ranks for b in ranks if all(x <= y for x, y in zip(a, b))]
    return ranks


def faces():
    stats = Counter()
    cube = 15
    for rank in monotone(4, 3):
        stats["ranks"] += 1
        for core in range(1, cube):
            i = rank[core]
            if i != rank[cube]:
                stats["moving"] += 1
                continue
            stats["stationary"] += 1
            low, mid, high = 2*i-1, 2*i, 2*i+1

            def h(x):
                return int(x & core == core)

            def cut(x, a):
                return 2*rank[x]+h(x) >= a

            for x in range(16):
                assert cut(x, low) == cut(x, mid)
                assert cut(x, high) == h(x)
                stats["face_words"] += 1

            free = cube ^ core
            for v in bits(core):
                y = cube ^ v
                assert not cut(y, high)
                if rank[y] < i:
                    assert not cut(y, low) and not cut(y, mid)
                    stats["middle"] += 1
                else:
                    assert rank[y] == i
                    assert all(cut(core, a) == cut(y, a)
                               for a in range(-1, 8) if a != high)
                    stats["guard"] += 1

            for m in sets(core):
                if not cut(free | m, mid):
                    continue
                if any(cut(free | (m ^ v), mid) for v in bits(m)):
                    continue
                stats["minimal"] += 1
                for t in sets(m):
                    assert (t == m) == cut(free | t, mid) == cut(free | t, low)
                for t in sets(core ^ m):
                    x = free | m | t
                    assert rank[x] == i and cut(x, high) == (t == core ^ m)
                # The single-deletion losses need not themselves suffice.
                forced = sum(v for v in bits(core) if rank[cube ^ v] < i)
                assert forced & m == forced
                if not cut(free | forced, mid):
                    stats["insufficient"] += 1
    assert stats["ranks"] == 7581
    assert stats["middle"] and stats["guard"] and stats["insufficient"]
    return stats


def orders():
    # Each individual order is exhaustive. Pair them at a second,
    # smaller dimension with arbitrary disagreements and tied weights.
    stats = Counter()
    cube = 63
    core = 7
    for perm in permutations(bits(cube)):
        for signed in choose(cube, 1):
            order = tuple(b for b in perm if b != signed)
            for length in (1, 2):
                prefix = sum(order[:length])
                for fixed in sets(cube ^ core):
                    x = core | fixed
                    for v in bits(core & ~(prefix | signed)):
                        for z in sets(cube & ~(x | signed)):
                            if not z & prefix:
                                continue
                            y = (x ^ v) | z
                            assert (x & signed) == (y & signed)
                            diff = 0
                            for b in perm:
                                diff += bool(y & b) - bool(x & b)
                                assert diff >= 0
                            stats["shift"] += 1

    cube = 31
    core = 7
    avoid = 0
    for perm, other in combinations(permutations(bits(cube)), 2):
        prefixes = [sum(w[:2]) for w in (perm, other)]
        for x in (core, core | 8, core | 16):
            fresh = [p & ~x for p in prefixes]
            if 0 in fresh:
                continue
            z = (fresh[0] & -fresh[0]) | (fresh[1] & -fresh[1])
            for v in bits(core & ~(prefixes[0] | prefixes[1])):
                y = (x ^ v) | z
                for w in (perm, other):
                    for weights in ((3, 2, 2, 0, 0), (9, 7, 4, 3, 1), (1, 0, 0, 0, 0)):
                        def total(u):
                            return sum(a for b, a in zip(w, weights) if b & u)
                        assert total(y) >= total(x)
                        stats["joint_weight"] += 1
                if z.bit_count() == 2:
                    stats["distinct"] += 1
                else:
                    stats["shared"] += 1
        # A rank proof and a separate guard may choose incompatible orders.
        if perm[0] == 1 and other[0] == 2:
            avoid += 1
    assert avoid and stats["distinct"] and stats["shared"]
    return stats


if __name__ == "__main__":
    print(faces())
    print(orders())
