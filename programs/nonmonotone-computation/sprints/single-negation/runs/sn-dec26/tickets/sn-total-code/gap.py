"""Finite checks for (10) and (11), using direct truth tables only."""

from itertools import combinations, permutations, product

from checks import dual, tables, value, words


def mask(items):
    return sum(1 << i for i in items)


def fixed(size, count):
    return [mask(c) for c in combinations(range(size), count)]


def assignment():
    count = dropped = pairs = witnesses = 0
    for n in range(1, 4):
        m = (1 << n)-1
        positive = set(tables(n))
        # Try all short words including those with both private labels present.
        left, right = [], []
        for size in range(n+1):
            for s in fixed(3*n, size):
                e, p, q = s & m, (s >> n) & m, s >> (2*n)
                if e | p == m:
                    assert p == m ^ e and not q
                    left.append((s, e, p))
                if e | q == m:
                    assert q == m ^ e and not p
                    right.append((s, e, q))
        assert len(left) == len(right) == 1 << n
        for a, b, g in product(positive, repeat=3):
            if a & ~b:
                continue
            f = a | (b & ~g)
            da, db, dg = dual(n, a), dual(n, b), dual(n, g)
            us = [s for s, e, p in left
                  if value(a, e) or (value(b, e) and value(dg, p))]
            vs = [s for s, e, q in right
                  if value(da, e) and (value(db, e) or value(g, q))]
            for x in words(n):
                px = x | (m << n)
                qx = (m ^ x) | (m << (2*n))
                yes = any(not s & ~px for s in us)
                no = any(not t & ~qx for t in vs)
                assert yes if value(f, x) else no
                if f in positive:
                    assert yes != no
                witnesses += 1
            pairs += len(us)*len(vs)
            assert all(s & t for s in us for t in vs) == (f in positive)
            if f in positive:
                count += 1
            else:
                dropped += 1
    print("assignment: increasing", count, "falling", dropped, "opposite pairs", pairs,
          "coverage points", witnesses)


def boards():
    supports = crosses = graphs = joint = 0
    for n in range(1, 4):
        # Complete host. The smaller hosts are restrictions on the edge bits.
        e = n*n
        full = (1 << e)-1
        matchings = {mask(i*n+j for i, j in enumerate(p)) for p in permutations(range(n))}
        ends = [(1 << i) | (1 << (n+j)) for i in range(n) for j in range(n)]
        short_left = {s for s in fixed(e, n)
                      if all(any((s >> j) & 1 and edge & (1 << v)
                                 for j, edge in enumerate(ends))
                             for v in range(2*n))}
        assert short_left == matchings
        shared = set()
        for selected in fixed(2*n, n-1):
            # At the minimum size one token per edge is mandatory. Enumerate
            # every split of those tokens between the two banks.
            for present_label in words(e):
                dummy = full ^ present_label
                if any((dummy >> j) & 1 and not edge & selected
                       for j, edge in enumerate(ends)):
                    continue
                assert all(s & present_label for s in short_left)
                supports += 1
                crosses += len(short_left)
                shared.add(present_label)
        truth = []
        for x in words(e):
            yes = any(not s & ~x for s in short_left)
            no = any(not t & x for t in shared)
            assert yes != no
            truth.append((yes, no))
            graphs += 1
        for (a, b), (c, d) in product(truth, repeat=2):
            assert (a or c) != (b and d)
            joint += 1
    print("boards: right supports", supports, "opposite pairs", crosses,
          "graphs", graphs, "two-board inputs", joint)


if __name__ == "__main__":
    assignment()
    boards()
