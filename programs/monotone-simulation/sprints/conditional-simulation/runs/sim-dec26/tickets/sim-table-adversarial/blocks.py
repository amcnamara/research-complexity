"""Small exhaustive checks for (14)-(20). Inputs are finite set systems."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product

counts = Counter()


def parts(word):
    return frozenset(i for i in range(word.bit_length()) if word >> i & 1)


def check_hash():
    for m in range(1, 7):
        labels = tuple(range(m))
        # Base three labels distinguish any vector of total at most two.
        for assignment in product(range(3), repeat=m):
            for word in range(1 << m):
                x = parts(word)
                for gap in range(min(len(x), 2)+1):
                    families = defaultdict(list)
                    for missing in combinations(x, gap):
                        z = x.difference(missing)
                        families[sum(3**assignment[j] for j in z)].append(z)
                    for zs in families.values():
                        profiles = {tuple(sum(assignment[j] == b for j in x-z)
                                          for b in range(3)) for z in zs}
                        assert len(profiles) == 1
                        prof = profiles.pop()
                        for i in labels:
                            if not prof[assignment[i]]:
                                assert any(i in z for z in zs) == (i in x)
                                assert any(i not in z for z in zs) == (i not in x)
                        counts["profiles"] += 1
                        counts["nonunique"] += len(zs) > 1


def check_relevant():
    universe = list(map(parts, range(8)))
    for mask in range(1 << 8):
        family = [universe[j] for j in parts(mask)]
        for x, e in product(universe, repeat=2):
            active = [s for s in family if s-e <= x]
            keep = e.intersection(set().union(*active))
            assert keep-x == set().union(*(s-x for s in active))
            restricted = (x-e) | (x & keep)
            assert restricted <= x
            assert all(s <= restricted for s in family if s <= x)
            counts["relevant"] += 1


def cap(f, group, bound):
    # Exhaust the colorings, with cleared subsets shared within a coloring.
    if not group:
        return f
    if not bound:
        return lambda p, n: bool(p & group) or f(p-group, n | group)
    colors = [[frozenset(i for i, c in zip(sorted(group), word) if c == j)
               for j in range(bound)]
              for word in product(range(bound), repeat=len(group))]

    @cache
    def evaluate(pos, neg):
        def single(classes):
            @cache
            def rec(cleared, j):
                p = pos-cleared
                if len(p & group) > j:
                    return True
                if j == 0:
                    return f(p-group, neg | group)
                n = set((neg-group) | cleared)
                for color in classes:
                    for i in color-cleared:
                        if (color & p)-{i} or rec(cleared | color, j-1):
                            n.add(i)
                return f(p, frozenset(n))
            return rec(frozenset(), bound)
        return all(single(c) for c in colors)
    return evaluate


def check_caps():
    allbits = parts(7)
    subsets = list(map(parts, range(8)))

    def dual(f):
        return lambda p, n: not f(allbits-p, allbits-n)

    for word in range(1 << 8):
        true = [subsets[j] for j in parts(word)]
        if any(x <= y and y not in true for x in true for y in subsets):
            continue

        def signed(p, n):
            return any(x <= p and allbits-x <= n for x in true)

        for a in subsets:
            b = allbits-a
            for u, v in product(range(len(a)+1), range(len(b)+1)):
                new = dual(cap(dual(cap(signed, b, v)), a, u))
                for p in subsets:
                    expect = len(a-p) <= u and (p in true or len(p & b) > v)
                    for n in subsets:
                        assert new(p, n) == expect
                        counts["two_caps"] += 1


check_caps()
check_hash()
check_relevant()
print(dict(counts))
