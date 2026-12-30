"""Check the nonport observation, direction multiplicity and conditional counts."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from random import Random

from layout import layout, sizes
from records import complete


def signatures():
    tests = 0
    for n in (3, 4):
        _, q, _, m = sizes(n)
        rows = list(range(3*m, 3*m+2*q))
        Random(n).shuffle(rows)
        model = layout(n, rows)
        baseline = {r: r % m for r in rows}
        incident = [set() for _ in range(n+1)]
        for i, j, _, _, _, r, _, s in model[2]:
            incident[i].add(r)
            incident[j].add(s)
        assert all(len(x) == n for x in incident)
        masks = product((0, 1), repeat=q) if n == 3 else [(1,)*q, (0,)*q]
        for mask in masks:
            for bits in product((0, 1), repeat=n):
                z = complete(n, m, model, bits, mask, baseline)[0]
                obs = {e[2] for e in z if e[0]=="E" and e[1] < 3*m <= e[2]}
                assert obs == set().union(*(incident[i+1] for i, x in enumerate(bits) if not x))
                tests += 1
    return tests


def line_counts():
    # Enumerate all disjoint ordered n-sets on a small auxiliary row system.
    N, n = 10, 3
    keys = Counter()
    size = 0
    for b in ordered_blocks(set(range(N)), n, n):
        size += 1
        for t in range(1, n+1):
            keys.update(frozenset().union(*p) for p in combinations(b, t))
    for s, count in keys.items():
        t = len(s)//n
        assert count*comb(N, n*t) == size*comb(n, t)
    # The monotonicity simplification uses the actual larger mixed row count.
    checks = 0
    for n in range(3, 41):
        N = 3*sizes(n)[3]//2
        for t in range(1, n+1):
            assert t*comb(n, t)*comb(N, n) <= n*comb(N, n*t)
            checks += 1
    return size, checks


def ordered_blocks(left, n, depth):
    if not depth:
        yield ()
        return
    for c in combinations(sorted(left), n):
        for tail in ordered_blocks(left.difference(c), n, depth-1):
            yield (c, *tail)


def unit(rows, N):
    return tuple(int(i in rows) for i in range(N))


def extend(space, vector):
    """Exact elimination. Return a fresh echelon basis."""
    v = vector
    for j, row in space:
        if v[j]:
            v = tuple(x-v[j]*y for x, y in zip(v, row, strict=True))
    if not any(v):
        return space
    i = next(i for i, x in enumerate(v) if x)
    return space+[(i, tuple(Fraction(x, v[i]) for x in v))]


def tests():
    rng = Random(1216)
    total = tight = 0
    for n, N in ((3, 16), (3, 25), (4, 21)):
        for j in range(10):
            unseen = list(range(N))
            rng.shuffle(unseen)
            space = []
            for i in range(j):
                if j % 2:
                    v = unit([i], N)
                else:
                    v = tuple(rng.randrange(-1, 2) for _ in range(N))
                space = extend(space, v)
            d = len(space)
            misses = 0
            for stage in range(n):
                selected = [unit(ids, N) for ids in combinations(unseen, n)]
                # Pivot coordinates of a member determine that member.
                piv = [i for i, _ in space]
                members = [v for v in selected if extend(space, v) is space]
                assert len({tuple(v[i] for i in piv) for v in members}) == len(members)
                upper = sum(comb(d+stage, i) for i in range(n+1))
                assert len(members) <= upper <= comb(d+2*n-1, n)
                tight += int(upper < len(selected))
                total += len(selected)
                row = unit(unseen[:n], N)
                unseen = unseen[n:]
                updated = extend(space, row)
                misses += int(updated is space)
                space = updated
            assert d+n-len(space) == misses
    return total, tight


if __name__ == "__main__":
    print("mixed attachment records", signatures())
    print("ordered block families and weighted bounds", line_counts())
    print("conditional indicators and nonvacuous stages", tests())
