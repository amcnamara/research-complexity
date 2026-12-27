"""Replay the cross determinants, including a nonintegral diagonal."""

from fractions import Fraction as Q
from itertools import combinations
from math import lcm

from build import law


def independent_basis(residual, indices):
    """Greedy basis of a list of nonzero vectors using only their Gram entries."""
    sub = {(i, j): residual[i][j] for i in indices for j in indices}
    basis = []
    for i in indices:
        if not sub[i, i]:
            continue
        assert sub[i, i] > 0
        basis.append(i)
        nz = [j for j in indices if j > i and sub[i, j]]
        for j in nz:
            for k in nz:
                sub[j, k] -= sub[j, i] * sub[i, k] / sub[i, i]
    return basis


def two_bases(residual, indices, r):
    """Remove successive bases until their spans agree, or the list ends."""
    current = sorted(indices)
    last = None
    while current:
        basis = independent_basis(residual, current)
        assert basis and (last is None or len(basis) <= len(last))
        if last is not None and len(basis) == len(last):
            return last, basis
        current = [i for i in current if i not in basis]
        last = basis
    assert len(indices) <= r*(r+1)//2
    return None


def extend(residual, left, right):
    """Remove a pair of bases by elimination. Last row and column are v."""
    rem = [row.copy() for row in residual]
    mul = Q(1)
    for i in left:
        j = next(k for k in right if rem[i][k])
        pivot = rem[i][j]
        mul *= pivot
        col = [(k, row[j]/pivot) for k, row in enumerate(rem) if row[j]]
        coeff = [(k, x) for k, x in enumerate(rem[i]) if x]
        for a, ratio in col:
            for b, val in coeff:
                rem[a][b] -= ratio * val
    assert all(rem[i][j] == rem[j][i] for i, j in combinations(range(len(rem)), 2))
    assert all(rem[i][i] == 0 for i in left+right)
    return rem, abs(mul)


def replay(n, split):
    rows = list(law(n))
    if split:
        p, y = rows.pop(0)
        rows += [(p*Q(5, 13), y), (p*Q(8, 13), y)]
    t = len(rows)
    r = t-n+1
    c = [(n-1)*p for p, _ in rows]
    h = [n*(1/v-1) for v in c]
    assert sum(c) == n-1 and sum(a*b for a, b in zip(c, h)) == n*r
    assert any(x.denominator != 1 for x in h) == split
    columns = [sum((x == 1) << j for j, x in enumerate(y)) for _, y in rows]
    R = [[h[i] if i == j else Q(2*(a ^ b).bit_count()-n) for j, b in enumerate(columns)]
         for i, a in enumerate(columns)]
    for row in R:
        assert sum(x*y for x, y in zip(row, c)) == n
    # R C R = n R. Clear the rational denominators before the matrix products.
    den = lcm(*(v.denominator for v in h+c))
    mat = [[int(v*den) for v in row] for row in R]
    for i, row in enumerate(mat):
        rc = [v*int(p*den) for v, p in zip(row, c)]
        for j, col in enumerate(mat):
            assert sum(a*b for a, b in zip(rc, col)) == n*row[j]*den**2
    # Orthogonal projection of the Gram entries after each common extension.
    norm = Q(n-1, n)
    rem = [row + [Q(1)] for row in R] + [[Q(1)]*t + [norm]]
    dim = 0
    D = Q(1)
    steps = []
    while True:
        projected = norm - rem[t][t]
        assert D >= 1 and D.denominator == (D*projected).denominator == 1
        assert 0 <= projected <= 1-1/D
        assert all(rem[i][i] >= 0 for i in range(t))
        outside = [i for i in range(t) if rem[i][i]]
        assert sum(c[i] for i in outside) >= n/D-1
        candidates = [i for i in outside if h[i] <= 4*r*D]
        assert len(candidates) >= 3*n/(4*D)-1
        # Exercise multiple steps even where the asymptotic bound is vacuous.
        pair = None
        for limit in sorted({h[i] for i in candidates}):
            pair = two_bases(rem, [i for i in candidates if h[i] <= limit], r)
            if pair:
                break
        if not pair:
            assert n <= 4*(r+1)**2*D
            if not split:
                assert dim == r and projected == norm
            break
        left, right = pair
        k = len(left)
        assert not set(left) & set(right)
        rem, factor = extend(rem, left, right)
        assert factor <= (4*r*D)**k
        D *= factor
        dim += k
        assert dim <= r
        steps.append(k)
    W = sum((1-v)**2/v for v in c)
    assert W >= (1 if t % 2 else 1+Q(r*r-1, n))
    print(f"N={n:3d}, split={split}, dimensions added {steps}, final {dim}/{r}")


def dispersion():
    count = 0
    for q in range(5, 14):
        n = 1 << q
        for t in range(n+4*q, 2*n-4, 4):
            small, large = Q(n-2, t), Q(n, t)
            assert 0 < small < large <= Q(n, n+4)
            assert t*(small+large)/2 == n-1
            assert t*small/4 == Q(n-2, 4) and t*large/4 == Q(n, 4)
            W = t*((1-small)**2/small+(1-large)**2/large)/2
            s = t-n
            gap = W-1-Q((s+1)**2-1, n)
            assert gap == Q((s+2)**2-(n-2)**2, n*(n-2)) < 0
            count += 1
    print(count, "single-pair controls")


if __name__ == "__main__":
    for q in range(2, 8):
        for split in (False, True):
            replay(1 << q, split)
    dispersion()
