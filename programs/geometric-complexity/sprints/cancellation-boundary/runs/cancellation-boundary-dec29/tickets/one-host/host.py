"""Print the ordered host input to the two geometric constructions, or audit it.

Vertices are one-based grid points g, directed bits a, and prefixes s (time
starts at zero). A path also specifies the new edge by its first and last
vertices. The singleton order is 'bits', the pair order is 'products'.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations, pairwise, product
import json


def labels(n):
    return range(1, n + 1)


def row(n, i):
    return [('a', i, j) for j in labels(n) if j != i]


def grid(i, j):
    return 'g', i, j


def prefix(i, t):
    return 's', i, t


def generate(n):
    if n < 4 or n % 2:
        raise ValueError("expected even order at least four")
    points = [grid(i, j) for i, j in product(labels(n), repeat=2)]
    tree = [(grid(i, j - 1), grid(i, j))
            for i in labels(n) for j in range(2, n + 1)]
    tree.extend((grid(i - 1, 1), grid(i, 1)) for i in range(2, n + 1))
    squares = [(grid(i - 1, j), grid(i - 1, j - 1), grid(i, j - 1), grid(i, j))
               for j in range(2, n + 1) for i in range(2, n + 1)]
    cell = {}
    products = []

    def measure(u, v):
        a, b = cell[u], cell[v]
        path = [u, a]
        if a[1] != b[1] and a[2] != b[2]:
            assert u[1] == v[1]
            path.append(grid(u[1], u[1]))
        if a != b:
            path.append(b)
        products.append((*path, v))

    for i in labels(n):
        prev = None
        for t, a in enumerate(row(n, i), 1):
            g = grid(*sorted((i, a[2])))
            if t == 1:
                cell[prefix(i, 0)] = g
            cell[a] = cell[prefix(i, t)] = g
            left, right = prefix(i, t - 1), prefix(i, t)
            measure(left, a)
            measure(left, right)
            measure(a, right)
            if prev is not None:
                measure(prev, a)
            prev = a
    for i, j in combinations(labels(n), 2):
        measure(('a', i, j), ('a', j, i))
    tree.extend((g, key) for key, g in cell.items())
    return dict(n=n, grid=points, bits=list(cell), tree=tree, squares=squares,
                products=products)


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def audit(h):
    n = h['n']
    N = labels(n)
    grid_set = {('g', i, j) for i in N for j in N}
    assert len(h['grid']) == n*n and set(h['grid']) == grid_set
    # Reconstruct the dictionary from index formulae, without using the printer.
    expected = set()
    location = {}
    for i in N:
        for t in range(1, n):
            j = t + (t >= i)
            a = ('a', i, j)
            prev, post = ('s', i, t - 1), ('s', i, t)
            g = ('g', min(i, j), max(i, j))
            location[a] = location[post] = g
            if t == 1:
                location[prev] = g
            else:
                expected.add(edge(('a', i, t - 1 + (t - 1 >= i)), a))
            expected.update(edge(u, v) for u, v in combinations((prev, a, post), 2))
            if j < i:
                expected.add(edge(('a', j, i), a))
    assert len(h['bits']) == len(location) and set(h['bits']) == set(location)
    assert len(expected) == (9*n*n - 11*n)//2
    assert len(location) + len(expected) == 13*n*(n-1)//2
    graph = defaultdict(set)
    load = Counter()

    def insert(u, v, count):
        assert u != v and v not in graph[u]
        graph[u].add(v)
        graph[v].add(u)
        load[edge(u, v)] += count

    vertices = grid_set | set(location)
    assert len(vertices) == 3*n*n - n
    assert len(h['tree']) == len(vertices) - 1
    for u, v in h['tree']:
        insert(u, v, 1)
    seen = {('g', 1, 1)}
    stack = list(seen)
    while stack:
        for u in graph[stack.pop()]:
            if u not in seen:
                stack.append(u)
                seen.add(u)
    assert seen == vertices
    assert all(graph[v] == {g} for v, g in location.items())
    assert max(Counter(location.values()).values()) == 6

    def replay(path, strands):
        assert 3 <= len(path) <= 5 and len(set(path)) == len(path)
        for u, v in pairwise(path):
            assert v in graph[u], ("missing earlier edge", path, u, v)
            load[edge(u, v)] += 1
        insert(path[0], path[-1], strands)

    for path in h['squares']:
        assert len(path) == 4 and set(path) <= grid_set
        replay(path, 1)
    for _, i, j in grid_set:
        assert graph['g', i, j] & grid_set == {
            ('g', u, v) for u, v in [(i+1,j), (i-1,j), (i,j+1), (i,j-1)]
            if u in N and v in N
        }
    assert len(h['squares']) == (n-1)**2
    hist = Counter()
    for path in h['products']:
        u, v = path[0], path[-1]
        e = edge(u, v)
        assert e in expected
        expected.remove(e)
        assert set(path[1:-1]) <= grid_set
        if len(path) == 5:
            assert u[1] == v[1] and path[2] == grid(u[1], u[1])
        hist[len(path)-1] += 1
        replay(path, 3)  # surgery circle plus two distinct reading arcs
    assert not expected and set(graph) == vertices
    assert hist == {2: (3*n*n+n)//2, 3: 3*(n-1)*(n-2), 4: 3*(n-2)}
    assert max(map(len, graph.values())) == len(graph[grid(1, 2)]) == 9
    assert max(len(graph[v]) for v in location) == 6
    assert max(load.values()) == 6
    return (len(graph), len(load), len(location) + len(h['products']),
            sum(k*v for k, v in hist.items()) + 3*len(h['squares']))


def tests():
    print("n vertices edges marks earlier_steps")
    for n in (4, 6, 8, 22, 44, 88):
        h = generate(n)
        print(n, *audit(h))
    h = generate(4)
    for key, faulty in [
        ('squares', h['squares'][::-1]),
        ('tree', h['tree'][:-1]),
        ('products', h['products'] + [h['products'][0]]),
        ('products', h['products'][1:]),
        ('products', [p[:2] + p[3:] if len(p) == 5 else p for p in h['products']]),
    ]:
        try:
            audit({**h, key: faulty})
        except AssertionError:
            continue
        raise AssertionError(f"accepted defective {key}")
    print("five defective inputs rejected")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int, nargs="?")
    args = parser.parse_args()
    if args.order is None:
        tests()
    else:
        data = generate(args.order)
        audit(data)
        print(json.dumps(data, separators=(',', ':')))
