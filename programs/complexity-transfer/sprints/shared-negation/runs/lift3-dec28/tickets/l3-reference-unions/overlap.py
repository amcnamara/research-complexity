"""Finite checks of mixed proof supports and of positive interval gates."""
from functools import lru_cache
from itertools import combinations, product
from math import ceil


def sub(seq, lo, hi):
    for k in range(lo, hi+1):
        yield from map(frozenset, combinations(seq, k))


def mixed(n):
    # Sites have three ports (none, left, right). Each matched edge consumes
    # the corresponding right and left. No other word of weight n is positive.
    data = frozenset(range(3*n))
    vs = frozenset(range(n))
    match = {frozenset(3*i + s for i, s in enumerate(row))
             for row in product(range(3), repeat=n)
             if all((row[i] == 2) == (row[(i+1) % n] == 1) for i in vs)}

    @lru_cache(None)
    def safe(pos, neg):
        assert not pos & neg and len(pos) <= n
        extend = data - pos - neg
        missing = n - len(pos)
        assert len(extend) >= missing
        return all(pos | frozenset(t) in match for t in combinations(extend, missing))

    checks = same = 0
    sizes = set()
    for x, y in product(match, repeat=2):
        for a in sub(x, ceil(n/3), (2*n)//3):
            for c in sub(y, len(a), len(a)):
                for common in sub(a & c, 0, min(1, len(a & c))):
                    d = (y - c) | common
                    for neg in sub(data - x - y, 0, 1):
                        checks += 1
                        z = a | d
                        if not safe(z, neg):
                            continue
                        same += 1
                        sizes.add(len(z))
                        left = {p//3 for p in a}
                        assert left == {p//3 for p in c}
                        assert z in match
                        for i in vs:
                            if (i in left) != ((i+1) % n in left):
                                assert (3*i+2 in x) == (3*i+2 in y)
    assert sizes == {n}
    # A large list of negative requirements can force all positive positions
    # on the slice without ever explicitly requesting one of them.
    assert all(safe(frozenset(), data-x) for x in match)
    print("matching rows", len(match), "ordered mixed checks", checks, "safe", same)


def band(n):
    # Cycle with four raw tuple permissions per site (bits left and right)
    # and one freely chosen exterior port. All mandatory pins already hold.
    m = 4*n+1
    count = 1 << m
    top = (1 << count)-1
    wires = [(top // ((1 << (2 << i))-1)) * (((1 << (1 << i))-1) << (1 << i))
             for i in range(m)]
    cost = 0

    def combine(seq, meet):
        nonlocal cost
        it = iter(seq)
        value = next(it, top if meet else 0)
        for b in it:
            value = value & b if meet else value | b
            cost += 1
        return value

    def both(seq):
        return combine(seq, True)

    def either(seq):
        return combine(seq, False)

    def sort(a):
        # Bitonic comparators. All other operations arrange wires.
        size = 1 << (len(a)-1).bit_length()
        t = list(a) + [0]*(size-len(a))
        d = 2
        while d <= size:
            gap = d//2
            while gap:
                for i in range(size):
                    j = i ^ gap
                    if j > i:
                        pair = t[i], t[j]
                        z = either(pair), both(pair)
                        t[i], t[j] = z[::-1] if i & d else z
                gap //= 2
            d *= 2
        return t[:len(a)]

    def threshold(sorted_seq, k):
        if k <= 0:
            return top
        return sorted_seq[k-1] if k <= len(sorted_seq) else 0

    def exact(sorted_seq, k):
        return threshold(sorted_seq, k) & ~threshold(sorted_seq, k+1)

    raw = sort(wires)
    assert sum(z.bit_count() for z in raw) == count*m//2
    body = {frozenset((i+j) % n for j in range(s))
            for s in range(1, n+1) for i in range(n)}
    vs = frozenset(range(n))
    for q in (3, 4):
        # q=3 keeps only zero and the two unit entries. q=4 keeps all.
        for odd in (False, True):
            cost = 0
            active = [[wires[4*i+j] for j in range(q)] for i in range(n)]
            reserved = [wires[-1]] + [wires[4*i+j] for i in vs for j in range(q, 4)]
            ordered = [sort(x) for x in active]
            second = [x[1] for x in ordered]
            exterior = sort(reserved)
            base = reserved + [x for row in ordered for j, x in enumerate(row) if j != 1]
            # Disjoint sets of equal size share one test of the maximum.
            def min_exterior(t):
                families = []
                for s in sorted(body, key=lambda c: tuple(sorted(c))):
                    if len(s) != t:
                        continue
                    for family in families:
                        if all(s.isdisjoint(z) for z in family):
                            family.append(s)
                            break
                    else:
                        families.append([s])
                cuts = []
                for fam in families:
                    rest = vs.difference(*fam)
                    out = base + [second[i] for i in rest]
                    local = [sort([second[i] for i in s]) for s in fam]
                    for level in zip(*local):
                        out.extend(sort(level)[1:])
                    assert len(out) == m-t
                    cuts.append(sort(out))
                ans = [both(level) for level in zip(*cuts)]
                return ans

            pooled = {t: min_exterior(t) for t in range(1, n+1)}
            network = cost
            excluded = {s: sort(base + [second[i] for i in vs-s]) for s in body}
            for t in range(1, n+1):
                for k in range(m+1):
                    assert threshold(pooled[t], k) == both(threshold(excluded[s], k)
                                                          for s in body if len(s) == t)
            cost = network
            opts = [[] for _ in range(4)]
            for t in sub(range(q), 1, q):
                if len(t) == 1 or (odd and len(t) % 2):
                    v = 0
                    for j in t:
                        v ^= j
                    opts[v].append(t)
            use = [[either(both(row[j] for j in t) for t in sets) for sets in opts]
                   for row in active]

            def tuple_index(x, i):
                return ((x >> ((i-1) % n)) & 1) + 2*((x >> i) & 1)

            def local(s):
                nbr = s | {(i-1) % n for i in s} | {(i+1) % n for i in s}
                return either(both(use[i][tuple_index(x, i)] for i in nbr)
                              for x in range(1 << n))
            local_tests = {s: local(s) for s in body}
            # Independent affine closure per allowed 4-bit list. Over two
            # coordinates three distinct elements already span everything.
            truth = [[0]*4 for _ in vs]
            for i in vs:
                for j in range(4):
                    if j < q:
                        truth[i][j] = wires[4*i+j]
                    if odd:
                        truth[i][j] |= threshold(ordered[i], 3)
            expected = 0
            for x in range(1 << n):
                col = top
                for i in vs:
                    col &= truth[i][tuple_index(x, i)]
                expected |= col
            assert local_tests[vs] == expected
            total = hits = escapes = 0
            for w in range(1, n+1):
                t = min(n, 2*w)
                block = [s for s in body if len(s) == t]
                glue = both(z for s, z in local_tests.items() if len(s) <= max(1, t-1))
                bad = either(both(second[i] for i in s) for s in block)
                assert (glue & ~bad) == (expected & ~bad)
                local_budget = min(n, w+1)
                sparse_glue = both(z for s, z in local_tests.items()
                                   if len(s) <= local_budget)
                guaranteed = top
                for s in block:
                    bits = sort([second[i] for i in s])
                    guaranteed &= ~threshold(bits, t-w+1)
                for a in range(n, m-w+2):
                    window = threshold(raw, a) & ~threshold(raw, a+w)
                    local_cut = threshold(pooled[t], a+w-t)
                    out = both((glue, local_cut))
                    assert not (out ^ expected) & window & local_cut
                    assert not expected & window & guaranteed & ~out
                    # h=2 extra relevant permissions at the bottom.
                    outside = threshold(exterior, a-n-2)
                    other = both((sparse_glue, outside))
                    assert not (other ^ expected) & window & outside
                    total += window.bit_count()
                    hits += (out & window).bit_count()
                    escapes += (out & window & ~outside).bit_count()
            for k in range(m+1):
                assert exact(raw, k).bit_count() > 0
            print("local ports", q, "odd", odd, "word-windows", total, "guarded", hits,
                  "beyond h=2", escapes, "test gates", cost)


if __name__ == "__main__":
    mixed(5)
    band(4)
