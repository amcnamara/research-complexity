"""Check shortest balanced automaton paths and degree-two examples."""
from itertools import combinations, product
from math import inf


def minimum(n, edges):
    best = [[0 if i == j else inf for j in range(n)] for i in range(n)]
    pairs = [(i, p, q, r) for i, s, p in edges for q, t, r in edges if s == -t]
    for _ in range(n*n):
        new = [row[:] for row in best]
        for i, p, q, r in pairs:
            if best[p][q] < inf:
                for j, v in enumerate(best[r]):
                    new[i][j] = min(new[i][j], 2+best[p][q]+v)
        if new == best:
            break
        best = new
    return best


def direct(n, edges, length):
    # Walks with a signed sum, using no grammar.
    at = {(i, i, 0) for i in range(n)}
    for _ in range(length+1):
        yield {(i, j) for i, j, delta in at if delta == 0}
        at = {(i, w, delta+s) for i, j, delta in at for v, s, w in edges if j == v}


def machines():
    cases = largest = 0
    for n in range(1, 4):
        for delta in product(range(n+1), repeat=2*n):
            edges = [(i//2, 2*(i % 2)-1, j) for i, j in enumerate(delta) if j < n]
            via = minimum(n, edges)
            actual = [[inf]*n for _ in range(n)]
            for length, endpoints in enumerate(direct(n, edges, 16)):
                for i, j in endpoints:
                    actual[i][j] = min(actual[i][j], length)
            assert via == actual
            largest = max(largest, max(v for row in via for v in row if v < inf))
            cases += 1
    print("partial deterministic automata", cases, "largest finite shortest length", largest)


def by_blocks(specs):
    # Positive concatenation of nonempty block languages. Each block is
    # (sign of single vertex, or a prefix, optional starred sign, suffix).
    edges, free = [], 2
    for prefix, star, suffix in specs:
        letters = prefix + suffix
        assert letters
        path = [0]+list(range(free, free+len(letters)-1))+[1]
        free += len(letters)-1
        for i, sym in enumerate(letters):
            edges.append((path[i], sym, path[i+1]))
        if star:
            s = path[len(prefix)]
            edges.append((s, star, s))
    edges += [(1, sign, w) for v, sign, w in edges if v == 0]
    return free, edges


def automata(degree):
    # Tests: first is isolated, has one neighbor, has two, lies in a
    # triangle. For degree two use internal path positions and cycle blocks.
    pos = ((1,), 0, ())
    neg = ((-1,), 0, ())
    nn = ((-1,), 0, (-1,))
    pp = ((1,), 0, (1,))
    if degree == 0:
        layouts = [[pos], [neg], [neg], [neg]]
    elif degree == 1:
        layouts = [[pos, nn], [neg, pp], [neg, nn], [neg, nn]]
    else:
        layouts = [[pos, ((-1,), -1, (-1,))],
                   [neg, ((1,), -1, (1,)), ((-1, -1), -1, (-1,))],
                   [neg, ((-1,), 1, (-1,)), ((1, 1), 1, (1,))],
                   [neg, ((1, 1, 1), 0, ())]]
    return list(map(by_blocks, layouts))


def graph_controls():
    through = 6
    by_size = {delta: [set() for _ in range(4)] for delta in range(3)}
    checked = 0
    for n in range(1, through+1):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            adj = [set() for _ in range(n)]
            for i, (u, v) in enumerate(edges):
                if mask >> i & 1:
                    adj[u].add(v)
                    adj[v].add(u)
            degree = max(map(len, adj))
            if degree > 2:
                continue
            checked += 1
            counts = [sum(len(a) == d for a in adj) for d in (0, 1, 2)]
            counts.append(sum(any(adj[v] & a for v in a) for a in adj))
            for i, b in enumerate(counts):
                if 2*b == n:
                    for d in range(degree, 3):
                        by_size[d][i].add(n)
    for degree in range(3):
        minima = []
        for i, (n, edges) in enumerate(automata(degree)):
            sizes = {j for j, reach in enumerate(direct(n, edges, through)) if (0, 1) in reach}
            assert sizes == by_size[degree][i]
            m = minimum(n, edges)[0][1]
            assert m == min(sizes, default=inf)
            minima.append(m)
        print("degree", degree, "first sizes", minima)
    print("labelled graphs of maximum degree at most two", checked)


if __name__ == "__main__":
    machines()
    graph_controls()
