"""Finite cross-checks of the pivot, interval, height and dense guard tests."""
from functools import cache
from itertools import product


def bits(word):
    while word:
        b = word & -word
        yield b
        word -= b


def subs(word):
    s = word
    while s:
        yield s
        s = (s - 1) & word
    yield 0


def le(x, y):
    return not x & ~y


def increasing(f):
    return all(not f[x] or f[x | i] for x in range(len(f))
               for i in bits((len(f)-1) ^ x))


def frozen(a, b, g):
    return tuple(a[x] if gx else b[x] for x, gx in enumerate(g))


def height(words):
    return max((1+(x ^ y).bit_count() for x in words for y in words if le(x, y)),
               default=0)


def heights(g, h, band):
    return (height([x for x in band if h[x] and not g[x]]),
            height([x for x in band if g[x] and not h[x]]))


def pivot(g, y):
    return sum(i for i in bits(y) if not g[y ^ i])


def crossing(g, x, y, p, q):
    """Literal interval test, independent of the proof by two experiments."""
    return any((z.bit_count() <= p and g[x | z]) or
               (z.bit_count() <= q and not g[y ^ z]) for z in subs(y ^ x))


def drop(g, x, y, p, q):
    """Actual branch values at all available fixed insertion or deletion calls."""
    for arg in range(len(g)):
        queries = []
        if arg.bit_count() <= p:
            queries.append((x | arg, y | arg))
        if arg.bit_count() <= q:
            queries.append((x & ~arg, y & ~arg))
        for u, v in queries:
            one, two = le(x, u), not le(v, y)
            if (g[u] and one and not (g[v] and two)) or (
                    (g[u] or one) and not (g[v] or two)):
                return True
    return False


def layers(n, a, b):
    return [x for x in range(1 << n) if a <= x.bit_count() <= b]


def table(tree, x, deletions, insertions):
    """Sets of possible selected counts, in free, low and safe order."""
    if isinstance(tree, int):
        empty = {0} if deletions & tree else set()
        on = {1} if x & tree else set()
        return on | empty, empty, empty if insertions & tree else set()
    threshold, *children = tree
    entries = [table(child, x, deletions, insertions) for child in children]

    def count(kind, minimum):
        partial = {(0, 0)}
        for entry in entries:
            partial = {(weight + w, used + mark) for weight, used in partial
                       for mark in (0, 1) for w in entry[kind if mark else 0]}
        return {w for w, used in partial if used >= minimum}

    c = len(children) - threshold + 1
    return count(0, 0), count(1, c), count(1, c+1) | count(2, c)


def value(tree, z):
    if isinstance(tree, int):
        return bool(tree & z)
    return sum(value(child, z) for child in tree[1:]) >= tree[0]


