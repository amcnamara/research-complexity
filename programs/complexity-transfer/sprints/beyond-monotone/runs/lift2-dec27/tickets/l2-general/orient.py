"""Finite checks of the local-stub argument in hosts.md. No external packages."""
from functools import reduce
from itertools import combinations, permutations, product
from operator import xor


def rank(vectors):
    pivots = {}
    for x in vectors:
        while x:
            k = x.bit_length()
            if k in pivots:
                x ^= pivots[k]
            else:
                pivots[k] = x
                break
    return len(pivots)


def check_stars():
    checked = mixed = four = 0
    for p in product((1, 2, 3), repeat=4):
        # Two vertices with four parallel edges. Each has its own local copy.
        a, b = p, tuple(x << 2 for x in p)
        cols = [u ^ v for u, v in zip(a, b)]
        r = rank(cols)
        for q in product((1, 2, 3), repeat=4):
            if any(reduce(xor, (x for x, y in zip(p, q) if y & bit), 0)
                   for bit in (1, 2)):
                continue
            mixed += min(rank(p), rank(q)) > 1
            four += len(set(zip(p, q))) == 4
            for j in range(3):
                for marks in combinations(range(4), j):
                    if rank(p[i] for i in marks) != j or rank(q[i] for i in marks) != j:
                        continue
                    rest = [i for i in range(4) if i not in marks]
                    assert rank(cols[i] for i in rest) == r
                    chosen = next(c for c in combinations(rest, r)
                                  if rank(cols[i] for i in c) == r)
                    fixed = [a[i] for i in marks]
                    assert rank(fixed + [cols[i] for i in chosen]) == r+j
                    assert any(rank(fixed + [side[i] for i, side in zip(chosen, sides)]) == r+j
                               for sides in product((a, b), repeat=r))
                    checked += 1
    assert mixed and four
    print(f"{checked} markings, {mixed} stars with neither factor fixed, "
          f"{four} stars with all four products distinct")


def check_counts():
    # All secondary coefficient patterns on three primary stubs, two-bit labels.
    n = 3
    histogram_count = 20  # (3+4-1 choose 3)
    pi = list(permutations(range(n)))
    totals = []
    for c in product(range(2**n), repeat=n):
        works = 0
        for perm in pi:
            cols = [(1 << i) ^ c[perm[i]] for i in range(n)]
            works += 4**(n-rank(cols))
        assert works <= len(pi)*histogram_count
        totals.append(works)
    assert max(totals) == len(pi)*histogram_count
    print(f"{len(totals)} patterns, {len(pi)} pairings each, "
          f"largest mean {max(totals)//len(pi)}")


if __name__ == "__main__":
    check_stars()
    check_counts()
