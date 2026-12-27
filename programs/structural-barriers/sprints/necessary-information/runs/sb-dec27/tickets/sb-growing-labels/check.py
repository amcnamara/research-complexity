"""Finite checks of the universal task, intersection rules and small examples."""

from functools import cache
from itertools import combinations, product
from math import comb


def bits(m):
    while m:
        yield m & -m
        m &= m - 1


def height(sets):
    # Start with a family of supports, drop every set hit by a chosen point.
    @cache
    def visit(fam):
        if not fam:
            return 0
        union = 0
        for s in fam:
            union |= s
        return 1 + max(visit(tuple(s for s in fam if not (s & i))) for i in bits(union))

    return visit(tuple(sorted(set(sets) - {0})))


def build(left, right):
    if not left:
        return 0
    if not right:
        return 1
    common = left[0] & right[0]
    assert common
    l = common & -common
    dl = build([u for u in left if not (u & l)], right)
    dr = build(left, [u for u in right if not (u & l)])
    return (l, dl, dr)


def depth(d):
    return 0 if isinstance(d, int) else 1 + max(depth(d[1]), depth(d[2]))


def run(d, t):
    while not isinstance(d, int):
        d = d[2] if t & d[0] else d[1]
    return d


def test_trees():
    families = calls = forced = 0
    for mask in range(1 << 15):
        fam = [u for u in range(1, 16) if mask & (1 << (u-1))]
        if any(not (u & v) for u, v in combinations(fam, 2)):
            continue
        families += 1
        d = build(fam, fam)
        assert depth(d) <= 2*height(fam)
        for t in range(16):
            out = run(d, t)
            calls += 1
            for u in fam:
                if (u & t) in (0, u):
                    assert out == int(u & t == u)
                    forced += 1
    print(f"trees: {families} families, {calls} tests, {forced} forced checks")


def test_universal():
    # All assignments of two first messages on three suppliers, two-bit labels.
    labels = tuple(product(range(4), repeat=3))
    maps = tuple(product(range(2), repeat=3))
    images = []
    for h in labels:
        images.append({s: sum({1 << h[i] for i in range(3) if s >> i & 1})
                       for s in range(1, 8)})
    separates = {(u, v): any(
        (t & u == u and t & v == 0) or (t & v == v and t & u == 0)
        for t in range(16)) for u in range(1, 16) for v in range(1, 16)}
    comparisons = edges = cross = 0
    for first in maps:
        active = {s: {first[i] for i in range(3) if s >> i & 1} for s in range(1, 8)}
        for (a, i), (b, j) in combinations(product(set(first), range(len(labels))), 2):
            direct = image = 0
            for s in range(1, 8):
                if a in active[s] and b in active[s]:
                    u, v = images[i][s], images[j][s]
                    if separates[u, v]:
                        direct |= 1 << (s-1)
                    if not (u & v):
                        image |= 1 << (s-1)
            # Equal masks give equality on every subfamily of the seven supports.
            assert direct == image
            comparisons += 1
            edges += int(bool(image))
            cross += int(bool(image) and a != b)
    print(f"universal: {comparisons} vertex pairs, {edges} edges, {cross} across messages")


def exclusions():
    for k, rows, budgets in [(2, 2, (0, 1, 2)), (4, 1, (0, 1, 2)), (8, 1, (0, 1, 2))]:
        words = tuple(product(range(k), repeat=rows))
        masks = [sum(1 << i for i, x in enumerate(words) if x[u] != z)
                 for u in range(rows) for z in range(k)]
        assert height(masks) == rows + 1
        allowed = [((1 << k) - 1) ^ (1 << j) for j in range(k)]
        for subset in range(1 << k):
            common = (1 << k) - 1
            for j in range(k):
                if subset >> j & 1:
                    common &= allowed[j]
            assert common.bit_count() == k - subset.bit_count()
        for p in budgets:
            # Renaming first messages leaves all constraints unchanged.
            def partitions(prefix, used):
                if len(prefix) == len(words):
                    yield prefix
                    return
                for symbol in range(min(used + 1, 2**p)):
                    yield from partitions(prefix + (symbol,), max(used, symbol + 1))

            total = 0
            best = k+1
            for first in partitions((), 0):
                total += 1
                need = 0
                for a in set(first):
                    for u in range(rows):
                        positions = {x[u] for i, x in enumerate(words) if first[i] == a}
                        visible = [i for i in range(k) if positions - {i}]
                        vectors = {tuple(i == h for i in visible) for h in range(k+1)}
                        need = max(need, len(vectors))
                best = min(best, need)
            assert best == (k if 2**p >= len(words) else k+1)
            for x, u, h, z in product(words, range(rows), range(k+1), range(k)):
                if x[u] != z:
                    report = h if best > k or h < k else x[u]
                    assert 0 <= report < best and (report == z) == (h == z)
            print(f"exclusion: K={k}, rows={rows}, p={p}, partitions={total}, reports={best}")


def middle():
    for d in (2, 3):
        full = (1 << (2*d))-1
        masks = [s for s in range(1, full+1, 2) if s.bit_count() == d]
        n = len(masks)
        assert n == comb(2*d, d)//2
        outputs = set()
        for choices in product((0, 1), repeat=n):
            fam = [s if take else full ^ s for s, take in zip(masks, choices)]
            assert all(u & v for u, v in combinations(fam, 2))
            assert height(fam) <= d+1
            p = build(fam, fam)
            outputs.add(tuple(run(p, u) for u in masks))
        assert len(outputs) == 2**n
        print(f"free choices: {2*d} active labels, {n} tests, {len(outputs)} orientations")


def separators():
    # Incidences of three suppliers, two distinct observer domains, four labels.
    # For each selected question the recorded representative decodes the column.
    first = [(0, 1, 2), (0, 1, 3), (1, 2, 3)]
    groups = [(0, 1, 2), (1, 2, 3)]
    reps = [next(i for i, s in enumerate(first) if z in s) for z in range(4)]
    samples = 0
    for tests in product(range(0, 16, 3), repeat=4):
        for c in groups:
            ok = [h for h in product(range(4), repeat=3)
                  if all(len({(tests[z] >> h[i]) & 1 for i, s in enumerate(first) if z in s}) <= 1
                         for z in c)]
            for x, positions in enumerate(first):
                seen = set(positions) & set(c)
                records = []
                def signature(h):
                    return tuple((table >> h[j]) & 1 for j, table in records)
                for z in sorted(seen):
                    image = {}
                    for h in ok:
                        image.setdefault(signature(h), set()).add((tests[z] >> h[x]) & 1)
                    if any(len(v) > 1 for v in image.values()):
                        records.append((reps[z], tests[z]))
                assert len(records) <= 3
                code = {}
                for h in ok:
                    l = code.setdefault(signature(h), h[x])
                    for z in seen:
                        assert (tests[z] >> l) & 1 == (tests[z] >> h[x]) & 1
                        samples += 1
                assert len(code) <= 4
    print(f"separating columns: {samples} required answers")


if __name__ == "__main__":
    test_trees()
    test_universal()
    exclusions()
    middle()
    separators()
