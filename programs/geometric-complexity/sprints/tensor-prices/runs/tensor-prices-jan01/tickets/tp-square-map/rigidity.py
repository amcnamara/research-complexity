"""Exact small tests for the two notions of a cut and length rigidity."""
from itertools import combinations_with_replacement, product

from kernels import rank


def dot(a, b):
    return sum(u*v for u, v in zip(a, b))


def projector_rank(rows):
    pairs = list(combinations_with_replacement(range(len(rows[0])), 2))
    return rank([[v[i]*v[j] for i, j in pairs] for v in rows])


def skew(m):
    if m == 1:
        return [[0]]
    n = m//2
    a = skew(n)
    return [v+[x+(i == j) for j, x in enumerate(v)] for i, v in enumerate(a)] + [
        [x-(i == j) for j, x in enumerate(v)]+[-x for x in v]
        for i, v in enumerate(a)]


def selector():
    m = 8
    C = skew(m)
    assert all(C[i][j] == -C[j][i] and abs(C[i][j]) == (i != j)
               and dot(C[i], C[j]) == (m-1)*(i == j)
               for i in range(m) for j in range(m))
    rows = []
    for word in range(1 << m):
        v = [1]+[1-2*((word >> i) & 1) for i in range(1, m)]
        if word & 1:
            v = [dot(u, v) for u in C]
        assert dot(v, v) == m*((m-1) if word & 1 else 1)
        rows.append(v)
    # Independent rescaling of each word leaves the projector rank unchanged.
    assert projector_rank(rows) == m*(m+1)//2
    # Gram times m(m-1) as the coefficients of 1 and sqrt(m-1).
    def gram(i, j):
        g = dot(rows[i], rows[j])
        if (i ^ j) & 1:
            return (0, g)
        return (g if i & 1 else g*(m-1), 0)
    G = [[gram(i, j) for j in range(len(rows))] for i in range(len(rows))]
    passed = 0
    for mask in range(1, (1 << m)-1):
        block = [x for x in range(len(rows)) if not x & ~mask]
        outside = [x for x in range(len(rows)) if not x & mask]
        ok = all(G[x | d][y | d] == G[x][y]
                 for x, y in combinations_with_replacement(block, 2)
                 for d in outside)
        assert ok == (not mask & 1 or mask == 1)
        passed += ok
    assert passed == 128
    print(f"selector: {len(rows)} normalized lengths, projector rank 36, "
          f"{passed}/254 directed proper cuts pass")


def phases(b):
    # The first b bits form the seed. Each column of the sign matrix has
    # two control bits. Coordinates are scaled to remove the square root.
    L = 2**b
    n = b + 2*L
    H = [[(-1)**((i & j).bit_count()) for j in range(L)] for i in range(L)]
    phases3 = [(2, 0), (-1, 1), (-1, -1)]
    rows = []
    orbits = [set() for _ in range(L)]
    for x in range(1 << n):
        y = x & (L-1)
        t = [((x >> (b+2*j)) & 3).bit_count() for j in range(L)]
        a = tuple(dot(h, t) % 3 for h in H)
        orbits[y].add(a)
        rows.append([(1+(i == y))*u for i, j in enumerate(a) for u in phases3[j]])
    assert all(len(s) == 3**L for s in orbits)
    r = projector_rank(rows)
    assert r == L*(2*L+1)
    # Integer Gram after restoring sqrt(3) in the imaginary coordinates.
    left = [[(1 if i % 2 == 0 else 3)*u for i, u in enumerate(v)] for v in rows]
    G = [[dot(u, v) for v in rows] for u in left]
    assert all(g[i] == 4*(L+3) for i, g in enumerate(G))
    failed = []
    for i in range(n):
        mask = 1 << i
        rest = [x for x in range(len(rows)) if not x & mask]
        assert len({G[x][x | mask] for x in rest}) == 1
        if any(G[x][y] != G[x | mask][y | mask]
               for x, y in combinations_with_replacement(rest, 2)):
            failed.append(i)
    assert failed == list(range(b))
    print(f"seeds: {len(rows)} normalized lengths, {L} orbits of size {3**L}, "
          f"projector rank {r}, {n} singleton passes, {len(failed)} complement failures")


if __name__ == "__main__":
    selector()
    for bad_bits in range(3):
        phases(bad_bits)
