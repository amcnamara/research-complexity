"""Small nonuniform lists of forbidden names. No external data."""
from itertools import permutations
from math import comb, exp, prod, isclose
from random import Random


def expectations(n):
    # Each row excludes its own index, plus a different name at one slot.
    def rows(i, side):
        j = (i + 1 + side) % n
        return [sum(1 << b for b in t) for t in permutations(range(n), 3)
                if i not in t and t[(i+side) % 3] != j]

    tables = [[rows(i, s) for i in range(n)] for s in range(2)]
    words = range(1 << n)
    layers = [[v for v in words if v.bit_count() == j] for j in range(n+1)]
    matrices = []
    tests = 0
    for side in tables:
        matrix = []
        for v in words:
            p = [sum(bool(t & v) for t in row)/(2*len(row)) for row in side]
            dist = [prod(a if y >> j & 1 else 1-a for j, a in enumerate(p)) for y in words]
            assert isclose(sum(dist), 1)
            if v:
                x = v.bit_count()/n
                b = (1-(1-x)**3)/2
                d = [a-b for a in p]
                factor = exp(-2*sum(d)/(1-b))
                mean = sum(exp(2*a/(b*(1-b))) for a in d)/n
                for j, layer in enumerate(layers):
                    mass = b**j*(1-b)**(n-j)
                    ratio = sum((dist[y]/mass)**2 for y in layer)/comb(n, j)
                    assert ratio <= factor*mean**j*(1+1e-11)
                    tests += 1
            matrix.append(dist)
        matrices.append(matrix)
    expected = sum(matrices[0][i][j]*matrices[1][j][i] for i in words for j in words)
    print("dimension, likelihood tests, mean mutual tails", n, tests, round(expected, 8))


def guards():
    # Six base coordinates, six pairs. No row reads itself.
    rng = Random(427)
    n = 6
    words = range(1 << n)

    def row(i):
        ordered = rng.sample([j for j in range(n) if j != i], 3)
        table = rng.randrange(128) << 1
        return [(table >> sum(((x >> v) & 1) << (2-j)
                              for j, v in enumerate(ordered))) & 1 for x in words]

    def mapping():
        rows = [row(i) for i in range(n)]
        return [sum(r[v] << j for j, r in enumerate(rows)) for v in words]

    checks = stray = 0
    for _ in range(1024):
        succ, pred = mapping(), mapping()
        for w in words:
            if pred[succ[w]] != w:
                continue
            stray += int(w != 0)
            # Every coordinate is tested. Guard a must vanish.
            # At each b the fixed equation is b = w_j AND NOT b.
            extensions = [b for b in words if (w & ~b) == b]
            assert extensions == ([0] if w == 0 else [])
            checks += len(words)
    assert stray > 0
    print("cross-guard assignments, nonzero base tails", checks, stray)


if __name__ == "__main__":
    for size in range(5, 9):
        expectations(size)
    guards()
