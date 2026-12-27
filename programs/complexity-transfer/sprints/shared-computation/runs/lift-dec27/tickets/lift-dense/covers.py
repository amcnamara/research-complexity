"""Finite rank and girth checks for twofold and cyclic graph covers."""

from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, product
from math import gcd

from networks import rank, transpose


def bits(word):
    while word:
        x = word & -word
        yield x.bit_length() - 1
        word ^= x


def words(matrix):
    """Enumerate an independent list of kernel vectors, for sides of size at most 15."""
    assert len(matrix) <= 15
    basis = []
    for x in range(1 << len(matrix)):
        if all((x & row).bit_count() % 2 == 0 for row in matrix):
            if rank(basis + [x]) > len(basis):
                basis.append(x)
    assert len(basis) == len(matrix) - rank(matrix)
    return basis


def shortest(adj):
    """All shortest cycles by closing shortest paths after deleting one edge."""
    best = len(adj) + 1
    paths = set()
    for i, nb in enumerate(adj):
        for j, edge in nb.items():
            if i >= j:
                continue
            layer = [(i, 0)]
            seen = {i}
            depth = 0
            while layer and depth < best:
                following = []
                depth += 1
                for u, mask in layer:
                    for v, h in adj[u].items():
                        if h == edge or v in seen:
                            continue
                        z = mask | (1 << h)
                        if v == j and depth+1 <= best:
                            if depth+1 < best:
                                best = depth+1
                                paths.clear()
                            paths.add(z | (1 << edge))
                        elif v != j:
                            following.append((v, z))
                layer = following
                seen.update(x for x, _ in layer)
    assert paths and all(c.bit_count() == best for c in paths)
    return best, paths


def twofold(name, a):
    n = len(a)
    assert len({v.bit_count() for v in a + transpose(a)}) == 1
    edges = [(i, j) for i, w in enumerate(a) for j in bits(w)]
    adj = [{} for _ in range(2*n)]
    for h, (i, j) in enumerate(edges):
        adj[i][j+n] = adj[j+n][i] = h
    queue = deque([0])
    seen = {0}
    tree = set()
    while queue:
        u = queue.popleft()
        for v, h in adj[u].items():
            if v not in seen:
                tree.add(h)
                seen.add(v)
                queue.append(v)
    assert len(seen) == 2*n
    chords = sorted(set(range(len(edges))) - tree)
    g, cycles = shortest(adj)
    left, right = words(transpose(a)), words(a)
    b = len(right)
    z = [[sum(1 << h for h, (i, j) in enumerate(edges) if x >> i & 1 and y >> j & 1)
          for y in right] for x in left]
    w = rank(mask for row in z for mask in row)
    stats = Counter()
    for mask in range(1 << len(chords)):
        voltage = sum(1 << chords[h] for h in bits(mask))
        c = [0] * n
        for h in bits(voltage):
            i, j = edges[h]
            c[i] |= 1 << j
        lifted = [row ^ swap ^ (swap << n) for row, swap in zip(a, c)]
        lifted += [((row ^ swap) << n) ^ swap for row, swap in zip(a, c)]
        law = rank(sum(((mask & voltage).bit_count() % 2) << j
                       for j, mask in enumerate(row)) for row in z)
        assert 2*n - rank(lifted) == 2*b - law
        higher = all((voltage & path).bit_count() % 2 for path in cycles)
        stats["doubled"] += law == 0
        stats["higher"] += higher
        stats["both"] += higher and law == 0
    assert stats["doubled"] == 1 << (len(chords) - w)
    print(name, "side, girth, cycles, b, cycle dim, product dim",
          n, g, len(cycles), b, len(chords), w, dict(stats))


def duads():
    pairs = list(combinations(range(6), 2))
    lines = [s for s in combinations(range(15), 3)
             if len(set().union(*(pairs[i] for i in s))) == 6]
    return [sum(1 << i for i in line) for line in lines]


def longer():
    for n in (30, 60, 120):
        a = [sum(1 << ((i+k) % n) for k in (0, 1, 4)) for i in range(n)]
        double = [sum(1 << ((i+k) % n + n*(t ^ ((i % 2) if k == 4 else 0)))
                      for k in (0, 1, 4)) for t in (0, 1) for i in range(n)]
        for ar in (a, double):
            s = len(ar)
            adj = [{} for _ in range(2*s)]
            for h, (x, y) in enumerate((x, j+s) for x, w in enumerate(ar) for j in bits(w)):
                adj[x][y] = adj[y][x] = h
            g, cycles = shortest(adj)
            print("periodic", n, s, g, len(cycles), s-rank(ar))
            assert g == (6 if s == n else 8)
            assert s-rank(ar) == (8 if s > n and n % 60 == 0 else 4)


def cyclic(name, off, blocks):
    """Arbitrary fixed off-diagonal cyclic shifts. Each matching block gets one
    uniform shift shared by all its diagonal copies. The square array 'off'
    records shifts, with None for absent entries and no diagonal."""
    n = len(off)
    width = n // blocks
    assert n == blocks * width
    for q in (2, 3, 4, 6, 8, 12):
        total = 0
        exponential = 0
        for shifts in product(range(q), repeat=blocks):
            matrix = []
            for i, row in enumerate(off):
                for s in range(q):
                    value = 1 << (i*q + (s+shifts[i//width]) % q)
                    for j, k in enumerate(row):
                        if k is not None:
                            value |= 1 << (j*q + (s+k) % q)
                    matrix.append(value)
            b = n*q - rank(matrix)
            total += b
            exponential += 1 << b
        actual = Fraction(total, q**blocks)
        bound = n * Fraction(sum(gcd(q, i) for i in range(q)), q)
        assert actual <= bound
        assert exponential <= sum(1 << (width*gcd(q, i)) for i in range(q))**blocks
        if name == "cycles":
            assert actual == bound / 2
        print(name, q, actual, bound)


if __name__ == "__main__":
    twofold("6-cycle", [3, 6, 5])
    twofold("K33", [7, 7, 7])
    twofold("Fano", [sum(1 << ((i+d) % 7) for d in (0, 1, 3)) for i in range(7)])
    twofold("duads", duads())
    longer()
    cyclic("cycles", [[None, 0], [0, None]], 2)
    cyclic("three blocks", [[None, 1, 3], [2, None, 0], [0, 3, None]], 3)
    cyclic("shared pairs", [[None if i//2 == j//2 else 3*i+j*j for j in range(6)]
                            for i in range(6)], 3)
