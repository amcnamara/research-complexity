"""Finite checks of the tree-sum review. Python 3.10+, standard library only."""

from itertools import product


def even(p):
    n = len(p)
    assert sorted(p) == list(range(n))
    return sum(p[i] > p[j] for i in range(n) for j in range(i+1, n)) % 2 == 0


def family(n, u, i):
    # Rows are pullbacks. The three swaps have disjoint supports.
    rest = [j for j in range(1, n) if j != u]
    pairs = [(u, 0), tuple(rest[:2]), tuple(rest[2:4])]
    rho = list(range(n))
    if u != i:
        k = next(j for j in rest if j != i)
        rho[u], rho[i], rho[k] = i, k, u
    rows = []
    for swaps in [(), (0, 1), (0, 2), (1, 2)]:
        p = rho.copy()
        for j in swaps:
            a, b = pairs[j]
            p[a], p[b] = p[b], p[a]
        assert even(p)
        rows.append(p)
    return rows


def swaps():
    # Check every entry of the operator, and compose row and column
    # operators on a signed test array with independent outside terms.
    n = 8
    coeff = (1, -1, -1, 1)
    families = {}
    for u, i in product(range(1, n), repeat=2):
        rows = families[u, i] = family(n, u, i)
        for x, y in product(range(n), repeat=2):
            value = sum(a * (row[x] == y) for a, row in zip(coeff, rows))
            assert value == 2 * ((x == u)-(x == 0)) * ((y == i)-(y == 0))
    b = [[(3*i*i + 7*i*j + j) % 19 - 9 for j in range(n)] for i in range(n)]
    tests = 0
    for (u, i), left in families.items():
        for (v, j), right in families.items():
            contrast = b[i][j] - b[0][j] - b[i][0] + b[0][0]
            for x, y in product(range(n), repeat=2):
                signed = sum(coeff[r]*coeff[s] *
                             (b[left[r][x]][right[s][y]] + r*r - 17*s + 5)
                             for r, s in product(range(4), repeat=2))
                assert signed == 4*contrast*((x == u)-(x == 0))*((y == v)-(y == 0))
            tests += 1
    print(len(families), "one-block maps,", tests, "two-block maps")


def cyclic(k):
    return [[(b-a) % k for b in range(k)] for a in range(k)]


def split(k):
    # Two halves of equal size. First use internal shifts in both
    # halves, then shifts between the halves.
    h = k//2
    return [[h*((a//h) ^ (b//h)) + (b-a) % h for b in range(k)] for a in range(k)]


def classes(color):
    k = len(color)
    assert all(sorted(row) == list(range(k)) for row in color)
    assert all(sorted(col) == list(range(k)) for col in zip(*color))
    edges = [[] for _ in range(k)]
    for a, row in enumerate(color):
        for b, u in enumerate(row):
            edges[u].append((a, k+b))
    return edges


def transfer():
    # Compare both formulas, scaled by k^3, on the entire input basis.
    total = 0
    for k in (8, 12, 16):
        source = cyclic(k)
        target = split(k)
        classes(source)
        classes(target)
        # Detect a difference of coloring type by the maximum cycle
        # length in a union of two matchings (connected vs disconnected).
        assert forest_rank(2*k, classes(source)[0]+classes(source)[1]) == 2*k-1
        groups = classes(target)
        assert max(forest_rank(2*k, groups[i]+groups[j]) for i in range(k)
                   for j in range(i)) < 2*k-1
        relabel = [(3-i) % k for i in range(k)]
        for a, b in product(range(k), repeat=2):
            sums = [0]*k
            for x, y in product(range(k), repeat=2):
                i = relabel[source[a][b]]
                j = target[x][y]
                value = k + sum((k*(u == i)-1)*(k*(u == j)-1) for u in range(k))
                assert value == k*k*(i == j)
                sums[j] += value
            assert sums == [k**3*(u == i) for u in range(k)]
            total += 1
    print(total, "matching-color basis transfers")


def forest_rank(n, edges):
    parent = list(range(n))

    def root(v):
        while v != parent[v]:
            v = parent[v]
        return v

    rank = 0
    for a, b in edges:
        x, y = root(a), root(b)
        if x != y:
            parent[x] = y
            rank += 1
    return rank

def gaps():
    tests = 0
    for n in range(16, 128):
        r = n//8
        k = 4*r
        h = k//2
        assert k >= 8 and 2*k <= n and 3*r < n-2
        g = classes(split(k))
        for i in range(0, 2*r, 2):
            # i is the prefix length. Positions i, i+1, i+2 are zero-based.
            assert i+2 < k
            prefix = [edge for group in g[:i] for edge in group]
            a, b = g[h], g[h+1]
            ranks = [forest_rank(n+1, s) for s in
                     (prefix, prefix+a, prefix+b, prefix+a+b)]
            if i:
                assert ranks == [2*k-2, 2*k-1, 2*k-1, 2*k-1]
            else:
                assert ranks[:3] == [0, k, k]
            assert ranks[1]+ranks[2] > ranks[0]+ranks[3]
            tests += 1
    # An arbitrary fixed pair can miss the strict inequality.
    g = classes(cyclic(8))
    assert all(forest_rank(17, g[0]+g[1]+s) == 15
               for s in ([], g[2], g[3], g[2]+g[3]))
    print(tests, "strict forest tests, n = 16 through 127, and one flat control")


def flags():
    # The move X + ((ab)X - X - (bc)(ab)X + (bc)X)/2 in integer halves.
    tests = 0
    for values in product(range(2), repeat=9):
        x = [values[0:3], values[3:6], values[6:9]]
        if any(a > c for a, c in zip(x[0], x[2])):
            continue
        p = [x[1], x[0], x[2]]
        q = [p[0], p[2], p[1]]
        w = [x[0], x[2], x[1]]
        for a, b, c in zip(*x):
            assert 2*c - a + b >= 0
        for j in range(3):
            new = [x[i][j]+p[i][j]-q[i][j]+w[i][j] for i in range(3)]
            a, b, c = [v[j] for v in x]
            assert new == [2*a, a+b, 2*c-a+b]
            assert min(new) >= 0 and sum(new) == 2*(a+b+c)
        tests += 1
    print(tests, "covered three-row supports")


def adverse():
    # H is a sum of [0,e_f-2e_g] over ordered distinct edges.
    # Test all proper, strictly nested nonempty matching prefixes.
    k = 8
    g = classes(split(k))
    count = 0
    for i in range(1, k):
        for j in range(i+1, k+1):
            s = set(e for group in g[:i] for e in group)
            t = set(e for group in g[:j] for e in group)
            f, e = next(iter(s)), next(iter(t-s))
            assert (f in s) - 2*(e in s) == 1
            assert (f in t) - 2*(e in t) == -1
            count += 1
    # An unrelated unbounded factor can have incoherent lifts of swaps.
    # Two applications leave a fourfold ray scaling and a line shift.
    def lift(x, ray, line):
        return x[::-1], 2*ray, line+1

    vertex = ((1, 0), 0, 0)
    point = ((1, 0), 1, 0)
    assert lift(*lift(*point)) == ((1, 0), 4, 2)
    assert lift(*lift(*vertex))[:2] == vertex[:2]
    print(count, "incompatible prefix pairs and the unbounded control")


if __name__ == "__main__":
    swaps()
    transfer()
    gaps()
    flags()
    adverse()
