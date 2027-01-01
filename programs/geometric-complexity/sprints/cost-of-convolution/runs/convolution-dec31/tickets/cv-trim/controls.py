"""Integer identity checks for the fixed three-cube and six-bit test patterns."""

from itertools import combinations, product
from math import prod

# C=Q=[0,1]^3, R=[0,2]^3 in its simplex display on the eight given vertices.
# All slacks are multiplied by the same U. Centers and outputs use doubled units.
X = tuple(product(range(2), repeat=3))
F = tuple(product(range(3), (-1, 1)))
M = 8  # 1 + alpha
U = (32 * 28) ** 3
LOW, HIGH = 8, 9


def masses(h, total):
    """Counts of triples falling into a given pattern, repeated to total U."""
    assert all(0 <= a <= total for a in h)
    copies = U // total**3
    assert copies * total**3 == U
    return tuple(copies * prod(a if flag else total - a for a, flag in zip(h, word))
                 for word in X)


def support(f, interval):
    j, sign = f
    rows = {i for i, word in enumerate(X) if word[j] != int(sign > 0)}
    if interval:
        rows.add(HIGH if sign > 0 else LOW)
    return rows


def table(interval):
    z, q = {}, {}
    for f in F:
        j, sign = f
        # c is twice the facet center. The original negative point is that center.
        c = tuple(1 + sign * int(i == j) for i in range(3))
        q[f] = tuple((2 * M - 1) * a + 2 * sign * interval for a in c)
        for x in X:
            gap = int(x[j] != int(sign > 0))
            if interval:
                s = sign * (1 - gap)
                # 2M times the old output. The old face coordinate is unchanged.
                h = [2 * M * c[i] + 2 * x[i] - c[i] + 2 * sign * gap for i in range(3)]
                old = masses(h, 4 * M)
                z[x, f] = old + (U * (1 + s), U * (1 - s))
            else:
                s = 0
                length = M - gap
                h = [2 * length * c[i] + 2 * x[i] - c[i] - 2 * gap * (1 - c[i])
                     for i in range(3)]
                w = masses(h, 4 * length)
                nums = tuple(length * a + gap * (U // 8) for a in w)
                assert all(a % M == 0 for a in nums)
                old = tuple(a // M for a in nums)
                z[x, f] = old
            assert min(z[x, f]) >= 0 and sum(old) == U
            for i in range(3):
                visible = 4 * M * sum(a * v[i] for a, v in zip(old, X)) + 2 * s * U
                assert visible == U * (2 * x[i] + q[f][i])
            for i in support(f, False):
                if interval:
                    assert old[i] == 0
                else:
                    assert M * 8 * old[i] == gap * U
    # The negative point wins just its own test among these six.
    assert len({tuple(2 * v + a for v, a in zip(x, q[f])) for x, f in z}) == len(z)
    for g in F:
        j, sign = g
        for f in F:
            assert (sign * q[f][j] == sign * q[g][j]) == (f == g)
            assert sign * q[f][j] <= sign * q[g][j]
            for x in X:
                deficit = 2 * int(x[j] != int(sign > 0)) + sign * (q[g][j] - q[f][j])
                paid = sum(z[x, f][i] * (2 * M if i < 8 else 1)
                           for i in support(g, interval))
                assert U * deficit == 2 * paid
    print("interval", interval, "columns", len(z), "support equalities", len(z) * len(F))
    return z


def corners(z, i, x, y, f, g):
    return z[x, f][i] - z[y, f][i] - z[x, g][i] + z[y, g][i]


def trims(z, interval):
    count = 0
    for size in range(1, len(F) + 1):
        for E in combinations(F, size):
            rows = set.intersection(*(support(f, interval) for f in E))
            seen = set()
            for x, y in combinations(X, 2):
                for f, g in combinations(E, 2):
                    vals = {i: corners(z, i, x, y, f, g) for i in rows}
                    if interval:
                        assert all(v == 0 for i, v in vals.items() if i < 8)
                    else:
                        assert len(set(vals.values())) <= 1
                    seen.update(i for i, v in vals.items() if v)
            if interval:
                assert len(seen) == int(size > 1 and len({s for _, s in E}) == 1)
            else:
                assert seen == (rows if size > 1 else set())
            count += 1
    print("interval", interval, "nonempty retained subfamilies", count)


def full_minor(z):
    # Two tests agree on the support indices for 000, 001 and the upper interval bound.
    f, g = (0, 1), (1, 1)
    assert support(f, True) & support(g, True) == {0, 1, HIGH}
    x, y = (0, 0, 0), (1, 0, 0)
    vectors = [tuple(corners(z, i, x, y, f, h) for i in (0, 1, HIGH))
               for h in ((2, -1), (2, 1), g)]
    assert vectors[0][1] == vectors[1][0] == 0 and vectors[2][:2] == (0, 0)
    diag = tuple(v[i] for i, v in enumerate(vectors))
    assert prod(diag) != 0
    print("full minor diagonal", diag, "retained rank", 1)

def six_bits():
    # Every subset of the specified two-element row labels. Count disjoint
    # pairs in the rectangle using all columns that avoid singleton hits.
    rows = tuple(sum(1 << i for i in A) for A in combinations(range(6), 2))
    cols = range(64)
    avoid, disjoint = [], []
    for A in rows:
        avoid.append(sum(1 << B for B in cols if (A & B).bit_count() != 1))
        disjoint.append(sum(1 << B for B in cols if not (A & B)))
        assert disjoint[-1].bit_count() == 16
        for B in cols:
            t = (A & B).bit_count()
            assert (t - 1) * (t - 2) == 2 * int(t == 0)
    for A, C in combinations(rows, 2):
        assert any(bool(A & (1 << i)) != bool(C & (1 << i)) for i in range(6))
    for mask in range(1 << len(rows)):
        chosen = [j for j in range(len(rows)) if mask & (1 << j)]
        B = (1 << 64) - 1
        for j in chosen:
            B &= avoid[j]
        assert sum((B & disjoint[j]).bit_count() for j in chosen) <= 64
    print("six-bit row lists", 1 << len(rows))


if __name__ == "__main__":
    for use_interval in (False, True):
        columns = table(use_interval)
        trims(columns, use_interval)
        if use_interval:
            full_minor(columns)
    six_bits()
