"""Integer replica split tests and finite graph controls. No floating point."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random


def word(i, j, z):
    return (1-i, i, 1-j, j, z)


def rectangle(i, j):
    return (word(i, j, 1), word(j, 1-i, 0))


def grid(i, j):
    return rectangle(i, j) + rectangle(j, i)


def cross(g):
    a, b, c, d = (g(i, j) for i, j in product(range(2), repeat=2))
    assert all(w+x == y+z for ra, rb, rc, rd in zip(a, b, c, d)
               for w, x, y, z in zip(ra, rd, rb, rc))
    return [[sum((c[l][i]-a[l][i])*(b[l][j]-a[l][j]) for l in range(len(a)))
             for j in range(5)] for i in range(5)]


def replica():
    rng = Random(833)
    assert any(any(row) for row in cross(rectangle))
    assert not any(any(row) for row in cross(grid))
    pairs = list(product(range(2), repeat=2))
    assert len(set(grid(i, j) for i, j in pairs)) == 4
    tables = [sum(a[1]*a[3]*a[4] for a in grid(i, j)) for i, j in pairs]
    assert tables[0]+tables[3]-tables[1]-tables[2] == 2
    total = 0
    for _ in range(16):
        frozen = [word(*[rng.randrange(2) for _ in range(3)]) for _ in range(4)]
        w = {(i, j): rng.randint(-20, 20) for i in range(20) for j in range(i, 20)}
        vals = {}
        for x, y in product(product(range(2), repeat=3), repeat=2):
            rows = [sum(row, ()) for row in zip(frozen, *(grid(i, j) for i, j in zip(x, y)))]
            vals[x, y] = sum(c*row[i]*row[j] for row in rows for (i, j), c in w.items())
        zero = (0,)*3
        for (x, y), val in vals.items():
            assert val+vals[zero, zero] == vals[x, zero]+vals[zero, y]
            total += 1
    return total


def graph_controls():
    edges = {(i, i) for i in range(3)} | {(i, (i+1) % 3) for i in range(3)}
    hub = {(3, i) for i in range(3)}
    def squares(g):
        return [(i, j, k, l) for i, j in combinations(range(4), 2)
                for k, l in combinations(range(3), 2)
                if set(product((i, j), (k, l))) <= g]
    assert not squares(edges) and len(squares(edges | hub)) == 3
    assert sum(all((i, a) in edges for i, a in enumerate(w))
               for w in permutations(range(3))) == 2
    cycles = []
    for i in range(3):
        k = (i+1) % 3
        cycles.append(Counter({(i, i): 1, (i, k): -1, (3, i): -1, (3, k): 1}))
    # Each non-hub diagonal reads one coefficient, so the whole lattice is spanned.
    num = 0
    for u in product(range(-4, 5), repeat=3):
        t = {e: sum(z*m[e] for z, m in zip(u, cycles)) for e in edges | hub}
        assert tuple(t[i, i] for i in range(3)) == u
        assert all(sum(t[i, j] for i, j in t if i == k) == 0 for k in range(4))
        assert all(sum(t[i, j] for i, j in t if j == k) == 0 for k in range(3))
        assert all(t[e] == 0 for e in hub) == (u[0] == u[1] == u[2])
        num += 1
    return num


if __name__ == "__main__":
    print("dense score separations", replica())
    print("signed table moves", graph_controls())
