"""Finite affine identities for pruning signed functionals on small blocks."""
from functools import lru_cache
from itertools import product
from random import Random
from collections import Counter

rng = Random(93453)
counts = Counter()


def span(vectors):
    image = {0}
    for x in vectors:
        if x not in image:
            image |= {v ^ x for v in image}
    return frozenset(image)


def hull(row):
    if not row:
        return frozenset()
    a = next(iter(row))
    return frozenset(a ^ v for v in span(a ^ b for b in row))


def parity(a):
    return a.bit_count() & 1


def bits(n):
    return tuple(1 << i for i in range(n.bit_length()) if n >> i & 1)


@lru_cache(None)
def legal(row, support):
    assert row
    base = next(iter(row))
    diffs = [x ^ base for x in row]
    return frozenset((z, parity(base & z)) for z in span(bits(support))
                     if all(not parity(x & z) for x in diffs))


def feasible(rows):
    base = [next(iter(r)) for r in rows]
    offset = 0
    for a in base:
        offset ^= a
    return offset in span(a ^ x for a, row in zip(base, rows) for x in row)


def experiment(n, edges, q):
    k = q-1
    edge = [((1 << k) - 1) << (i*k) for i in range(len(edges))]
    neighbors = [[(edge[i], x+y-v) for i, (x, y) in enumerate(edges) if v in (x, y)]
                 for v in range(n)]
    star = [sum(e for e, _ in adj) for adj in neighbors]
    alphabet = list(range(q))
    tuples = [tuple(product(alphabet, repeat=len(a))) for a in neighbors]
    enc = [0]+[1 << i for i in range(k)]
    codes = [[sum(enc[j] * (e & -e) for j, (e, _) in zip(t, adj))
              for t in ts] for ts, adj in zip(tuples, neighbors)]
    universe = [span(bits(s)) for s in star]

    def apply(rows, column=False, roots=False):
        counts["words"] += 1
        if not all(rows):
            counts["empty site"] += 1
            return False, None
        tables = [legal(row, mask) for row, mask in zip(rows, star)]
        local = any((z & e) == z and (z, 1-b) in tables[u]
                    for v in range(n) for z, b in tables[v] if z
                    for e, u in neighbors[v])
        while True:
            result = []
            for v, adj in enumerate(neighbors):
                allow = set(tables[v])
                for e, w in adj:
                    seen = {z & e for z, b in tables[w]}
                    multi = {z & e for z, b in tables[w] if z & ~e}
                    allow = {(z, b) for z, b in allow if
                             (z & e) in seen and
                             (not z or (z & ~e) or z in multi)}
                result.append(allow)
            if tables == result:
                break
            tables = result
        trimmed = [frozenset(x for x in universe[v] if all(parity(x & z) == b
                   for z, b in t)) for v, t in enumerate(tables)]
        assert all(row <= enlarged for row, enlarged in zip(rows, trimmed))
        for i, (v, w) in enumerate(edges):
            assert {z & edge[i] for z, _ in tables[v]} == {
                z & edge[i] for z, _ in tables[w]}
        if column:
            assert all(len(r)*2 >= len(a) for r, a in zip(trimmed, universe))
        before = feasible(rows)
        after = feasible(trimmed)
        assert before == (after and not local)
        if roots and not local:
            # Traverse components of nonzero equations. A surviving odd
            # witness needs just one such component. A root receives all
            # and only the constraints of its component.
            unseen = {(v, z, b) for v, group in enumerate(tables)
                      for z, b in group if z}
            bad, scores = False, []
            while unseen:
                stack = [min(unseen)]
                unseen.remove(stack[0])
                laws = [[] for _ in range(n)]
                while stack:
                    v, z, b = stack.pop()
                    laws[v].append((z, b))
                    for e, w in neighbors[v]:
                        if z & e:
                            for u, c in tables[w]:
                                item = (w, u, c)
                                if u & e == z & e and item in unseen:
                                    unseen.remove(item)
                                    stack.append(item)
                restricted = [frozenset(x for x in universe[v]
                              if all(parity(x & z) == b for z, b in t))
                              for v, t in enumerate(laws)]
                beta = sum(max(0, len(span(z for z, _ in group)).bit_length()-2)
                           for group in laws)
                assert beta == sum(max(0, st.bit_count()-s.bit_length())
                                   for st, s in zip(star, map(len, restricted)))
                failed = not feasible(restricted)
                bad |= failed
                size = sum(map(len, laws))
                scores.append((size, beta, failed))
                counts["root components"] += 1
            assert bad != before
            counts["root words"] += 1
            # At width t, a large enough inconsistent component with
            # beta zero gives t or more individual guarded failures.
            for t in (1, 2, 3, 4):
                high = sum(m for m, b, neg in scores if not b)
                low = sum(m for m, b, neg in scores if not b and not neg)
                if before:
                    assert low >= (high//t)*t
                if any(m >= t and not b and neg for m, b, neg in scores):
                    assert low < (high//t)*t
                    counts["root rejections"] += 1
        counts["local needed"] += local and after
        counts["infeasible"] += not before
        counts["larger"] += any(hull(r) < s for r, s in zip(rows, trimmed))
        return not local, trimmed

    def columns(tables, right):
        rows = []
        for v, adj in enumerate(neighbors):
            masks = [tables[((e & -e).bit_length()-1)//k] for e, _ in adj]
            rows.append(frozenset(x for x, t in zip(codes[v], tuples[v])
                        if sum((m >> a) & 1 for m, a in zip(masks, t)) % 2
                        == (right >> v) & 1))
        assert not all(rows) or not feasible(rows)
        apply(rows, True, True)
        counts["odd columns"] += 1

    if n == 3 and q == 2:
        lists = [tuple(frozenset(x for i, x in enumerate(c) if m >> i & 1)
                 for m in range(1, 1 << len(c))) for c in codes]
        for rows in product(*lists):
            apply(rows, roots=True)
    if n == 3 and q == 3:
        for f in product(range(1 << q), repeat=len(edges)):
            for rhs in (1, 2, 4, 7):
                columns(f, rhs)
    if n == 4:
        for _ in range(600):
            f = [rng.randrange(1 << q) for _ in edges]
            columns(f, 1 << rng.randrange(n))
    for _ in range(800):
        rows = [frozenset(rng.sample(c, rng.randint(1, min(6, len(c))))) for c in codes]
        before, t = apply(rows, roots=True)
        v = rng.randrange(n)
        rows[v] |= {rng.choice(codes[v])}
        after, s = apply(rows)
        assert before <= after and all(x <= y for x, y in zip(t, s))
        counts["additions"] += 1


def relay():
    # Three independent duplicate choices in each color class.
    # Compare the projected local columns and coherent extensions.
    q = 12
    for a, b in product((0, 1), repeat=2):
        left = {i for i in range(q) if i//6 == a}
        right = {i for i in range(q) if (i//3) % 2 == b}
        common = left & right
        assert len(common) == 3
        unit = [0] + [1 << i for i in range(q-1)]
        diag = {(unit[i] << (q-1)) | unit[i] for i in common}
        assert len(hull(diag)) == 4
        counts["relay colors"] += 1
    # Tuple support can lose an odd coefficient extension.
    assert 0 in hull((1, 3, 2)) and 0 not in (1, 3, 2)


if __name__ == "__main__":
    tri = [(0, 1), (1, 2), (0, 2)]
    for q in (2, 3):
        experiment(3, tri, q)
    experiment(4, tri+[(2, 3)], 3)
    experiment(4, tri+[(2, 3), (1, 3), (0, 3)], 3)
    relay()
    print(dict(counts))
    assert counts["local needed"] > 0
