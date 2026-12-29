"""Count partial values and all correction groups on small grids."""
from itertools import permutations, product
from math import comb, prod


def bits(n):
    return product((0, 1), repeat=n)


def rows(d, b):
    # Nonzero letters are binary vectors 1,...,b.
    return [(r, tuple((i & x).bit_count() % 2 for i in range(1, b+1)))
            for r in range(d) for x in range(1 << b.bit_length())]


def partitions(d, b):
    words = list(product(range(b), repeat=d))
    table = rows(d, b)
    groups = {}
    for i, x in enumerate(words):
        for j, y in enumerate(words[i+1:], i+1):
            r = next(r for r in range(d) if x[r] != y[r])
            for s, t in bits(2):
                g = (r, x[r], y[r], s, t)
                groups.setdefault(g, []).append((2*i+s, 2*j+t))
    assert len(groups) == 2*d*b*(b-1)
    assert sum(map(len, groups.values())) == 4*comb(len(words), 2)
    for (r, a, h, s, t), pairs in groups.items():
        outside = [(q, w) for q, w in table if q == r and w[a] != s and w[h] != t]
        assert 4*d*len(outside) == len(table)
        partials = set(z for p in pairs for z in p)
        assert len(partials) <= 2*b**(d-1)
        for q, w in outside:
            assert all(w[words[z//2][q]] != z % 2 for z in partials)
    return table, words, groups


def corrections(part, groups):
    return [sum(part[i]*part[j] for i, j in g) % 2 for g in groups.values()]


def grids():
    total = assignments = 0
    for d, b in ((2, 2), (2, 3), (3, 2), (3, 4), (4, 4)):
        _, words, groups = partitions(d, b)
        total += 4*comb(len(words), 2)
        if len(words) > 9:
            continue
        for part in bits(2*len(words)):
            c = sum(corrections(part, groups))
            n = sum(part)
            expected = sum(i*j for i, j in zip(part[::2], part[1::2]))
            assert comb(n, 2) % 2 == (n // 2) % 2
            assert (n+2*c) // 2 % 2 == expected % 2
            assignments += 1
    print("assigned cross terms, all partial vectors", total, assignments)


def conditional():
    # Positive extension on an arbitrary local chain of weight t. Also check
    # the count inferred from local labels with no assumption on the order.
    cases = 0
    for n in range(1, 10):
        for x in bits(n):
            for outside in range(7):
                used = sum(x) + outside
                assert all((used - x[i] >= used) == (not x[i]) for i in range(n))
                for g in (0, 1):
                    for wrong in (0, 1):
                        outs = [sum(x) > t or
                                (sum(x) >= t and (g if sum(x) == t else wrong))
                                for t in range(n+1)]
                        assert sum(outs)+sum(x) == 2*sum(x)+g
                        assert sum(outs)+outside+n+6-used == n+6+g
                        cases += 1
    print("local list completions", cases)


def moved():
    table, words, groups = partitions(2, 2)
    masks = {g: [not (r == g[0] and w[g[1]] != g[3] and w[g[2]] != g[4])
                 for r, w in table] for g in groups}
    count = 0
    # Every ordering of the first three pairs, with a fourth pair fixed.
    # All products overlap. A literal may be reversed.
    lits = [[(0, 1), (1, 1), (2, 0)], [(2, 0)], [(3, 0), (1, 1)], [(0, 0), (3, 1)]]
    for order in permutations(range(6)):
        pos = [(i, j) for i, j in zip(order[::2], order[1::2])] + [(6, 7)]
        split = [[] for _ in range(8)]
        for i, term in enumerate(lits):
            for j, sign in term:
                p = pos[j][sign]
                r, w = table[p]
                split[2*i+w[words[i][r]]].append(p)
        for g, pairs in groups.items():
            for t, u in pairs:
                assert all(masks[g][p] for p in split[t]+split[u])
        for x in bits(4):
            z = [0]*8
            for j, b in enumerate(x):
                z[pos[j][b]] = 1
            expected = sum(all(x[j] == s for j, s in term) for term in lits) % 2
            part = [prod(z[p] for p in group) for group in split]
            c = corrections(part, groups)
            p = sum(part) + 2*sum(c)
            assert (p // 2) % 2 == expected
            sparse = wide = sum(part)
            for corr, (g, pairs) in zip(c, groups.items()):
                local = sum(z[i] for i, keep in enumerate(masks[g]) if keep)
                remote = sum(z)-local
                assert remote == 4-local
                sparse += 2*(2*sum(part[j] for j in set(k for ij in pairs for k in ij))+corr)
                wide += 2*(local+corr+remote+8-4)
            assert sparse // 2 % 2 == expected
            assert wide == p + 2*8*len(groups)
            count += 1
    print("moving-rail carry calculations", count)


def deleted():
    # Per-word masking that omits a mixed correction cannot stand alone.
    _, words, groups = partitions(2, 2)
    for group in groups.values():
        i, j = group[0]
        part = [int(x in (i, j)) for x in range(2*len(words))]
        assert sum(part)//2 == 1 and sum(corrections(part, groups)) == 1
        assert not any(i and j for i, j in zip(part[::2], part[1::2]))
    print("essential correction groups", len(groups))


if __name__ == "__main__":
    grids()
    conditional()
    moved()
    deleted()
