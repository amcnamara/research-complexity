"""Finite tests of the reciprocal-pair conditions. No input or search interface."""
from collections import Counter
from itertools import combinations, permutations, product

V = range(4)
W = range(16)  # four tag codes on two old bits
A = range(4, 8)
B = range(8, 12)


def roles(s, p):
    inc = {x for x in range(len(s)) if s[p[x]] == x}
    out = {x for x in range(len(s)) if p[s[x]] == x}
    assert 0 in out - inc
    return inc - out, out - inc - {0}


def matching_checks():
    # Any valid proposal pair on two bits can use arity two and names (1,2).
    old = list(product(V, repeat=4))
    seen = set()
    audit = Counter()
    for s, p in product(old, repeat=2):
        if p[0] != 0 or s[0] == 0 or p[s[0]] != 0:
            continue
        audit["raw"] += 1
        t, a = roles(s, p)
        # Two disjoint tagged sides, including the names projecting to zero.
        left, right = t.union(B), a.union(A)
        # Construct the baseline from local proposal compositions in BOTH directions.
        to = {v: 4 + v for v in t}
        back = {v: 8 + v for v in a}
        for v in V:
            if v:
                to[8+v] = 4+p[v] if s[p[v]] == v else v if v in a else 4+v
            back[4+v] = 8+s[v] if p[s[v]] == v else v if v in t else 8+v
        assert set(to) == left - {8} and set(back) == right
        assert all(back[to[x]] == x for x in to)
        assert all(to[back[y]] == y for y in back)
        assert 8 % 4 not in t | a
        for w in t | a:
            def swap(x):
                return {8: 8+w, 8+w: 8}.get(x, x)
            paired = {x: to[swap(x)] for x in left - {8+w}}
            reverse = {y: swap(back[y]) for y in right}
            assert {(x, y) for x, y in paired.items()} == {(x, y) for y, x in reverse.items()}
            assert back[paired[8]] % 4 == w
            audit["chosen source" if w in a else "chosen sink"] += 1

        # After checking the raw proposals, one representative per mutual graph
        # suffices to enumerate all possible accepted partial matchings.
        skeleton = tuple((x, s[x]) for x in V if p[s[x]] == x)
        if skeleton in seen:
            continue
        seen.add(skeleton)
        succ = s + tuple(B) + tuple(B) + tuple(range(12, 16))
        pred = p + tuple(A) + tuple(A) + tuple(range(12, 16))
        assert roles(succ, pred) == (left, right)
        for size in range(len(right) + 1):
            for ls, rs in product(combinations(sorted(left), size),
                                  permutations(sorted(right), size)):
                match = dict(zip(ls, rs))
                unmatched = (left - set(ls)) | (right - set(rs))
                # Include collisions, a proposal to zero, and a wrong-role
                # reciprocal pair. The only accepted pairs must be match.
                f = [0] * 16
                g = [0] * 16
                for x in left:
                    f[x] = match.get(x, rs[0] if rs else 0)
                for y, x in zip(rs, ls):
                    g[y] = x
                f[12], g[13] = 13, 12
                ns, np = list(succ), list(pred)
                for x in W:
                    if pred[succ[x]] != x:
                        ns[x] = f[x] if x in left and f[x] in right and g[f[x]] == x else x
                    if succ[pred[x]] != x:
                        np[x] = g[x] if x in right and g[x] in left and f[g[x]] == x else x
                assert np[0] == np[ns[0]] == 0 and ns[0] != 0
                sinks, sources = roles(ns, np)
                assert sinks == left - set(ls) and sources == right - set(rs)
                assert sinks | sources == unmatched and len(sinks) == len(sources) + 1
                audit["matchings"] += 1
                support = {x % 4 for x in unmatched}
                if support <= t | a:
                    audit["valid projections"] += 1
                    if len(unmatched) <= 3:
                        audit["cap three"] += 1
                        audit["even support"] += int(len(support) % 2 == 0)
                        audit["three to one"] += int(len(unmatched) == 3 and len(support) == 1)
    assert audit["even support"] and audit["three to one"] and audit["chosen source"]
    print(len(seen), "mutual graphs", dict(audit))


def mixed_checks():
    # A one-input rule per output suffices for a mixed control.
    s = [4 if v & 2 else 1 for v in range(8)]
    p = [2 if v & 4 else 0 for v in range(8)]
    assert {(x, s[x]) for x in range(8) if p[s[x]] == x} == {(0, 1), (2, 4)}
    sinks, sources = roles(s, p)
    words = sinks | sources
    assert words == {1, 2, 4}
    assert all({(w >> j) & 1 for w in words} == {0, 1} for j in range(3))
    assert 0 not in words

    # Per-column cancellation with all assignments of replies on three columns.
    # Rows are three-bit label patterns, not assumed to be mutually distinct.
    tested = 0
    for k in range(1, 5):
        masks = [m for m in range(1 << k) if m.bit_count() % 2]
        for rows in product(range(8), repeat=k):
            odd = []
            for mask in masks:
                total = 0
                for j, row in enumerate(rows):
                    if mask & (1 << j):
                        total ^= row
                odd.append(total)
            differs = 0
            for row in rows:
                differs |= row ^ rows[0]
            forced = 3 - differs.bit_count()
            for reply in range(8):
                if (reply ^ rows[0]) & ~differs:
                    continue
                scores = [3 - 2 * (v ^ reply).bit_count() for v in odd]
                assert sum(scores) == forced * len(masks)
                assert max(scores) >= forced
                tested += 1
    print(tested, "admissible reply arrays")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    matching_checks()
    mixed_checks()
