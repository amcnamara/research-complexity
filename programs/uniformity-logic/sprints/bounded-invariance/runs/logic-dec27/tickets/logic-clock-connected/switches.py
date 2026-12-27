"""Check the connected switches and the odd length threshold, without logic."""
from collections import Counter, deque
from itertools import combinations, permutations


def graphs(n):
    # One copy of each simple connected subcubic graph up to five vertices.
    edges = list(combinations(range(n), 2))
    labelings = list(permutations(range(n)))
    seen = set()
    for bits in range(1 << len(edges)):
        if bits in seen:
            continue
        g = [set() for _ in range(n)]
        for i, (x, y) in enumerate(edges):
            if bits >> i & 1:
                g[x].add(y)
                g[y].add(x)
        if max(map(len, g)) > 3 or len(distances(g, 0)) != n:
            continue
        for p in labelings:
            seen.add(sum(1 << i for i, (x, y) in enumerate(edges) if p[y] in g[p[x]]))
        yield g


def distances(g, x, radius=None):
    d = {x: 0}
    queue = deque([x])
    while queue:
        v = queue.popleft()
        if d[v] == radius:
            continue
        for y in g[v]:
            if y not in d:
                d[y] = d[v]+1
                queue.append(y)
    return d


def cycle(n, extra=()):
    g = [{(i-1) % n, (i+1) % n} for i in range(n)]
    for i in extra:
        g[i].add(len(g))
        g.append({i})
    return g


def ball(g, x, r):
    d = distances(g, x, r)
    return {y: g[y] & d.keys() for y in d}


def same(g, x, h, y):
    # Rooted induced isomorphism on the two balls by backtracking.
    if len(g) != len(h) or len(g[x]) != len(h[y]):
        return False
    matched = {x: y}
    rest = [v for v in g if v != x]

    def extend(i):
        if i == len(rest):
            return True
        a = rest[i]
        for b in h:
            if b in matched.values() or len(g[a]) != len(h[b]):
                continue
            if all((p in g[a]) == (q in h[b]) for p, q in matched.items()):
                matched[a] = b
                if extend(i+1):
                    return True
                del matched[a]
        return False

    return extend(0)


def remove(g, a, b):
    h = [row.copy() for row in g]
    h[a].remove(b)
    h[b].remove(a)
    return h


def types(g, a, b, r):
    h = remove(g, a, b)
    return (ball(h, a, r), a), (ball(h, b, r), b)


def agree(first, second):
    return all(same(*u, *v) for u, v in zip(first, second))


def join(g, e, h, f):
    a, b = e
    c, d = f
    n = len(g)
    out = remove(g, a, b) + [{n+x for x in row} for row in remove(h, c, d)]
    for i, j in ((a, n+d), (n+c, b)):
        out[i].add(j)
        out[j].add(i)
    return out, (a, n+d)


def legal(g, a, b, cutoff):
    dist = distances(remove(g, a, b), a)
    return b in dist and dist[b] >= cutoff


def test_join(r, cases):
    count = Counter()
    d = 2*r+1
    sample = list(cases)
    for n in range(d, d+5):
        for extra in ((), (1,), (n-1,), (0, 2)):
            sample.append((cycle(n, extra), (0, 1)))
    selected = [(g, e, types(g, *e, r)) for g, e in sample if legal(g, *e, d)]
    for i, (g, e, key) in enumerate(selected):
        for h, f, other in selected[i:]:
            if not agree(key, other):
                continue
            new, edge = join(g, e, h, f)
            assert len(distances(new, 0)) == len(new)
            assert legal(new, *edge, d)
            assert agree(types(new, *edge, r), key)
            for orig, start in ((g, 0), (h, len(g))):
                for x in range(len(orig)):
                    assert same(ball(orig, x, r), x, ball(new, start+x, r), start+x)
                    count["balls"] += 1
            count["pairs"] += 1
            count["unequal sizes"] += len(g) != len(h)
    assert count["unequal sizes"]
    # Lower the cutoff by one. The boundary edge of the old ball goes missing.
    a = cycle(d)
    b, _ = join(a, (0, 1), a, (0, 1))
    assert legal(a, 0, 1, d-1) and not legal(a, 0, 1, d)
    assert not same(ball(a, 0, r), 0, ball(b, 0, r), 0)
    if r >= 2:
        a, h = cycle(d+1), cycle(d+1, (1,))
        b, _ = join(a, (0, 1), h, (0, 1))
        assert not same(ball(a, 0, r), 0, ball(b, 0, r), 0)
    print("radius", r, dict(count))


def test_covers(g):
    # All edge switches, with no choice of spanning tree or gauge.
    n = len(g)
    edges = [(x, y) for x in range(n) for y in g[x] if x < y]
    count = Counter()
    for bits in range(1 << len(edges)):
        h = [set() for _ in range(2*n)]
        for i, (x, y) in enumerate(edges):
            for sheet in (0, 1):
                a = x + n*sheet
                b = y + n*(sheet ^ ((bits >> i) & 1))
                h[a].add(b)
                h[b].add(a)
        # A shortest path between different lifts is a shortest walk
        # switching sheets. Compare independently to the induced balls.
        first = min(distances(h, x).get(x+n, 2*n+1) for x in range(n))
        count["covers"] += 1
        count["connected"] += first <= 2*n
        for r in (1, 2):
            preserved = True
            for x in range(n):
                base, lift = ball(g, x, r), ball(h, x, r)
                if (len(base) != len(lift) or set(base) != {i % n for i in lift}
                        or any(base[i % n] != {j % n for j in adj}
                               for i, adj in lift.items())):
                    preserved = False
                    break
            assert preserved == (first == 2*n+1 or first > 2*r+1)
            count["connected preserving at "+str(r)] += first <= 2*n and preserved
    return count


if __name__ == "__main__":
    cases, total = [], Counter()
    for n in range(1, 6):
        for g in graphs(n):
            total["bases"] += 1
            total.update(test_covers(g))
            cases.extend((g, (x, y)) for x, row in enumerate(g) for y in row)
    print(dict(total))
    for radius in (1, 2, 3, 4):
        test_join(radius, cases)
