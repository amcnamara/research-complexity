"""Independent finite checks of claims in the WIDTH lateral notes. Python 3."""
from collections import Counter
from functools import lru_cache

from patterns import edges, edgelist, examples, pattern, ring
from tiles import cycles, local_tests


# Independent of the hand compression into U, P and the support of rows.
# Each stage interns equality classes jointly across *all* examples.
classes = [{}, {}, {}]


def pad(g, isolates, live=23):
    assert all(g)
    result = list(g)
    while len(result) < live:
        i = len(result)
        result += [{i+1}, {i}]
    return result + [set() for _ in range(isolates)]


def support(g, mark):
    t = [int(v == mark) for v in range(len(g))]
    for table in classes:
        pop = Counter(t)
        nxt = []
        for x, nbrs in enumerate(g):
            hits = Counter(t[y] for y in nbrs)
            miss = frozenset(j for j in pop if pop[j] > hits[j]+(t[x] == j))
            key = t[x], frozenset(hits), miss
            nxt.append(table.setdefault(key, len(table)))
        t = nxt
    return frozenset(t)


def compare_labels():
    known = {}
    checked = 0
    for name, g in examples().items():
        for z in range(5):
            old, new = pad(g, z), pad(g, z, 32)
            yes = 0
            for r in range(len(g)):
                label = pattern(g, r)
                if label is None:
                    continue
                signature = support(old, r)
                assert signature == support(new, r)
                key = label, min(z, 3)
                assert known.setdefault(key, signature) == signature
                yes += int(label == name)
                checked += 1
            assert 2*yes > len(g)
    # A second family, with unequal ambient degrees allowed.
    for n in range(7, 14):
        for cuts in ((), ((0, 3),), ((0, 3), (2, 5)), ((0, 4), (1, 5))):
            g = ring(n, *cuts)
            for x in range(n):
                label = pattern(g, x)
                if (label, 0) in known:
                    assert support(pad(g, 0), x) == known[label, 0]
                    checked += 1
    print("direct pattern and cap comparisons", checked, "keys", len(known))


def triangle_test():
    # Expand one side of K_3,3 to triangles. Also test a degree-two
    # junction controlling whether a first-layer branch has two children.
    def example():
        return edges(12, [(3*i+j, 3*i+(j+1)%3)
                          for i in range(3) for j in range(3)] +
                     [(3*i+j, 9+j) for i in range(3) for j in range(3)])

    def focal(nchildren, pentagon):
        # r,a,d,s,t,z,v,w = 0,...,7. Give every child an edge into
        # layer three and use one lateral edge between branches.
        pairs = [(0,1), (1,2), (2,0), (0,3), (1,4), (2,5), (3,6)]
        if nchildren == 2:
            pairs.append((3,7))
            if pentagon:
                pairs.append((5,7))
        k = 6+nchildren
        return edges(3*k-8, pairs+[(i, i+k-4) for i in range(4,k)]+[(k,k+2)]
                     + [(i, i+k-4) for i in range(k,2*k-4)])

    g = example()
    for i in range(5):
        tag = support(pad(g, i), 0)
        assert all(support(pad(g, i), r) == tag and local_tests(g, r)[2]
                   for r in range(9))
        for nc in (1, 2):
            h = focal(nc, False)
            assert support(pad(h, i), 0) == tag and local_tests(h, 0)[2]
        h = focal(2, True)
        assert support(pad(h, i), 0) != tag and local_tests(h, 0)[2]
    print("triangle majority", 9, len(g), "pentagon control distinguished")


def maps():
    # Enumerate ports of the four explicitly drawn configurations.
    for label, paths, blocks, extra in [
        ("separate", ["sABCt", "zDEFt"], ["AB", "sC", "Uwt", "zF", "DE"], []),
        ("two", ["sApqt", "zDpqt"], ["swA", "UzpD", "tq"], []),
        ("one", ["sABpt", "zDEpt"], ["Uszp", "AB", "DE", "wt"], []),
        ("augmented", ["sABpt", "zDEpt"], ["tpB", "UszwADEx", "hk"],
         ["AxD", "whkx"]),
    ]:
        words = ["UswzU", "Ut"] + paths + extra
        g = {v: set() for v in ''.join(words)}
        for word in words:
            for u, v in zip(word, word[1:]):
                g[u].add(v)
                g[v].add(u)
        f = {x: i for i, block in enumerate(blocks) for x in block}
        assert f.keys() == g.keys() and sum(map(len, blocks)) == len(g)
        def imgs(x):
            return {f[v] for v in g[x] if f[v] != f[x]}
        ports = []
        adj = []
        for i, block in enumerate(blocks):
            adj.append(set().union(*(imgs(x) for x in block)))
            ports.append(sum(3 - len(g[x]) for x in block))
            assert len(adj[i]) + ports[i] <= 3
        assert sum(map(len, adj)) == 2*(len(blocks)-1)
        for x in g:
            assert 2 <= len(g[x]) <= 3
            if any(f[x] == f[v] for v in g[x]):
                continue
            if (label == "one" and x in "wt") or (label == "separate" and x in "sz"):
                continue  # Separate terminal argument in paired.md.
            i = f[x]
            assert imgs(x) == adj[i] and 3-len(g[x]) == ports[i]
        print("paired", label, len(f), "ports", ports)