def checks():
    n = 3
    words = range(1 << n)
    labels = list(bits(len(words)-1))
    intervals = {(a,b): layers(n,a,b) for a in range(n+1) for b in range(a,n+1)}
    formulas = [(t, *labels) for t in range(5)]
    for i in labels:
        j, k = [bit for bit in labels if bit != i]
        formulas += [(2, i, (1, j, k)), (1, i, (2, j, k)),
                     (2, i, (0, j, k)), (1, (2, j, k), (2, i)),
                     (1, (2, j, k), (2, i, (1,)))]
        # Constant siblings make an ignored variable free at the final count.
        formulas += [(1, (1, j, k), (2, i))]
    by_guard = {tuple(value(tree, x) for x in words): tree for tree in formulas}
    monotone = [f for f in product((False, True), repeat=len(words)) if increasing(f)]
    assert len(monotone) == 20 and set(by_guard) == set(monotone)
    pairs = valid = pivots = bands = transfers = missed = 0
    for g in monotone:
        tree = by_guard[g]
        hits = {}
        for x in words:
            for y in words:
                if not (le(x, y) and not g[x] and g[y]):
                    continue
                for p, q in product(range(n+1), repeat=2):
                    hit = crossing(g, x, y, p, q)
                    assert hit == drop(g, x, y, p, q)
                    hits[x,y,p,q] = hit
                    pairs += 1
        cover = {}
        for p in range(n+1):
            cover[p] = all(not g[y] or any(g[pivot(g, y) | s]
                           for s in subs(y) if s.bit_count() <= p) for y in words)
            assert cover[p] == all(t for (x,y,l,r),t in hits.items() if (l,r)==(p,1))
        good = {(a,b): all(t for (x,y,l,r),t in hits.items() if (l,r)==(1,1)
                           and x in domain and y in domain)
                for (a,b),domain in intervals.items()}
        cuts = {(a,b,h): heights(g,h,domain) for (a,b),domain in intervals.items()
                for h in monotone}
        for low, high in product(monotone, repeat=2):
            if not all(not hi or lo for lo,hi in zip(low,high)):
                continue
            f = frozen(high,low,g)
            if not increasing(f):
                continue
            valid += 1
            for x in words:
                d = sum(i for i in labels if low[x & ~i])
                p = sum(i for i in labels if high[x | i])
                needed = (len(words)-1) ^ d
                for radius in range(n+1):
                    if cover[radius]:
                        repaired = low[x] and all(high[x | s] or not g[needed | s]
                            for s in words if s.bit_count() <= radius)
                        assert repaired == f[x]
                        pivots += 1
                possible = table(tree, x, d, p)[2]
                literal = {z.bit_count() for z in subs(x) if le(needed,z) and not g[z]
                           and all(p & i or not g[z | i] for i in labels)}
                assert possible == literal
                for (a,b), domain in intervals.items():
                    if x not in domain or not good[a,b]:
                        continue
                    assert (high[x] or (low[x] and any(w >= a for w in possible))) == f[x]
                    bands += 1

            @cache
            def run(put, cutoff, j, x, used, clip=True):
                if clip and (x.bit_count() > cutoff if put else x.bit_count() < cutoff):
                    return put
                branch = high[x] if put else low[x]
                if not j or branch == put:
                    return branch
                prior = 0
                for i in labels:
                    if used & i:
                        bit = not put
                    else:
                        bit = run(put, cutoff, j-1, x | i if put else x & ~i, used | i, clip)
                    if not bit:
                        prior |= i
                return not g[prior]

            for (a,b,h),(plus,minus) in cuts.items():
                for x in intervals[a,b]:
                    e, d = run(True,b,plus,x,0), run(False,a,minus,x,0)
                    l = high[x] or low[x] and e
                    u = low[x] and (high[x] or d)
                    assert l <= f[x] <= u and (l if h[x] else u) == f[x]
                    if h[x]:
                        wrong = high[x] or low[x] and run(True,b,plus,x,0,False)
                    else:
                        wrong = low[x] and (high[x] or run(False,a,minus,x,0,False))
                    missed += (wrong != f[x])
                transfers += 1
            run.cache_clear()
    assert valid == 2288 and missed
    print("crossings with budgets, triples, pivot checks, table outputs, transfers, uncut errors")
    print(pairs, valid, pivots, bands, transfers, missed)


def dense():
    # Two groups of three ports, two binary groups and two separate triples.
    groups = (7, 7 << 3, 3 << 6, 3 << 8)
    blocks = (7 << 10, 7 << 13)
    menu = [0, *blocks] + [i | j for w in groups for i in bits(w) for j in bits(w) if i < j]

    def guard(z):
        collision_or_block = any(le(s, z) for s in menu[1:])
        return collision_or_block or (all(w & z for w in groups) and
            any(le(k, z) for k in (5 << 6, 10 << 6)))

    g = [guard(z) for z in range(1 << 16)]
    types = [0, 0, 0]
    for y, on in enumerate(g):
        if on:
            core = pivot(g,y)
            s = next(s for s in menu if le(s,y) and g[core | s])
            types[0 if not s else 1 if s in blocks else 2] += 1
    assert all(types)
    x = 5 << 6
    ys = [x | i | j for i in bits(groups[0]) for j in bits(groups[1])]
    assert all(g[y] and all(not g[y ^ i] for i in bits(y ^ x)) for y in ys)
    y = blocks[0] | blocks[1]
    xs = [y ^ i ^ j for i in bits(blocks[0]) for j in bits(blocks[1])]
    assert all(not g[x] and all(g[x | i] for i in bits(y ^ x)) for x in xs)
    assert not crossing(g, 0, y, 2, 1)
    print("dense example, high via core / block / pair, distinct completions and deletions")
    print(types,len(ys),len(xs))


if __name__ == "__main__":
    checks()
    dense()
