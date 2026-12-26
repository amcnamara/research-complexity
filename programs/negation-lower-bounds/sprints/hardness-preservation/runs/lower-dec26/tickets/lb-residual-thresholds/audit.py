"""Exact small polynomial images and subset thresholds. Run without -O."""
from itertools import combinations, product
from math import isqrt


def mask(points):
    return sum(1 << x for x in set(points))


def planes():
    """m=13, k=4, degree below two. The seed is progression containment."""
    m = 13
    inputs = range(1 << m)
    winners = {mask((a + b*i) % m for i in range(1, 5))
               for a in range(m) for b in range(1, m)}
    seed = [any((w & y) == y for y in winners) for w in inputs]
    losers = [w for w in inputs if not seed[w] and
              all(seed[w | (1 << j)] for j in range(m) if not (w >> j) & 1)]
    assert len(winners) == 78 and len(losers) == 247

    def plane(start, pair_level):
        def idx(i):
            return (i + start) % m

        lines = [mask(idx(3*x + (a*x+b) % 3) for x in range(3))
                 for a, b in product(range(3), repeat=2)]
        pairs = [mask((idx(i), idx(i+1))) for i in (9, 11)]
        slots = list(zip(lines + pairs, [2]*9 + [pair_level]*2))
        data = [3 | mask(i for i, (a, b) in enumerate(slots, 2)
                         if (w & a).bit_count() >= b) for w in inputs]
        ans = [seed[v] for v in data]
        edges = {(w, w ^ (1 << i)) for w in inputs if ans[w] for i in range(m)
                 if (w >> i) & 1 and not ans[w ^ (1 << i)]}
        assert len(set(w ^ v for w, v in edges)) == m
        flips = {data[w] ^ data[v] for w, v in edges}
        assert all(1 << i in flips for i in range(2, 11))
        failure = []
        for d in (1, 2):
            bad = 0
            for p in range(9):
                x = idx(p)
                for choices in combinations([i for i in range(m) if i != x], d):
                    adds = mask(choices)
                    # Is there a witness for (14) against this fixed D?
                    bad += not any(w ^ v == (1 << x) and not w & adds and
                                   not ans[v | adds] for w, v in edges)
            failure.append(bad)

        fp = sum(ans[w] and not seed[w] for w in inputs)
        fn = sum(not ans[w] and seed[w] for w in inputs)
        print("plane", start, "false positive / negative", fp, fn,
              "pivotal edges", len(edges), "no witness at d=1,2", failure)
        return data, ans, (fp, fn, len(edges), *failure)

    a, f, stats0 = plane(0, 1)
    b, g, stats1 = plane(4, 2)
    assert stats0[:3] == (1232, 118, 4322)
    assert stats1[:3] == (611, 729, 7906)
    assert (stats0[3:], stats1[3:]) == ((0, 88), (0, 50))
    assert sum(f[w] and not g[w] for w in inputs) == 1384
    assert sum(g[w] and not f[w] for w in inputs) == 152
    extremes = list(product(winners, losers))
    both = [(p, n) for p, n in extremes if f[p] <= f[n] and g[p] <= g[n]]
    raw = [(p, n) for p, n in extremes if not (a[p] & ~a[n] or b[p] & ~b[n])]
    assert len(both) == 17743 and len(raw) == 1296
    print("pairs", len(extremes), "both answers ordered", len(both),
          "both words ordered", len(raw))

    # B=2. Two plane bottoms and a fresh high projection with fixed ones.
    h = [seed[w | 3] for w in inputs]
    score = 1 + 1 + 1 - 1
    assert score == 2 and all(w.bit_count() >= 2 for w in a+b)
    root = [int(f[w]) + g[w] + h[w] >= 2 for w in inputs]
    common = [(p, n) for p, n in both if h[p] <= h[n]]
    assert common and all(root[p] <= root[n] for p, n in common)
    wrong = sum(x != y for x, y in zip(root, seed))
    assert (len(common), wrong) == (14748, 1047)
    print("all three answers ordered", len(common), "majority errors", wrong)


def images(universe, m):
    """k=6, degree below three. Three successive values specify a quadratic."""
    result = set()
    for a, b, c in product(universe, repeat=3):
        delta = (a - 2*b + c) % m
        seq = [a, b, c]
        for _ in range(3):
            seq.append((2*seq[-1] - seq[-2] + delta) % m)
        w = frozenset(seq)
        if len(w) >= 3 and w <= universe:
            result.add(w)
    return result


def witnesses():
    """Actual (1)-(4) on five rows and two observers."""
    m = 65537
    assert all(m % i for i in range(2, isqrt(m)+1))
    rows = [(11431, 13959, 19015), (22648, 28256, 39472),
            (24544, 30176, 41440), (21905, 27305, 38105),
            (3011, 6157, 12449)]
    W = list(map(frozenset, rows))
    R = {54698, 55081, 717, 1796, 4900, 7907, 1571, 1487, 5057, 716, 33003, 9921}
    X = R.union(*W)
    terms = images(X, m)
    assert len(X) == 27 and terms == set(W)

    def seed(w):
        assert w <= X
        return any(t <= w for t in terms)

    def data(w, j, weak=False):
        # All other positions are zero. 0 and 1 are raw bits outside X.
        assert w <= X and not {0, 1} & X
        out = set()
        for i in (0, 1, 2+j):
            r = rows[i]
            out.add(r[0])
            if len(w & {r[1-j], r[2], j}) >= 2:
                out.add(r[1])
            if w & {r[j], 54698}:
                out.add(r[2])
        # This last triple can trigger at a union but not on one witness.
        if weak:
            # First trial. Two supplied bits can fall even though their
            # conjunction with the last bit cannot pass on a lone row.
            if len(w & {rows[4][0], rows[4][1], j}) >= 2:
                out.update(rows[4][:2])
        else:
            for v in rows[4][:2]:
                if len(w & {v, rows[0][2], j}) >= 2:
                    out.add(v)
        if len(w & {r[2] for r in rows[:3]}) >= 2:
            out.add(rows[4][2])
        assert len(out) >= 3
        return out

    def color(w):
        return tuple(int(seed(data(w, j))) for j in range(2))

    assert all(len(data(set(), j)) == 3 for j in range(2))
    colors = [color(w) for w in W]
    assert colors == [(1, 1), (1, 1), (1, 0), (0, 1), (0, 0)]
    comparisons = strict = union_fail = bare_fail = weak_falls = 0
    for f in product(range(2), repeat=len(W)):
        holes = [rows[i][j] for i, j in enumerate(f)]
        n = X.difference(holes)
        assert not seed(n)
        for i, j in enumerate(f):
            assert seed(W[i]) and W[i] - n == {holes[i]} and R <= n
            assert data(W[i], j) <= data(n, j)
            assert colors[i][j] <= color(n)[j]
            old, new = data(W[i], j, True), data(n, j, True)
            assert seed(old) <= seed(new)
            weak_falls += not old <= new
            comparisons += 1
            strict += colors[i][j] < color(n)[j]
            bare_fail += colors[i][j] > color(n - R)[j]
            union_fail += color(n | {holes[i]})[j] > color(n)[j]
        if f[:2] == (0, 1):
            assert color(n) == colors[0] == colors[1]
    assert (comparisons, strict, union_fail, bare_fail, weak_falls) == (160, 56, 4, 96, 32)
    print("weaker example, data falls with ordered answers", weak_falls)
    print("five rows", colors, "compared / strict", comparisons, strict,
          "falls at union / without background", union_fail, bare_fail)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    planes()
    witnesses()
