"""Small permutation censuses. No interpreter or model counter is needed."""
from collections import Counter, defaultdict
from itertools import permutations
from math import factorial


def locations(path):
    """First path written in ranks of the visible second order."""
    return {x: i for i, x in enumerate(path)}


def dist(delta):
    return min(2, max(-2, delta))


def profiles(path, colors):
    def contact(i, x):
        if 0 <= i < len(path):
            y = path[i]
            return colors[y], dist(y-x)
        return None

    where = locations(path)
    return tuple((c, colors[x-1] if x else None,
                  colors[x+1] if x+1 < len(path) else None,
                  contact(where[x]-1, x), contact(where[x]+1, x))
                 for x, c in enumerate(colors))


def bins(rec, earlier, later):
    """Reconstruct all contact types without reading the first path."""
    c, left, right, prev, nxt = rec
    counts = Counter({(c, 0, 0): 1})
    for side, population in ((-2, earlier), (2, later)):
        for color, number in population.items():
            counts[color, side, 0] = number
    for side, neighbor in ((-1, left), (1, right)):
        if neighbor is not None:
            counts[neighbor, 2*side, 0] -= 1
            counts[neighbor, side, 0] += 1
    for role, item in ((-1, prev), (1, nxt)):
        if item is not None:
            color, side = item
            counts[color, side, 0] -= 1
            counts[color, side, role] += 1
    assert min(counts.values()) >= 0
    return +counts


def threshold(path):
    """One fixed nested threshold probe, with the visible order canonical."""
    idx = locations(path)
    n = len(path)
    red = tuple(int(i+1 < n and path[i+1] < x) for x, i in sorted(idx.items()))
    # Count red points that are equal, share an edge immediately to the
    # visible right in either foreign direction, or are remote to the left.
    good = []
    for x, rec in enumerate(profiles(path, red)):
        got = bins(rec, Counter(red[:x]), Counter(red[x+1:]))
        exact = Counter((red[y], dist(y-x), idx[y]-idx[x] if abs(idx[y]-idx[x]) == 1 else 0)
                        for y in range(n))
        assert got == exact
        number = sum(got[u] for u in ((1, 0, 0), (1, 1, 1), (1, 1, -1), (1, -2, 0)))
        good.append(number >= 2)
    return sum(good) >= 2


def fixed_first(second):
    """Evaluate the same probe directly with the first path fixed."""
    rank = locations(second)
    n = len(second)

    def red(y):
        return y+1 < n and rank[y+1] < rank[y]

    def body(x, y):
        return red(y) and (x == y
                           or (abs(x-y) == 1 and rank[y] == rank[x]+1)
                           or (abs(x-y) > 1 and rank[y]+1 < rank[x]))

    return sum(sum(body(x, y) for y in second) >= 2 for x in second) >= 2


def pieces(path, cut):
    """Keep all identities, forgetting only the order of distinct segments."""
    parts = []
    for x in path:
        if x < cut:
            if not parts or parts[-1] is None:
                parts.append([])
            parts[-1].append(x)
        else:
            parts.append(None)
    return tuple(sorted(tuple(s) for s in parts if s))


def census(n, rich):
    # Keep full permutations solely to compare suffix distributions.
    data = []
    for p in permutations(range(n)):
        idx = locations(p)
        colors = tuple(int(rich and i+1 < n and p[i+1] < x)
                       for x, i in sorted(idx.items()))
        data.append((p, profiles(p, colors), sum(colors)))
    merged = 0
    broken = 0
    for m in range(1, n):
        extensions = defaultdict(Counter)
        for p, rec, total in data:
            concrete = total, rec[:m], pieces(p, m)
            extensions[concrete][rec[m:]] += 1
        table, weak = {}, {}
        for (total, before, parts), ends in extensions.items():
            def end(i):
                return before[i], i == m-1

            joint = [(end(a[0]), end(a[-1])) for a in parts]
            base = total, sum(r[0] for r in before), before[-1]
            key = base, frozenset(Counter(joint).items())
            if key in table:
                assert table[key] == ends
                merged += 1
            else:
                table[key] = ends
            # Negative control. Keeping only head and tail marginals can
            # forget which two choices would close one component into a cycle.
            loose = base, tuple(frozenset(Counter(e[k] for e in joint).items())
                                for k in (0, 1))
            if loose in weak and weak[loose] != ends:
                broken += 1
            weak[loose] = ends
    return merged, broken


def collision():
    # Even the full list of past profiles can coincide. At cut five, the
    # only non-immediate tail available in the first example is the singleton
    # 2. Requiring 5 to bridge that tail to head 2 would close a cycle.
    a = (0, 3, 1, 4, 6, 2, 5)
    b = (0, 3, 1, 5, 2, 4, 6)
    colors = (0,) * 7
    start = profiles(a, colors)[:5]
    assert start == profiles(b, colors)[:5]
    aa, bb = pieces(a, 5), pieces(b, 5)
    assert aa != bb
    for end in (0, -1):
        def marginal(parts):
            return Counter((start[s[end]], s[end] == 4) for s in parts)
        assert marginal(aa) == marginal(bb)
    completions = defaultdict(list)
    for p in permutations(range(7)):
        if profiles(p, colors)[:5] == start:
            completions[pieces(p, 5)].append(p)
    assert completions[aa] == [a] and completions[bb] == [b]
    assert profiles(a, colors)[5] != profiles(b, colors)[5]


def check():
    collision()
    comparisons = 0
    for n in range(1, 8):
        truth = []
        for order in permutations(range(n)):
            rank = locations(order)
            path = tuple(rank[i] for i in range(n))
            truth.append(fixed_first(order))
            assert truth[-1] == threshold(path)
        a = sum(truth)
        pairs = 2*a*(factorial(n)-a)
        if n <= 6:
            assert pairs == sum(x != y for x in truth for y in truth)
            comparisons += len(truth)**2
        print("size, true, disagreeing", n, a, pairs)
    print("direct ordered comparisons", comparisons)
    for rich in (False, True):
        merged, broken = map(sum, zip(*(census(n, rich) for n in range(1, 8))))
        print("red bit, equal suffix multisets, marginal failures", rich, merged, broken)
        assert merged > 0
        assert broken > 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
