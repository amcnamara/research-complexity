"""Exact positive counting with independent alternatives per requirement."""
from collections import Counter
from functools import lru_cache
from itertools import product, combinations


def bits(x):
    while x:
        v = x & -x
        yield v
        x ^= v


def subsets(x):
    while x:
        yield x
        x = (x-1) & x


def vectors(groups):
    return product(*(range(g.bit_count()+1) for g in groups))


def blocks(xs, size):
    vs = tuple(bits(xs))
    return tuple(sum(vs[i:i+size]) for i in range(0, len(vs), size))


@lru_cache(None)
def raw_count(block, need):
    # all positive clauses of size |block|-need+1
    if not need:
        return ()
    return tuple(sum(c) for c in combinations(bits(block), block.bit_count()-need+1))


@lru_cache(None)
def alternatives(group, need):
    small = blocks(group, 2)
    return {tuple(c for g, quota in zip(small, qs) for c in raw_count(g, quota))
            for qs in vectors(small) if sum(qs) >= need}


@lru_cache(None)
def requirements(universe, p):
    groups = blocks(universe, 4)
    return tuple(tuple(branch for g, cap in zip(groups, caps)
                       for branch in alternatives(g, cap+1))
                 for caps in vectors(groups) if sum(caps) < p)


def accepts(req, x):
    return any(all(c & x for c in branch) for branch in req)


def test(m):
    u = (1 << m)-1
    stats = Counter()
    for x in range(u+1):
        p = x.bit_count()
        for i in range(m+2):
            assert all(accepts(req, x) for req in requirements(u, i)) == (p >= i)
            stats["counts"] += 1
        for v in bits(x):
            reqs = requirements(u ^ v, p)
            failed = next(req for req in reqs if not accepts(req, x))
            forced = failed+((v,),)
            assert sum(all(c & x for c in b) for b in forced) == 1
            stats["forced"] += 1
            for fresh in subsets(u ^ x):
                y = (x ^ v) | fresh
                assert not v & y and all(accepts(req, y) for req in reqs)
                stats["switched"] += 1
    return stats


if __name__ == "__main__":
    print(sum((test(m) for m in range(1, 10)), Counter()))
