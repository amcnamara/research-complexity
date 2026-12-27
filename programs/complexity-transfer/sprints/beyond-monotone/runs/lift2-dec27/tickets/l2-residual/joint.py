"""Replay the simultaneous two-vertex reduction on K5."""
from functools import lru_cache
from itertools import combinations
from random import Random


V = range(5)
E = list(combinations(V, 2))
STAR = [[e for e, pair in enumerate(E) if u in pair] for u in V]
FULL = (1 << 16) - 1
HALF = [[sum(1 << t for t in range(16) if t >> j & 1 == b) for b in range(2)]
        for j in range(4)]
ROW = (5, 10)  # U0 V0, U1 V1
COL = (6, 9, 3, 12)  # target, opposite, hole at v, hole at u


def points(mask):
    return [j for j in range(16) if mask >> j & 1]


def local(u, x):
    return sum(((x >> e) & 1) << j for j, e in enumerate(STAR[u]))


def row(x):
    return [1 << local(u, x) for u in V]


@lru_cache(None)
def plane(mask, b):
    return sum(1 << j for j in range(16) if (j & mask).bit_count() % 2 == b)


def column(d, r):
    return [plane(local(u, d), r >> u & 1) for u in V]


def subset(a, b):
    return all(not x & ~y for x, y in zip(a, b))


def weight(y):
    return sum(x.bit_count() for x in y)


@lru_cache(None)
def hull(mask):
    if not mask:
        return 0
    head = points(mask)[0]
    vals = {head}
    for x in points(mask):
        vals |= {t ^ x ^ head for t in vals}
    return sum(1 << t for t in vals)


def prune(z):
    y = [hull(t) for t in z]
    first = None
    for steps in range(81):
        nxt = y.copy()
        for e, (u, v) in enumerate(E):
            i, j = STAR[u].index(e), STAR[v].index(e)
            for b in range(2):
                if not y[u] & HALF[i][b]:
                    nxt[v] &= ~HALF[j][b]
                if not y[v] & HALF[j][b]:
                    nxt[u] &= ~HALF[i][b]
        if not steps:
            first = nxt
        if nxt == y:
            assert all(hull(t) == t for t in y)
            return first, y, steps
        y = nxt
    raise AssertionError("no fixed point")


def product_test(y, witness=None, marked=None):
    free, fixed = [], 0
    for e, (u, v) in enumerate(E):
        ok = [b for b in range(2) if y[u] & HALF[STAR[u].index(e)][b]
              and y[v] & HALF[STAR[v].index(e)][b]]
        assert ok
        if len(ok) == 1:
            fixed |= ok[0] << e
        else:
            free.append((e, u, v))
    const = y.copy()
    wires = [[0] * len(V) for _ in range(4)]
    if witness is not None:
        e, (u, v) = 0, E[0]
        x = (witness & ~1, witness | 1)
    else:
        e, u, v = next((e, u, v) for e, a, b in free for u, v in ((a, b), (b, a))
                       if marked[u] & HALF[STAR[u].index(e)][1]
                       and marked[v] & HALF[STAR[v].index(e)][0])
        flip = sum(1 << j for j, _, _ in free)
        a = fixed
        for w, b in ((u, 1), (v, 0)):
            z = points(marked[w] & HALF[STAR[w].index(e)][b])[0]
            for k, j in enumerate(STAR[w]):
                a |= (((z >> k) & 1) ^ (b & (flip >> j))) << j
        x = a, a ^ flip
    r0, r1 = map(row, x)
    const[u] = const[v] = 0
    wires[0][u], wires[3][v] = r0[u], r1[v]
    changed = 0
    if witness is not None:
        wires[1][u], wires[2][v] = r1[u], r0[v]
    else:
        wires[1][u], wires[2][v] = y[u], y[v]
        for w in V:
            if w in (u, v) or (r0[w] & y[w] and r1[w] & y[w]):
                continue
            changed += 1
            assert r0[w] != r1[w]
            for pool, i, j in [(y[w], 2, 1), (FULL ^ y[w], 0, 3)]:
                left, right = r0[w] & pool, r1[w] & pool
                if not left:
                    left = 1 << points(pool ^ right)[0]
                if not right:
                    right = 1 << points(pool ^ left)[0]
                assert left != right
                wires[i][w], wires[j][w] = left, right
            const[w] &= ~(wires[2][w] | wires[1][w])
    assert all(not wires[i][w] & wires[j][w] for i in (0, 1) for j in (2, 3) for w in V)

    def image(bits):
        out = const.copy()
        for j in range(4):
            if bits >> j & 1:
                for w in V:
                    out[w] |= wires[j][w]
        return out

    raw = {b: image(b) for b in ROW + COL}
    assert subset(r0, raw[5]) and subset(r1, raw[10])
    covers = {3: column(0, 1 << v), 12: column(0, 1 << u),
              9: column(1 << e, 1 << v),
              6: column(1 << e, 1 << u) if witness is not None else y}
    if witness is None:
        assert raw[6] == y
    else:
        assert any(subset(raw[q], y) for q in ROW)
    low = min(weight(z) for z in raw.values())
    assert weight(y)-30 <= low and max(weight(z) for z in raw.values()) <= weight(y)
    for q in range(16):
        got = image(q)
        for j, r in zip(ROW, (r0, r1)):
            if q & j == j:
                assert subset(r, got)
        for j in COL:
            if not q & ~j:
                assert subset(got, covers[j])
    return weight(y) - low, changed


def run(fixed_point):
    rng = Random(54061)
    pos = neg = empty = depth = drop = swaps = 0
    for x in range(1024):
        raw = row(x)
        for z in (raw, [t | rng.getrandbits(16) for t in raw], [FULL] * 5):
            first, final, steps = prune(z)
            y = final if fixed_point else [hull(t) for t in z]
            guard = final if fixed_point else first
            assert subset(raw, guard) and subset(guard, y)
            loss, _ = product_test(y, x)
            drop = max(drop, loss)
            depth = max(depth, steps)
            pos += 1
    for d in range(1024):
        for r in range(32):
            if r.bit_count() % 2 != 1:
                continue
            cov = column(d, r)
            for z in (cov, [t & rng.getrandbits(16) for t in cov]):
                first, final, steps = prune(z)
                y = final if fixed_point else [hull(t) for t in z]
                guard = final if fixed_point else first
                depth = max(depth, steps)
                assert subset(y, cov)
                if not all(guard):
                    empty += 1
                    continue
                loss, count = product_test(y, marked=guard)
                neg += 1
                swaps += count
                drop = max(drop, loss)
    assert drop == 30 and swaps and depth > 1
    print("positive products, negative products, empty rejections", pos, neg, empty)
    print("closure words, exterior swaps, max rounds, max drop",
          16 * (pos + neg), swaps, depth, drop)


if __name__ == "__main__":
    print("one-round guard, unchanged hull weights")
    run(False)
    print("control with fixed point on both paths")
    run(True)