def split_test():
    # A hexagon and a heptagon have an edge in common.
    base = [(i, (i+1) % 6) for i in range(6)]
    base += [(1, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 0)]
    for leafy in [False, True]:
        g = edges(11+int(leafy), base+([(2, 11)] if leafy else []))
        n = len(g)
        h = edges(2*n, [(x+n*i, y+n*(i ^ ((x, y) == (2, 3))))
                       for x, y in edgelist(g) for i in (0, 1)])
        assert local_tests(g, 0) == (False, True, True)
        assert local_tests(h, 0) == (False, leafy, True)
        for z in range(5):
            assert (support(pad(g, z), 0) == support(pad(h, z), 0)) == leafy
        print("leaf and residual row", leafy, local_tests(h, 0))


def strip(m, closed=False):
    # Rungs use ports 0,1 of each five-vertex cell. The two side lengths
    # between successive rungs are 2 and 3. The open ends have distinct tags.
    n = 5*m
    pairs = [(5*i, 5*i+1) for i in range(m)]
    for i in range(m):
        a = 5*i
        b = (a+5) % n if closed else a+5
        pairs += [(a, a+2), (a+2, b), (a+1, a+3), (a+3, a+4), (a+4, b+1)]
    if not closed:
        pairs += [(n, n+1), (0, n+2), (n+1, n+3), (n+3, n+4)]
        n += 5
    return edges(n, pairs)


def strip_check():
    for m in (20, 33, 57):
        g = strip(m)
        # The first five and the last five cells, final rung and end tags
        # correspond to the shorter open strip. All other cells go to rings.
        sizes = [4]*((m-10)//4)
        sizes[-1] += (m-10)%4
        parts = [strip(10)] + [strip(t, True) for t in sizes]
        ids = [list(range(25)) + list(range(5*(m-5), len(g)))]
        start = 25
        for t in sizes:
            ids.append(list(range(start, start+5*t)))
            start += 5*t
        h = edges(len(g), [(lab[x], lab[y]) for part, lab in zip(parts, ids)
                           for x, y in edgelist(part)])
        assert all(len(a) == len(b) for a, b in zip(g, h))
        assert all(len(c) == 7 for graph in (g, h) for c in cycles(graph, 7))
        for r in range(len(g)):
            assert support(g, r) == support(h, r)
            assert local_tests(g, r) == local_tests(h, r)
        print("shared strip", m, len(g), max(map(len, parts)))


def trace_check():
    # Use local port numbers at both ends. Fixed edges include a loop,
    # free edges include parallel edges and a loop. Distinct free letters
    # are used only by the comparison calculation, not the local test.
    ports = [[], [], []]
    for u, v, letter in [(0, 0, 0), (0, 1, 0), (1, 2, 0),
                         (0, 2, 1), (0, 2, 2), (1, 1, 3)]:
        a = len(ports[u])
        b = len(ports[v]) + int(u == v)
        ports[u].append((v, b, letter))
        ports[v].append((u, a, -letter))

    @lru_cache(None)
    def forced(start, trace):
        if not trace:
            return True
        for i, (u, a, b, fixed) in enumerate(trace):
            if fixed:
                w = u
                for j in range(i, len(trace)):
                    _, p, back, marked = trace[j]
                    v, rev, symbol = ports[w][p]
                    if not marked or symbol or rev != back:
                        break
                    w = v
                    if w == u and forced(start, trace[:i]+trace[j+1:]):
                        return True
            elif i+1 < len(trace):
                _, p, back, marked = trace[i+1]
                if not marked and (p, back) == (b, a):
                    if forced(start, trace[:i]+trace[i+2:]):
                        return True
        return False

    def walk(start, u, trace, word):
        result = Counter()
        if trace:
            actual = u == start and not word
            assert forced(start, trace) == actual
            result[actual] += 1
        if len(trace) < 7:
            for a, (v, b, x) in enumerate(ports[u]):
                w = word
                if x:
                    w = word[:-1] if word and word[-1] == -x else word+(x,)
                result += walk(start, v, trace+((u, a, b, x == 0),), w)
        return result

    for start in range(3):
        ans = walk(start, start, (), ())
        forced.cache_clear()
        print("trace", start, sum(ans.values()), ans[True])


if __name__ == "__main__":
    compare_labels()
    triangle_test()
    maps()
    split_test()
    strip_check()
    trace_check()
