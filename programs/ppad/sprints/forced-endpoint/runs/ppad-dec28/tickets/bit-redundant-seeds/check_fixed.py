"""Check the XOR identity and both marking cases on reciprocal toy prints."""
from functools import reduce
from itertools import combinations, permutations
from operator import xor
from random import Random

def table(nv, edges):
    s, p = list(range(nv)), list(range(nv))
    for x, y in edges:
        assert x != y and s[x] == x and p[y] == y
        s[x], p[y] = y, x
    starts = {i for i in range(nv) if s[i] != i == p[i]}
    stops = {i for i in range(nv) if s[i] == i != p[i]}
    assert reduce(xor, (i ^ s[i] for i in range(nv)), 0) == reduce(xor, starts | stops, 0)
    return s, p, starts, stops

def partial():
    total = 0
    for nv in range(1, 7):
        for h in range(nv+1):
            for left in combinations(range(nv), h):
                for right in permutations(range(nv), h):
                    if all(x != y for x, y in zip(left, right)):
                        table(nv, zip(left, right))
                        total += 1
    return total

def filled():
    # Four fields with one bit in each and a parity of four positions per bit.
    # The threshold 1 is chosen to exercise both branches at this toy width.
    rng = Random(110)
    nv = 16
    words = [[z for z in range(16) if z.bit_count() % 2 == i] for i in (0, 1)]
    def address(i):
        return sum(rng.choice(words[(i >> j) & 1]) << (4*j) for j in range(4))
    def random_graph(starts, stops):
        other = list(set(range(nv)) - set(starts) - set(stops))
        rng.shuffle(other)
        rng.shuffle(stops)
        edges = []
        for x, y in zip(starts, stops):
            path = [x] + [other.pop() for _ in range(rng.randrange(len(other)+1))] + [y]
            edges.extend(zip(path, path[1:]))
        if len(other) >= 2:
            edges.extend(zip(other, other[1:]+other[:1]))
        s, p, a, b = table(nv, edges)
        assert a == set(starts) and b == set(stops)
        return [(address(i), address(j)) for i, j in zip(s, p)]
    near = far = 0
    for t, r, u in permutations(range(8, 16), 3):
        x = random_graph([0], [t])
        y = random_graph([0], [r])
        red = random_graph([0, u], [t, r])
        d = (t ^ r).bit_count()
        changed = sum((a[0] ^ b[0]).bit_count() for a, b in zip(x, y))
        assert changed >= d
        if d <= 1:
            near += 1
            assert x[r] != red[r] and y[t] != red[t]
        else:
            far += 1
            hits = 0
            for i in range(nv):
                for bit in range(16):
                    flag = 1 << bit
                    if (x[i][0] ^ y[i][0]) & flag:
                        assert ((x[i][0] ^ red[i][0]) | (y[i][0] ^ red[i][0])) & flag
                        hits += 1
            assert hits == changed
    assert near and far
    return near, far

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("partial tables", partial(), "near and far triples", *filled())
