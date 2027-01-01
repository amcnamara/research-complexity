"""Finite checks for the local count in basis.md. Python 3, no packages."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product, islice
from math import comb, factorial


def partitions(items, s):
    """Unordered groups. First member of each group has positive sign."""
    if not items:
        yield ()
        return
    root, *tail = items
    for rest in combinations(tail, 2*s-1):
        unused = [i for i in tail if i not in rest]
        for plus in combinations(rest, s-1):
            group = ((root,) + plus, tuple(i for i in rest if i not in plus))
            for remaining in partitions(unused, s):
                yield (group,) + remaining


def orientations(groups):
    """The shared list consists of balanced rank-one sign matrices."""
    for v in product((-1, 1), repeat=len(groups)-1):
        z = [0] * sum(len(p) + len(q) for p, q in groups)
        for (p, q), t in zip(groups, (1,) + v):
            for i in p:
                z[i] = t
            for j in q:
                z[j] = -t
        yield tuple(z)


def count(states):
    if not states:
        return 0
    return len({tuple(z[0]*v for v in z) for z in zip(*states)})


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i in range(len(v)):
            if v[i] == 0:
                continue
            if i not in pivots:
                pivots[i] = [x/v[i] for x in v]
                break
            v = [x - v[i]*y for x, y in zip(v, pivots[i])]
    return len(pivots)


def test(m, s, limit=None):
    n = 2*m*s
    d = comb(n-1, n//2-1)
    p = Fraction(factorial(m)*(m-1)**m, (4*d)**m)
    lists, resolved, total = set(), {}, 0
    for groups in islice(partitions(range(n), s), limit):
        eligible = tuple(orientations(groups))
        lists.update(eligible)
        for z in eligible:
            # Three times E. Common opposite entry is -2.
            edge = {(i, j): 3*z[i]*z[j]+1 for i, j in combinations(range(n), 2)}
            for pos, neg in groups:
                for i, j in product(pos, neg):
                    for k in range(n):
                        if k not in (i, j):
                            assert sum(edge[a] for a in combinations(sorted((i, j, k)), 2)) == 0
        reps = [g[0][0] for g in groups]
        assert rank([[1] + [z[i]*z[j] for i, j in combinations(reps, 2)]
                     for z in eligible]) == 1+comb(m, 2)
        live = {(): 1}
        for _ in range(m):
            new = defaultdict(int)
            for state, ways in live.items():
                r = count(state)
                if r == m:
                    new[state] += d*ways
                else:
                    good = 0
                    for z in eligible:
                        next_state = tuple(sorted(state + (z,)))
                        if count(next_state) > r:
                            new[next_state] += ways
                            good += 1
                    assert good >= comb(m, 2)-comb(r, 2)
            live = new
        for state in live:
            assert count(state) == m
            assert resolved.setdefault(state, groups) == groups
        assert Fraction(sum(live.values()), d**m) >= p
        total += 1
    if limit is None:
        assert d == len(lists)
        assert total == factorial(n)//((2*factorial(s)**2)**m * factorial(m))
    else:
        assert len(lists) <= d and total == limit
    print(f"m={m}, s={s}, partitions={total}, columns={d}, resolved sets={len(resolved)}")


def sparse():
    # Different nonzero blocks become visible on different directions.
    for m in range(3, 7):
        sparse_rows = []
        for i, j in combinations(range(m), 2):
            sparse_rows.append(tuple(tuple((1 if x % 2 == 0 else -1) *
                                            (1 if y % 2 == 0 else -1)
                                            if {x//2, y//2} == {i, j} else 0
                                            for y in range(2*m)) for x in range(2*m)))
        for used in range(1 << len(sparse_rows)):
            seen = {u for k, pair in enumerate(combinations(range(m), 2))
                    if (used >> k) & 1 for u in pair}
            if m <= 5:
                rows = [tuple(v for k, z in enumerate(sparse_rows) if (used >> k) & 1
                              for v in z[t]) for t in range(2*m)]
                assert len({min(r, tuple(-x for x in r)) for r in rows if any(r)}) == len(seen)
            r = len(seen)
            assert comb(m, 2) - used.bit_count() >= comb(m, 2) - comb(r, 2)
    print("sparse supports through six groups and signed row checks through five passed")


if __name__ == "__main__":
    test(3, 1)
    test(4, 1)
    test(3, 2, 1024)
    sparse()
