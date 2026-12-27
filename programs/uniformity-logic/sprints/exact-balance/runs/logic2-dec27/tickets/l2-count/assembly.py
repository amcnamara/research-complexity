"""Small independent control of the support sum with no port labels.

Track the numbers of vertices on triangles, on squares and on both.
Enumerate tiny BFS histories without state merging, averaging over sibling
orders. This tests the signed decomposition without implementing a logic.
"""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb, factorial


def graphs(n):
    pairs = list(combinations(range(n), 2))
    for m in range(3*n//2 + 1):
        for es in combinations(pairs, m):
            adj = [set() for _ in range(n)]
            for i, j in es:
                adj[i].add(j)
                adj[j].add(i)
                if max(len(adj[i]), len(adj[j])) > 3:
                    break
            else:
                yield adj, es


def direct(n):
    # Common-neighbour test independent of the cycle list used for the sieve.
    counts = Counter()
    for adj, _ in graphs(n):
        triangles = set()
        squares = set()
        for i, j in combinations(range(n), 2):
            common = len(adj[i] & adj[j])
            if common and j in adj[i]:
                triangles.update((i, j))
            if common >= 2:
                squares.update((i, j))
        counts[len(triangles), len(squares), len(triangles & squares)] += 1
    return counts


def histories(h):
    # Vertices are numbered in discovery order. Fix the root label.
    adj = [set() for _ in range(h)]

    def extend(i, next_id, factor):
        if i == next_id:
            if i == h:
                yield tuple((u, v) for u in range(h) for v in sorted(adj[u]) if u < v), factor
            return
        for end in range(next_id, min(next_id + 3, h)+1):
            free = 3 - len(adj[i]) - (end-next_id)
            available = [j for j in range(i+1, next_id) if len(adj[j]) < 3]
            for size in range(max(0, free-1), free+1):
                for old in combinations(available, size):
                    targets = old + tuple(range(next_id, end))
                    for v in targets:
                        adj[v].add(i)
                        adj[i].add(v)
                    yield from extend(i+1, end, factor*factorial(end-next_id))
                    for v in targets:
                        adj[v].remove(i)
                        adj[i].remove(v)
    if h == 1:
        yield (), 1
    else:
        yield from extend(0, 1, 1)


def small_cycles(h, es):
    """List simple cycles as edge masks. Allow chords."""
    edge = {e: 1 << i for i, e in enumerate(es)}

    def path(seq, mask):
        u = seq[-1]
        if len(seq) >= 3 and seq[1] < u and (seq[0], u) in edge:
            yield mask | edge[seq[0], u], frozenset(seq)
        if len(seq) < 4:
            for v in range(seq[0]+1, h):
                e = tuple(sorted((u, v)))
                if v not in seq and e in edge:
                    yield from path(seq + [v], mask | edge[e])
    for i in range(h):
        yield from path([i], 0)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b, strict=True))


def components(h):
    # Work at common denominator 6^h for sibling-order averaging.
    counts = Counter()
    histories_used = 0
    for es, factor in histories(h):
        cycles = list(small_cycles(h, es))
        covered = 0
        for mask, _ in cycles:
            covered |= mask
        if covered != (1 << len(es)) - 1:
            continue
        histories_used += 1
        # Signed edge difference using every L inside the support A.
        marks = Counter()
        for subset in range(1 << len(es)):
            seen = {3: set(), 4: set()}
            for mask, vs in cycles:
                if not mask & ~subset:
                    seen[len(vs)].update(vs)
            t, s = seen[3], seen[4]
            marks[len(t), len(s), len(t & s)] += (-1)**(len(es)-subset.bit_count())
        # Capacity correction for forbidden second edges.
        degrees = Counter(v for e in es for v in e)
        caps = [3-degrees[i] for i in range(h)]
        can = [(i, j) for i, j in es if caps[i] and caps[j]]
        weights = Counter()
        for k in range(len(can)+1):
            for chosen in combinations(can, k):
                used = {u for e in chosen for u in e}
                if len(used) == 2*k:
                    resid = Counter(a - (i in used) for i, a in enumerate(caps))
                    weights[tuple(resid[j] for j in range(4))] += (-1)**k
        mult, rem = divmod(factorial(h-1) * 6**h, factor)
        assert not rem
        for key, m in marks.items():
            for hist, w in weights.items():
                counts[key + hist] += m*w*mult
    assert all(x % 6**h == 0 for x in counts.values())
    return {k: x // 6**h for k, x in counts.items() if x}, histories_used


@cache
def completions(hist):
    """Number of simple labelled graphs with given upper capacities."""
    if sum(hist[1:]) == 0:
        return 1
    i = max(j for j, x in enumerate(hist) if x)
    rest = list(hist)
    rest[i] -= 1
    count = 0
    for take in product(*(range(min(i, x)+1) for x in rest[1:])):
        if sum(take) > i:
            continue
        left = rest.copy()
        ways = 1
        for j, a in enumerate(take, 1):
            ways *= comb(rest[j], a)
            left[j] -= a
            left[j-1] += a
        count += ways * completions(tuple(left))
    return count


def test():
    parts = {}
    tables = [{(0,)*7: 1}]
    for n in range(1, 7):
        parts[n], used = components(n)
        table = Counter()
        for h in range(1, n+1):
            for a, x in parts[h].items():
                for b, y in tables[n-h].items():
                    table[add(a, b)] += comb(n-1, h-1)*x*y
        tables.append(table)
        count = Counter()
        for data, z in table.items():
            count[data[:3]] += z*completions(data[3:])
        assert count == direct(n), (n, count - direct(n), direct(n) - count)
        print(n, "histories", used, "graphs", sum(count.values()), "joint bins",
              sum(bool(x) for x in count.values()), "balanced triangle count",
              sum(x for (t, _, _), x in count.items() if t*2 == n))


if __name__ == "__main__":
    test()
