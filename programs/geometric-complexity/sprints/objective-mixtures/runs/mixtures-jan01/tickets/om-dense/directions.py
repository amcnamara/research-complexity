"""Exact checks of the two-bank span and contacts. Run with python3 -B."""
from itertools import product
from slices import rank_mod


def check(m, p, flips):
    n = m * p
    # Each group consists of m designated labels, followed by their mates.
    def slot(bank, group, i):
        t = m * group + i % m
        return 2 * t + ((i >= m) ^ flips[bank * n + t])

    def block(bank, group):
        return {slot(bank, group, i) for i in range(m)}

    masks = [(block(0, i), block(1, j)) for i in range(p) for j in range(p)]
    normals = [[(int(2 * i in a) - int(2 * i + 1 in a))
                * (int(2 * j in b) - int(2 * j + 1 in b))
                for i in range(n) for j in range(n)] for a, b in masks]
    assert rank_mod([[c % 1009 for c in z] for z in normals]) == p * p
    changes, contacts, batches = [], 0, 0
    for rev, i, j in product(range(2), range(1, 2 * m), range(2 * m)):
        batches += 1
        # A transition is a pair of choices of the labels set to one.
        def left(group, x, y):
            pick = i if i < m else 1
            first = {slot(rev, group, pick if x else 0)}
            if i >= m and y:
                first.add(slot(rev, group, i))
            return first

        def right(group, x):
            return {slot(1 - rev, group, j)} if x else set()

        def orient(a, b):
            return (b, a) if rev else (a, b)

        for bits in product((0, 1), repeat=(2 + (i >= m)) * p):
            u = set().union(*(left(g, bits[g], bits[-1-g]) for g in range(p)))
            v = set().union(*(right(g, bits[g+p]) for g in range(p)))
            x, y = orient(u, v)
            for a, b in masks:
                assert len(a & x) + len(b & y) in (1, 2)
                contacts += 1
        for g, h in product(range(p), repeat=2):
            u0, u1 = left(g, 0, 0), left(g, int(i < m), 1)
            v0, v1 = right(h, 0), right(h, 1)
            x0, y0 = orient(u0, v0)
            x1, y1 = orient(u1, v1)
            changes.append([((int(a in x1) - int(a in x0)) *
                             (int(b in y1) - int(b in y0))) % 1009
                            for a in range(2*n) for b in range(2*n)])
    # Distinct block products have disjoint supports. Each kills all changes.
    for a, b in masks:
        for z in changes:
            assert sum(z[i * 2*n + j] for i in a for j in b) % 1009 == 0
    assert rank_mod(changes) == 4 * n * n - p * p
    return batches, len(changes), contacts


if __name__ == "__main__":
    cases = [(2, 1, f) for f in product(range(2), repeat=4)]
    for m, p in ((3, 1), (2, 2), (3, 2), (5, 2)):
        cases.extend((m, p, [(i * i + i // 3 + a * (i // 2)) % 2
                             for i in range(2*m*p)]) for a in range(2))
    print("fixtures, batches, changes, contacts", len(cases),
          *map(sum, zip(*(check(*args) for args in cases))))
