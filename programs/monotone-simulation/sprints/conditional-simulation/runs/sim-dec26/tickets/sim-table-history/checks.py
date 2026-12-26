"""Exact small truth tables for the history cut. Only the Python standard library."""
from functools import lru_cache
from itertools import combinations, product
from math import comb


def subsets(x):
    y = x
    while True:
        yield y
        if not y:
            return
        y = (y - 1) & x


def subsets_of_size(n, d):
    for indices in combinations(range(n), d):
        yield sum(1 << j for j in indices)


def inside(x, y):
    return not (x & ~y)


def native(v):
    edges = list(combinations(range(v), 2))
    internal = [sum((1 << j) for j, (a, b) in enumerate(edges)
                    if (vertices >> a) & (vertices >> b) & 1)
                for vertices in range(1 << v)]
    clique = [(vertices, internal[vertices])
              for vertices in subsets_of_size(v, (v + 1) // 2)]
    return edges, internal, clique


def slices():
    edges, _, clique = native(5)
    n = len(edges)
    cases = merged = 0
    for _, K in clique:
        d = K.bit_count()
        M = n - d
        for w in range((n + 2) // 3, 2 * n // 3 + 1):
            words = [x for x in subsets_of_size(n, w) if inside(K, x)]
            a = w - d
            for N in range(1 << n):
                b = (N & ~K).bit_count()
                keys = {x & N for x in words}
                count = sum(comb(b, j) for j in range(max(0, a-M+b), min(b, a)+1))
                assert len(keys) == count >= 2**min(b//2, a, M-a)
                cases += 1
                # A whole-block negative test versus one test for each absent subset.
                if N and not N & K and b <= min(a, n-w):
                    assert {bool(s & N) for s in keys} == {True, False}
                    assert len({N & ~s for s in keys}) == 1 << b
                    merged += 1
    print("fixed-clique slices", cases, "block comparisons", merged)


def history_list():
    """Use one inclusion-minimal guard support per true input, on five vertices."""
    edges, internal, clique = native(5)
    n = len(edges)
    cube = range(1 << n)
    witnesses = {x: [V for V, K in clique if inside(K, x)] for x in cube}

    def gates(x, u):
        return [x.bit_count() >= 6,
                (x & 85).bit_count() + (u & 1) >= 2,
                (x & 778).bit_count() >= 2 or (u & 3) == 3]

    def out(x):
        u = 0
        for i in range(3):
            u |= int(not gates(x, u)[i]) << i
        return u

    @lru_cache(maxsize=None)
    def guard(x, u):
        return all(g or (u >> i) & 1 for i, g in enumerate(gates(x, u)))

    chosen = {}
    for x in cube:
        u = out(x)
        support = [s for s in subsets(x) if guard(s, u)]
        assert support and all(out(s) == u for s in support)
        if witnesses[x]:
            chosen[x] = min(support, key=lambda s: (s.bit_count(), s))
    branches = 0
    # The signed answer is the clique DNF with positive-or-negative tests on N.
    for N in [0, 1, 9, 37, 85, 342, 778, 1023]:
        R = sum(1 << v for v in {i for j, e in enumerate(edges) if N >> j & 1 for i in e})
        masks = {s & N for s in chosen.values()}
        ys = {S | (N & internal[J]) for S in masks for J in subsets(R)}
        branches += len(ys)
        for x in cube:
            u = out(x)
            ans = any(inside(Y, x) and guard(y := (x & ~N) | Y, u) and witnesses[y]
                      for Y in ys)
            assert ans == bool(witnesses[x])
            if ans:
                V = witnesses[x][0]
                Y = (chosen[x] & N) | (N & internal[V & R])
                y = (x & ~N) | Y
                assert Y in ys and inside(chosen[x], y) and inside(y, x)
                assert witnesses[y] and out(y) == u
    print("list construction", len(cube)*8, "inputs across 8 test sets,", branches,
          "distinct branches summed")


def all_mask_lists():
    """All increasing 3-bit targets and first gates. Second gate reads the first NOT.
    Each signed term is (raw positive word, raw negatives, exact formal word).
    Off-transcript terms stress the guard rather than relying on global agreement.
    """
    full = 7
    cube = range(full+1)
    families = []
    for mask in range(256):
        words = {x for x in cube if mask >> x & 1}
        if all(not inside(x, y) or y in words for x in words for y in cube):
            families.append(words)
    assert len(families) == 20
    cases = omitted = 0
    for first in families:
        def gate2(x, u):
            return (x & 5).bit_count() + (u & 1) >= 2

        def guard(x, u):
            return (x in first or u & 1) and (gate2(x, u) or u & 2)

        out = {}
        for x in cube:
            a = int(x not in first)
            out[x] = a | (int(not gate2(x, a)) << 1)
        for yes in families:
            def answer(y, t, u):
                real = any(out[z] == u and inside(z, y) and inside(5 & ~z, t)
                           for z in yes)
                off = any(out[z] != u and inside(z, y) and inside(full ^ z, t)
                          for z in cube)
                return real or off

            minimal = [z for z in yes if not any(
                x != z and inside(x, z) and out[x] == out[z] for x in yes)]
            cover = [sum(1 << t for t in cube if not z & t and answer(z, t, out[z]))
                     for z in minimal]
            hit = {}
            for x in cube:
                u = out[x]
                assert answer(x, full ^ x, u) == (x in yes)
                hit[x] = sum(1 << t for t in cube if
                             guard(x & ~t, u) and answer(x & ~t, t, u))
                if x not in yes and any(answer(x & ~t, t, u) for t in cube):
                    omitted += 1
            for masks in range(256):
                exact = all(bool(hit[x] & masks) == (x in yes) for x in cube)
                assert exact == all(c & masks for c in cover)
                cases += 1
    assert omitted > 0
    print("mask families", cases, "false positives without guard at full list", omitted)


def interval_gate():
    """Check the two retained gates and the compatibility split for the interval."""
    cases = 0
    for n in range(1, 32):
        for w in range(1, n + 1):
            for stop in range(w + 1, n + 2):
                prior = None
                for t in range(n+1):
                    u1 = t < w
                    u2 = not (u1 or t >= stop)
                    assert u2 == (w <= t < stop)
                    if t == w:
                        assert prior == (True, False) and (u1, u2) == (False, True)
                    if prior is not None:
                        assert prior >= (u1, u2)
                    prior = u1, u2
                    # The ordinary branch needs the negative of the second output.
                    assert (not u2) == (t < w or t >= stop)
                    cases += 1
    print("two-gate interval words", cases)


if __name__ == "__main__":
    slices()
    history_list()
    all_mask_lists()
    interval_gate()
