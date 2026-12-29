"""Finite checks of the difference graph and the two-cover parity test."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

W = 2
G = (-1, 0)


def parts(items, links):
    blocks = [{a} for a in items]
    for x, y in links:
        a, b = (next(c for c in blocks if k in c) for k in (x, y))
        if a != b:
            blocks.remove(b)
            a.update(b)
    return [frozenset(b) for b in blocks]


def score(cc):
    return sum(max(0, len(c) - W) for c in cc)


def partition_test():
    def partitions(n):
        if n == 1:
            yield (0,)
        else:
            for a in partitions(n - 1):
                for i in range(max(a) + 2):
                    yield a + (i,)
    count = 0
    for assignment in partitions(7):
        links = [(i, j) for i, j in combinations(range(7), 2) if assignment[i] == assignment[j]]
        cc = parts(range(7), links)
        j = score(cc)
        assert j == sum(sum(k < i for k in c) >= W for c in cc for i in c)
        for x, y in combinations(range(7), 2):
            gain = score(parts(range(7), links + [(x, y)])) - j
            a, b = (next(c for c in cc if i in c) for i in (x, y))
            if a == b:
                assert gain == 0
            if a != b and min(len(a), len(b)) >= W:
                assert gain == W
            count += 1
    print("artificial joins:", count)


@lru_cache(None)
def affine(q):
    spaces = {frozenset([0])}
    for y in range(1, 1 << q):
        spaces |= {s | {a ^ y for a in s} for s in spaces}
    return sorted({frozenset(a ^ y for a in s) for s in spaces for y in range(1 << q)},
                  key=lambda a: (len(a), sorted(a)))


def local(q, r):
    return [frozenset((x % (1 << q), x >> q) for x in s) for s in affine(q + r)]


def matched(a):
    return all({x for _, x in a[e - 1]} == {y for y, _ in a[e]} for e in range(len(a)))


def graph(a, widths):
    n = len(a)
    domains = [{x for x, _ in s} for s in a]
    dirs = [{u ^ v for u, v in product(d, repeat=2)} for d in domains]
    active = {(i, u) for i, ds in enumerate(dirs) for u in ds if u}
    nodes = {(i, u) for i, q in enumerate(widths) for u in range(1, 1 << q)} | {G}
    links = set()
    for i, s in enumerate(a):
        for (x, y), (xx, yy) in combinations(s, 2):
            left = (i, x ^ xx) if x != xx else G
            right = ((i + 1) % n, y ^ yy) if y != yy else G
            links.add((left, right))
    cc = parts(nodes, links)
    return domains, active, cc, {x: c for c in cc for x in c}


def relative(a, d):
    return all(len(p) * 2 >= len(d[i]) * len(d[(i + 1) % len(a)]) for i, p in enumerate(a))


def feasible(a, d):
    return any(all((x[i], x[(i + 1) % len(x)]) in a[i] for i in range(len(a)))
               for x in product(*d))


def odd_classes(a, d, active, cc):
    b = list(map(min, d))
    failed = []
    for c in cc:
        if G in c or not active.intersection(c):
            continue
        total = 0
        for i, l in enumerate(a):
            k = (i + 1) % len(a)
            p = {int((i, u ^ b[i]) in c) ^ int((k, v ^ b[k]) in c) for u, v in l}
            assert len(p) == 1
            total ^= p.pop()
        if total:
            failed.append(c)
    return failed


def test_binary_blocks():
    # First two blocks have two coordinates each. Last has one.
    widths = (2, 2, 1)
    counts = Counter()
    for a in product(*(local(q, widths[(i + 1) % len(widths)]) for i, q in enumerate(widths))):
        if not matched(a):
            continue
        d, active, cc, where = graph(a, widths)
        if not relative(a, d):
            counts["larger codimension"] += 1
            continue
        ok = feasible(a, d)
        odd = odd_classes(a, d, active, cc)
        assert ok == (not odd)
        # Count only resolved nontrial labels in large site components.
        for b in product(range(4), range(4), range(2)):
            present = [(e, z) for e, l in enumerate(d) for z in l if z != b[e]]
            site = parts(range(3), [((e - 1) % 3, e) for e, _ in present])
            big = {v: c for c in site if len(c) >= W for v in c}
            resolved = {(e, z) for e, z in present if e in big and b[e] in d[e]
                        and (len(where[e, z ^ b[e]]) >= W or G in where[e, z ^ b[e]])}
            for x in set(big.values()):
                actual = sum(e in x and (e, z) not in resolved for e, z in present)
                lhs = sum(e in x for e, _ in present) + sum(e not in x for e, _ in resolved)
                assert lhs == len(resolved) + actual
                counts["outside counts"] += 1
        counts["feasible" if ok else "odd"] += 1
    assert min(counts[k] for k in ("feasible", "odd", "larger codimension")) > 0
    print("matched triangles:", dict(counts))


def two_covers(a, d, refs, cc, where):
    # Enumerate all covers by endpoints of one edge, so union size is at most four.
    n = len(a)
    choices = [frozenset()] + [frozenset(((e - 1) % n, e)) for e in range(n)]
    large = [c for c in cc if len(c) >= W]
    base = score(cc)

    def accepts(c):
        def signs(e, x):
            for b in refs[e]:
                if x == b:
                    yield 0
                    continue
                y = where[e, x ^ b]
                if y == c:
                    yield 1
                elif G in y or base + min(W, len(y)) >= (base // W + 1) * W:
                    yield 0

        @lru_cache(None)
        def possibilities(part):
            result = set()
            for points in product(*(a[v] for v in part)):
                chosen = dict(zip(part, points))
                signs_here = {0}
                for v, (x, y) in chosen.items():
                    u, w = (v - 1) % n, (v + 1) % n
                    if u in part and chosen[u][1] != x:
                        signs_here = set()
                        break
                    for outside, e, t in ((u, v, x), (w, w, y)):
                        if outside not in part:
                            signs_here = {p ^ q for p in signs_here for q in signs(e, t)}
                result |= signs_here
            return result

        def even(selected):
            edges = [((i - 1) % n, i) for i in range(n)
                     if i in selected and (i - 1) % n in selected]
            vals = {0}
            for part in parts(range(n), edges):
                vals = {p ^ q for p in vals for q in possibilities(part)}
            return 0 in vals

        return all(any(even(s | t) for t in choices) for s in choices)

    return all(G in c or accepts(c) for c in large)


def test_covers():
    # Vary the first block dimension, with one unknown origin and one disagreement.
    widths = (2, 1, 1, 1, 1)
    fields = ({0, 1}, {0, 2}, {1, 2}, {0, 1, 2, 3})
    tested = 0
    for field, p in product(fields, product((0, 1), repeat=5)):
        d = [field] + [{0, 1} for _ in range(4)]
        def bit(e, z):
            return int(z == max(field)) if e == 0 and len(field) == 2 else (z & 1)
        a = [frozenset((x, y) for x, y in product(d[i], d[(i + 1) % 5])
                       if bit(i, x) ^ bit((i + 1) % 5, y) == p[i]) for i in range(5)]
        assert matched(a)
        dom, alive, cc, where = graph(a, widths)
        assert dom == d and relative(a, dom)
        ok = feasible(a, d)
        assert ok == (sum(p) % 2 == 0)
        assert ok == (not odd_classes(a, d, alive, cc))
        for miss, conflict in ((0, 1), (1, 3), (2, 0), (4, 2)):
            refs = [{min(s)} for s in d]
            refs[miss] = set()
            refs[conflict] = d[conflict]
            assert two_covers(a, d, refs, cc, where) == ok
            tested += 1
    print("ordered two-cover tests:", tested)


if __name__ == "__main__":
    partition_test()
    test_binary_blocks()
    test_covers()
