"""Controls for the moment comparison. No expansion of the full sentence."""
from collections import Counter, deque
from itertools import product
from math import comb, factorial, perm


def make(bits):
    d = len(bits)
    last = 7*d + 5
    start = 5*d + 4
    g = [set() for _ in range(8*d + 6)]
    for a, b in ([(i, i+1) for i in range(last)]
                 + [(start + 2*i + bit, last + 1 + i) for i, bit in enumerate(bits)]):
        g[a].add(b)
        g[b].add(a)
    return g, last, start


def features(g, root):
    """Exact distance and height in the outward-directed layering."""
    order = []
    q = deque([root])
    dist = {root: 0}
    while q:
        v = q.popleft()
        order.append(v)
        for u in g[v]:
            if u not in dist:
                dist[u] = dist[v] + 1
                q.append(u)
    height = {}
    for v in reversed(order):
        height[v] = max((1 + height[u] for u in g[v] if dist[u] == dist[v]+1),
                        default=0)
    return [(dist[v], height[v]) for v in range(len(g))]


def isolate(g, root, last):
    # Name the root and all internal spine vertices, then their outward leaves.
    key = features(g, root)
    counts = Counter(key)
    named = {root, *range(1, last)}
    assert all(counts[key[v]] == 1 for v in named)
    for v in set(range(len(g))) - named:
        parent, = g[v]
        assert parent in named
        assert [u for u in g[parent] if key[u] == key[v]] == [v]
    return key


def test(d):
    n = 8*d + 6
    half = n//2
    diff = Counter()
    tests = 0
    spines = set()
    for bits in product(range(2), repeat=d):
        g, last, start = make(bits)
        assert len(g) == n and max(map(len, g)) == 3
        spine = tuple(len(g[i]) for i in range(last+1))
        assert spine not in spines and spine[::-1] not in spines and spine != spine[::-1]
        spines.add(spine)
        roots = [i for i in range(start) if 2*i != last]
        weight = sum(bits)
        assert len(roots) >= half + d
        for i in roots:
            isolate(g, i, last)
            tests += 1
        # Signed difference, ignoring a common n! across rigid labelled copies.
        diff[half + weight] += (-1)**weight
        diff[0] -= (-1)**weight
    assert diff[half] == 1 and diff[0] == 0
    for j in range(d):
        for a in range(j+1):
            assert sum(c * perm(b, a) * perm(n-b, j-a) for b, c in diff.items()) == 0
    assert sum(c * perm(b, d) for b, c in diff.items()) == (-1)**d * factorial(d)
    # Invert all factorial moments and interpolate at integers.
    moments = [sum(c * comb(b, j) for b, c in diff.items()) for j in range(n+1)]
    values = [sum(c * x**b for b, c in diff.items()) for x in range(n+1)]
    for j in range(n+1):
        assert sum((-1)**(k-j)*comb(k, j)*moments[k]
                   for k in range(j, n+1)) == diff[j]
    # Lagrange basis, denominators cleared by n!.
    total = [0]*(n+1)
    for i, y in enumerate(values):
        poly = [(-1)**(n-i)*comb(n, i)*y]
        for j in range(n+1):
            if i != j:
                poly = [x-j*z for x, z in zip([0]+poly, poly+[0])]
        total = [x+z for x, z in zip(total, poly)]
    assert total == [factorial(n)*diff[b] for b in range(n+1)]
    return tests


if __name__ == "__main__":
    print(sum(test(d) for d in range(1, 9)), "pointed combs, d = 1 through 8")
