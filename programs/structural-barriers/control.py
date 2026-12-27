"""Finite checks for BASELINE.md. Python standard library, no external data."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import isqrt
from random import Random


def pad(n):
    return 4 ** (((n - 1).bit_length() + 1) >> 1)


def partition(rows, r, b):
    """One alpha fiber. Return padded mask lengths and public row representatives."""
    answer = {}
    full = pad(r)
    budget = pad(b)

    def visit(group, universe, path, reps):
        size = len(universe)
        if size <= 4 * budget:
            classes = {}
            for x in group:
                mask = tuple(i in x for i in universe)
                classes.setdefault(mask, []).append(x)
            for mask, words in classes.items():
                answer[path + mask] = (words, reps + [words[0]])
            return
        k = isqrt(size * budget)
        assert k * k == size * budget and size % (4 * k) == 0
        left = set(universe) - {None}
        taken = []
        for x in group:
            if len(left & x) >= k:
                taken.append(x)
                left -= x
        assert len(taken) <= size // k
        slots = sorted(left) + [None] * (size - len(left))
        step = size // (4 * k)
        chunks = [slots[i:i + step] for i in range(0, size, step)]
        classes = {}
        for x in group:
            mask = tuple(bool(x.intersection(chunk)) for chunk in chunks)
            assert sum(mask) < k
            classes.setdefault(mask, []).append(x)
        for mask, words in classes.items():
            used = [i for i, hit in enumerate(mask) if hit]
            used += [i for i, hit in enumerate(mask) if not hit][:k - len(used)]
            visit(words, [j for i in used for j in chunks[i]], path + mask, reps + taken)

    if b >= r:
        return {tuple(i in x for i in range(r)): ([x], [x]) for x in rows}
    visit(rows, list(range(full)), (), [])
    return answer


def check(rows, r, b):
    classes = partition(rows, r, b)
    assert len({len(m) for m in classes}) == 1
    assert sorted(x for words, _ in classes.values() for x in map(sorted, words)) == sorted(map(sorted, rows))
    for mask, (words, reps) in classes.items():
        assert set(reps) <= set(rows)
        assert set().union(*words) <= set().union(*reps)
        assert len(mask)**2 <= 48**2 * r * b
        assert (len(mask) + b * (len(reps) - 1))**2 <= 48**2 * r * b


def chromatic(rows):
    """Each distinct row is a partial map on reader questions."""
    adj = [sum(1 << j for j, g in enumerate(rows)
               if any(k in g and g[k] != v for k, v in f.items())) for f in rows]
    colors = []
    order = sorted(range(len(rows)), key=lambda i: -adj[i].bit_count())

    def feasible(pos, cap):
        if pos == len(order):
            return True
        v = order[pos]
        for i, used in enumerate(colors):
            if not used & adj[v]:
                colors[i] |= 1 << v
                if feasible(pos + 1, cap):
                    return True
                colors[i] = used
        if len(colors) < cap:
            colors.append(1 << v)
            if feasible(pos + 1, cap):
                return True
            colors.pop()
        return False

    # Different answer patterns with the very same question set form a clique.
    lower = max(Counter(frozenset(row) for row in rows).values())
    for k in range(lower, len(rows) + 1):
        if feasible(0, k):
            return k
    raise AssertionError("no coloring")


def exact(t, h, b, easy):
    """Exhaust all supplier partitions. Color the combined observer graph exactly."""
    xs = list(product(range(h), repeat=t))
    ys = list(product(range(t), product(range(2**b), repeat=h)))
    best = 1000
    count = 0

    @cache
    def observer(fiber):
        choices = set()
        for u, table in ys:
            row = {}
            for x in fiber:
                for j in range(b):
                    key = (u, x[u], j)
                    value = table[0 if easy else x[u]] >> j & 1
                    assert row.setdefault(key, value) == value
            choices.add(frozenset(row.items()))
        return frozenset(choices)

    @cache
    def joint(rows):
        # The last reader cannot see the first message. Color ALL rows
        # together. Equal rows can share a color. A row contained in
        # another may use that row's color, even across first messages.
        maximal = [dict(s) for s in rows if not any(s < t for t in rows)]
        return chromatic(maximal)

    def visit(i, groups):
        nonlocal best, count
        if i == len(xs):
            count += 1
            p = (len(groups) - 1).bit_length()
            rows = frozenset().union(*(observer(tuple(g)) for g in groups))
            q = (joint(rows) - 1).bit_length()
            if not easy:
                # q >= b*h*2^(-p/t), using integer arithmetic.
                assert (q**t << p) >= (b * h)**t
            best = min(best, max(p, q))
            return
        for g in groups:
            g.append(xs[i])
            visit(i + 1, groups)
            g.pop()
        visit(i + 1, groups + [[xs[i]]])

    visit(0, [])
    assert all(joint(observer((x,))) == 2**b for x in xs)
    if easy:
        assert best == b
    return count, best


def renaming(t, h, b):
    """Both permutations preserve the legal domain and translate H into E."""
    tables = tuple(product(range(2**b), repeat=h))
    for i in range(h):
        perm = list(range(h))
        perm[0], perm[i] = perm[i], perm[0]
        transformed = {v: tuple(v[k] for k in perm) for v in tables}
        assert set(transformed.values()) == set(tables)
        for x in product(range(h), repeat=t):
            for u in range(t):
                if x[u] == i:
                    for v in tables:
                        assert v[i] == transformed[v][0]


def hint_price(t, h, d):
    """All reader hint maps. Each conflict needs two separate table entries."""
    xs = list(product(range(h), repeat=t))
    best = len(xs)
    for hints in product(product(range(d), repeat=h), repeat=t):
        # Partial maps agree exactly when the two words can share a supplier
        # message. The observer sees u and the hint and must select one index.
        rows = [{(u, hints[u][i]): i for u, i in enumerate(x)} for x in xs]
        best = min(best, chromatic(rows))
    assert best == ((h + d - 1) // d) ** t
    return best


if __name__ == "__main__":
    renaming(2, 3, 2)
    for d in range(1, 4):
        print("reader hint alphabet", d, "minimum supplier hints", hint_price(2, 3, d))
    # With four indices, the six possible pairs need five common answer
    # strings although each pair alone needs four. Reader cannot see the pair.
    assert chromatic([dict(zip(pair, bits)) for pair in combinations(range(4), 2)
                      for bits in product(range(2), repeat=2)]) == 5
    # All nonempty families of distinct masks on three tiles.
    masks = [frozenset(i for i in range(3) if v >> i & 1) for v in range(8)]
    for code in range(1, 256):
        rows = [x for i, x in enumerate(masks) if code >> i & 1]
        for b in (1, 2, 3, 4):
            check(rows, 3, b)
    rng = Random(27)
    samples = 0
    for r in (1, 5, 16, 17, 63, 64, 65, 129, 256, 257, 1024, 4097):
        for b in (1, 2, 4, 5, 17, r):
            for width in (1, isqrt(r), r):
                rows = list(dict.fromkeys(frozenset(rng.sample(range(r), rng.randrange(width + 1)))
                                          for _ in range(40)))
                check(rows, r, b)
                samples += 1
    print("families checked", 255 * 4, "seeded tests", samples)
    cases = {(2, 2, 1): (15, 2, 1), (3, 2, 1): (4140, 2, 1),
             (2, 2, 2): (15, 2, 2), (2, 3, 1): (21147, 2, 1)}
    for args, expected in cases.items():
        count, hard = exact(*args, False)
        easy_count, easy = exact(*args, True)
        print("t,h,b", args, "partitions", count, "optimal bits hard/easy", hard, easy)
        assert count == easy_count and (count, hard, easy) == expected
