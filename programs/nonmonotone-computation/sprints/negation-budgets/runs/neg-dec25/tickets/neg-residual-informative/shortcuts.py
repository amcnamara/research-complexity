"""Check the forced shortcut example and the reveal counts on small boards."""
from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import comb, factorial


def actual_data(x, n, a):
    special = frozenset(range(1, n//2+1))
    if (0, 0) not in x and not any((0, j) in x for j in special):
        return frozenset()
    y = set(x).union((i, i) for i in range(n))
    for i in range(a):
        r, c = a+i, 2*a+i
        enabled = any((i, j) in x for j in (special if not i else range(n)) if j != i)
        if not enabled:
            y.difference_update((r, j) for j in range(n))
        if (i, i) in x:
            y.add((r, c))
    assert len(y - x) <= n
    return y


def truth():
    n = 3
    table = [actual_data({divmod(i, n) for i in range(n*n) if x >> i & 1}, n, 1)
             for x in range(1 << (n*n))]
    for x, y in enumerate(table):
        assert all(y <= table[x | (1 << i)] for i in range(n*n))
    return len(table)


def forced(y, n):
    # In the claimed cases, propagation of singleton rows and columns
    # determines every pair. The two orientations are checked separately.
    rows = set(range(n))
    cols = set(rows)
    out = set()
    while rows:
        only = set()
        for i in rows:
            js = [j for j in cols if (i, j) in y]
            assert js
            if len(js) == 1:
                only.add((i, js[0]))
        for j in cols:
            ii = [i for i in rows if (i, j) in y]
            assert ii
            if len(ii) == 1:
                only.add((ii[0], j))
        assert only
        i, j = min(only)
        out.add((i, j))
        rows.remove(i)
        cols.remove(j)
    return out


def cyclic(n, a, j, g):
    # Enumerate one remaining cycle with 0 among the fixed points.
    # Pin its first marked r to remove rotational multiplicity.
    hist = Counter()
    for others in combinations(range(1, a), j-1):
        fixed = frozenset((0, *others))
        rr = {a+i for i in fixed}
        cc = {2*a+i for i in fixed}
        mark = rr | cc
        for tail in permutations(set(range(n)) - fixed - {a}):
            cycle = (a, *tail)
            ix = [i for i, v in enumerate(cycle) if v in mark]
            if any(cycle[i] not in rr for i in ix[::2]):
                continue
            gaps = [cycle[left+1:right] for left, right in zip(ix[::2], ix[1::2])]
            if not all(gaps) or sum(map(len, gaps)) != g:
                continue
            between = frozenset(v for gap in gaps for v in gap)
            x = set(zip(cycle, cycle[1:]+cycle[:1])) | {(i, i) for i in fixed}
            witness = forced(actual_data(x, n, a), n)
            added = {(a+i, 2*a+i) for i in fixed} | {(v, v) for v in between}
            assert witness - x == added
            hist[fixed, between] += 1
    assert len(hist) == comb(a-1, j-1)*comb(n-3*j, g)
    assert len(set(hist.values())) == 1
    expected = (comb(a-1, j-1)*factorial(j)*factorial(j-1)*factorial(n-3*j)
                * comb(g-1, j-1)*comb(n-3*j-g+j-1, j-1))
    assert sum(hist.values()) == expected
    return len(hist), expected


def conditional():
    # Three real positions selected from the pool. Reveal the first,
    # the permutation of its index set, and one complementary pair.
    n = 6
    pool = [(0, 0), (0, 1), (1, 2), (2, 2), (3, 4), (4, 5)]
    legal = [(ii, jj) for ii, jj in (tuple(zip(*d)) for d in permutations(pool, 3))
             if len(set(ii)) == len(set(jj)) == 3]
    groups = defaultdict(Counter)
    for rows, cols in legal:
        for order in permutations(range(3)):
            for targets in permutations(set(range(n))-set(cols)):
                leftover = sorted(set(range(n))-set(rows))
                for shown in zip(leftover, targets):
                    reveal = (rows[0], cols[0], order, shown)
                    groups[reveal][rows[1:], cols[1:]] += 1
    for (i, j, order, (u, v)), freq in groups.items():
        possible = {(rows[1:], cols[1:]) for rows, cols in legal
                    if rows[0] == i and cols[0] == j and u not in rows and v not in cols}
        assert possible == set(freq)
        assert set(freq.values()) == {factorial(2)}
    return len(groups), sum(sum(f.values()) for f in groups.values())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    print("monotone boards", truth())
    print("fixed and gap sets, cycles", cyclic(9, 3, 2, 2), cyclic(10, 3, 2, 3))
    print("reveal classes, tuples", conditional())
