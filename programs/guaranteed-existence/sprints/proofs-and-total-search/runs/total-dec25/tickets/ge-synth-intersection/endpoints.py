"""Finite endpoint checks. Run with python3 -B endpoints.py. Standard library only."""
from itertools import product, permutations, combinations


def layer(n):
    # All realizable mutual edge sets between consecutive rows.
    for k in range(n + 1):
        for src in combinations(range(n), k):
            for dst in permutations(range(n), k):
                yield list(zip(src, dst))


def valid_grid(n, edges, last):
    outgoing = {u for u, _ in edges}
    incoming = {v for _, v in edges}
    inactive_root = {0} - outgoing
    active_last = {n*(n-1)+j for j in range(n) if last >> j & 1}
    return inactive_root | active_last | (incoming - outgoing - active_last)


def prefix(n, edges):
    # Vertices 0,...,N-1 in the grid, N,...,2N-1 on the prefix.
    N = n*n
    isolated = set(range(1, N)) - {u for edge in edges for u in edge}
    result = list(edges)
    potential = [n - v//n for v in range(N)] + [n + 2*(N-i) for i in range(N)]
    for v in range(1, N):
        a = N+v-1
        if v in isolated:
            result.extend([(a, v), (v, a+1)])
            potential[v] = potential[a]-1
        else:
            result.append((a, a+1))
    result.append((2*N-1, 0))
    s = list(range(2*N))
    p = s[:]
    for u, v in result:
        assert s[u] == u and p[v] == v and potential[u] > potential[v]
        s[u], p[v] = v, u
    assert p[N] == N and s[N] != N
    # Reconstruct from the local outputs with and without a potential filter.
    assert {(u, v) for u, v in enumerate(s) if p[v] == u} == set(result)
    return set(range(2*N)) - {u for u, _ in result}


def grids(n):
    cases = bad = 0
    for layers in product(tuple(layer(n)), repeat=n-1):
        edges = [(i*n+a, (i+1)*n+b) for i, row in enumerate(layers) for a, b in row]
        sinks = prefix(n, edges)
        raw = set(range(n*n)) - {u for u, _ in edges}
        for last in range(1 << n):
            valid = valid_grid(n, edges, last)
            assert sinks and sinks <= valid
            bad += bool(raw - valid)
            cases += 1
    return cases, bad


def test_ppa(a):
    # Odd charge at vertex 0 of the a-dimensional cube.
    n = 1 << a
    edges = [(u, u+(1 << j)) for u in range(n) for j in range(a) if not (u >> j & 1)]
    for mask in range(1 << len(edges)):
        local = [[] for _ in range(n)]
        degree = [0] * (5*len(edges) + 2)
        seen = set()

        def link(u, v):
            e = (min(u, v), max(u, v))
            assert u != v and e not in seen
            seen.add(e)
            degree[u] += 1
            degree[v] += 1

        link(0, 1)
        local[0].append(1)
        label = {1: 0}
        expected = {0}
        for i, (x, y) in enumerate(edges):
            u = 2 + 5*i
            v, b, c, d = u+1, u+2, u+3, u+4
            label[u], label[v] = x, y
            link(u, v)
            link(b, c)
            link(c, d)
            if mask >> i & 1:
                local[x].append(u)
                local[y].append(v)
                link(d, b)
                expected ^= {x, y}
            else:
                link(u, b)
                link(d, v)
        for ports in local:
            for u, v in zip(ports[::2], ports[1::2]):
                link(u, v)
        assert degree[0] == 1 and all(d in (1, 2) for d in degree)
        assert {label[i] for i in range(1, len(degree)) if degree[i] != 2} == expected
    return 1 << len(edges)


def directed(n):
    # Mutual successor/predecessor pointers including loops. Star is 0.
    cases = old_fails = 0
    for sp in product(range(n), repeat=2*n):
        s, p = sp[:n], sp[n:]
        incoming = [s[p[i]] == i for i in range(n)]
        outgoing = [p[s[i]] == i for i in range(n)]
        valid = [not outgoing[0] or incoming[0]] + [
            not outgoing[i] or not incoming[i] for i in range(1, n)]
        weights = [int(i == 0) + incoming[i] - outgoing[i] for i in range(n)]
        assert sum(weights) == 1 and all(ok or w == 0 for ok, w in zip(valid, weights))
        old = outgoing.count(False) - incoming[1:].count(False)
        assert old == int(not incoming[0])
        old_fails += old != 1
        cases += 1
    return cases, old_fails


if __name__ == "__main__":
    for n in (2, 3):
        print("grid side, (cases, raw failures)", n, grids(n))
        print("PPA dimension, assignments", n, test_ppa(n))
        print("PPAD order, (cases, root-count failures)", n, directed(n))
