"""Exact tests of the fixed observation restriction on the matching control."""
from fractions import Fraction
from itertools import combinations, permutations, product


def rank(columns):
    pivots = {}
    for v in columns:
        row = list(map(Fraction, v))
        for p, u in sorted(pivots.items()):
            if row[p]:
                row = [a - row[p] * b for a, b in zip(row, u)]
        p = next((i for i, x in enumerate(row) if x), None)
        if p is not None:
            pivots[p] = [a / row[p] for a in row]
    return len(pivots)


def kappa(table, signs):
    """Each pair lists images of (1,1), (1,-1), in that order."""
    for k in reversed(range(len(table) + 1)):
        for J in combinations(range(len(table)), k):
            tangents = [table[i][signs[i]] for i in J]
            normals = [table[i][1 - signs[i]] for i in J]
            if rank(tangents + normals) == k + rank(tangents):
                return k
    raise AssertionError("empty set must work")


def report(table):
    r = len(table)
    b = rank([v for pair in table for v in pair])
    savings = {s: kappa(table, s) for s in product((0, 1), repeat=r)}
    for s, k in savings.items():
        opp = tuple(1 - i for i in s)
        assert k <= b and 2 * (k + savings[opp] - r) <= b
    if b:
        assert min(savings.values()) <= b - 1
    return min(savings.values()), max(savings.values())


def matching():
    perms = [p for p in permutations(range(3)) if p[0] != 1]
    labels = {tuple(int(i == j) for i, j in enumerate(p)) for p in perms}
    assert labels == {(x, y, x*y) for x, y in product((0, 1), repeat=2)}
    # Every nonempty local subset ties for an integer linear objective.
    for mask in range(1, 16):
        f = [int(bool(mask & (1 << j))) for j in range(4)]
        a, b, c, d = f
        for x, y, w in labels:
            assert a + (c-a)*x + (b-a)*y + (d+a-b-c)*w == f[2*x+y]
    print("matching permutations", len(perms), "possible local tie sets", 15)


if __name__ == "__main__":
    matching()
    V = list(product((0, 1), repeat=2))
    small = list(product(V, repeat=2))
    for table in product(small, repeat=2):
        report(table)
    print("two pairs, two binary tangent images per pair, tables", len(small)**2)
    for b in (2, 3):
        vectors = [tuple(i**j for j in range(b)) for i in range(2*b - 2)]
        table = list(combinations(vectors, 2))
        lo, hi = report(table)
        assert lo == hi == b-1
        print("rank", b, "pairs", len(table), "signs", 2**len(table),
              "saving range", (lo, hi), "pieces per sign", 2**(len(table)-lo))
    one = (1, 0, 0, 0)
    basis = [one[i:] + one[:i] for i in range(4)]
    assert report([(basis[0], basis[1]), (basis[2], basis[3])]) == (2, 2)
