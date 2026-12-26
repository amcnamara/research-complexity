"""Exact small checks for the slice calculation and a fixed Benes network."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial, prod


def route(p):
    """Output i wants input p[i]. Return the input labels after each row."""
    m = len(p)
    if m == 2:
        return [p]
    inv = [None]*m
    for i, x in enumerate(p):
        inv[x] = i
    color = [-1]*m
    for x in range(m):
        if color[x] != -1:
            continue
        color[x] = 0
        stack = [x]
        while stack:
            u = stack.pop()
            for v in (u ^ 1, p[inv[u] ^ 1]):
                if color[v] == -1:
                    color[v] = 1-color[u]
                    stack.append(v)
                assert color[v] != color[u]
    starts = [tuple(i+(color[i] != c) for i in range(0, m, 2)) for c in range(2)]
    halves = []
    for c in range(2):
        sub = tuple(p[i+(color[p[i]] != c)]//2 for i in range(0, m, 2))
        halves.append([tuple(starts[c][j] for j in level) for level in route(sub)])
    return [starts[0]+starts[1]]+[a+b for a, b in zip(*halves)]+[p]


def ports(m):
    """Fixed pairs of input and output positions, independent of requested routing."""
    if m == 2:
        return [[(0, 1, 0, 1)]]
    h = m//2
    first = [(2*i, 2*i+1, i, i+h) for i in range(h)]
    middle = [row+[tuple(i+h for i in gate) for gate in row] for row in ports(h)]
    return [first]+middle+[[(c, d, a, b) for a, b, c, d in first]]


def subsets(m, j):
    return [sum(1 << x for x in s) for s in combinations(range(m), j)]


def fall(z, j):
    return prod(z-i for i in range(j))


def kernel(m, z, j, x, y):
    """Build U from the projection matrix in subset coordinates."""
    cols = subsets(m, j)
    h = len(cols)-(comb(m, j-1) if j else 0)
    f = [0]*j+[F(h, len(cols))]
    for r in reversed(range(j)):
        f[r] = -f[r+1]*F(j-r, m-2*j+1+r)
    u = sum(f[(s & t).bit_count()] for s in cols if s & x == s
            for t in cols if t & y == t)
    return u*F(fall(m, 2*j), fall(z, j)*fall(m-z, j))


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def decompose():
    for m, z in [(4, 2), (5, 2), (6, 3), (8, 2)]:
        layer = subsets(m, z)
        size = len(layer)
        ks = [[[kernel(m, z, j, x, y) for y in layer] for x in layer]
              for j in range(z+1)]
        for i in range(z+1):
            for j in range(z+1):
                assert multiply(ks[i], ks[j]) == [
                    [size*a*int(i == j) for a in row] for row in ks[i]]
        for i, x in enumerate(layer):
            for j, y in enumerate(layer):
                assert sum(k[i][j] for k in ks) == size*int(x == y)
        for a in range(m+1):
            for b in range(m+1):
                for j in range(1, z+1):
                    assert sum(kernel(m, z, j, x, (1 << b)-1)
                               for x in subsets(m, a)) == 0
        print("orthogonal kernels, delta and off-slice normalization", m, z)


def routing():
    for m in (2, 4, 8):
        layers = ports(m)
        assert len(layers) == 2*m.bit_length()-3
        for p in permutations(range(m)):
            path = route(p)
            prev = tuple(range(m))
            for level, wiring in zip(path, layers, strict=True):
                for a, b, c, d in wiring:
                    assert {prev[a], prev[b]} == {level[c], level[d]}
                prev = level
            assert prev == p
        print("fixed network permutations", m, factorial(m))


def observed():
    m, z = 4, 2
    layer = subsets(m, z)
    size = len(layer)
    tail = [[kernel(m, z, 2, x, y) for y in layer] for x in layer]
    # Arbitrary signs on the intermediate wire before the last switch layer.
    ops = [[[0]*size for _ in layer] for _ in range(m)]
    orbit = defaultdict(int)
    for p in permutations(range(m)):
        row = route(p)[-2]
        for i, x in enumerate(layer):
            out = sum(((x >> src) & 1) << pos for pos, src in enumerate(p))
            t = layer.index(out)
            orbit[i, t] += 1
            for k in range(m):
                ops[k][i][t] += 1-2*((x >> row[k]) & 1)
    assert all(orbit[i, t]*size == factorial(m) for i in range(size) for t in range(size))
    ops = [[[F(a, factorial(m)) for a in row] for row in op] for op in ops]
    leak = []
    for depth in range(1, 4):
        costs = []
        for op in ops:
            b = tail
            for _ in range(depth):
                b = multiply(op, b)
            costs.append(max(abs(a) for row in b for a in row))
        leak.append(max(costs))
    print("discarded degree two with one sign at each routing", leak)
    assert leak[0] > 0


if __name__ == "__main__":
    decompose()
    routing()
    observed()
