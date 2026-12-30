"""Exact checks of the grid, endpoint and price arguments, with small parameters."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def rank(rows):
    # Integer row operations preserving rank over the rationals.
    if not rows:
        return 0
    rows = list(rows)
    size = 0
    for i in range(len(rows[0])):
        p = next((j for j in range(size, len(rows)) if rows[j][i]), None)
        if p is None:
            continue
        rows[p], rows[size] = rows[size], rows[p]
        a = rows[size]
        for j in range(size+1, len(rows)):
            if (b := rows[j])[i]:
                rows[j] = [a[i]*x-b[i]*y for x, y in zip(b, a)]
        size += 1
    return size


def grid():
    r, k = 5, 3
    M = [[i**j for j in range(k)] for i in range(1, r+1)]
    slopes = [1, -2, -4, 8]  # h = 2, divided by common factor
    base = [1, -2, -4, 8, 1]
    bound = sum(comb(r, j)*3**j for j in range(k))
    for mixed in [False, True]:
        bad = 0
        for s in product(slopes, repeat=r):
            rows = [[(s[i]-base[i])*v+(i+1 if mixed and j == 0 else 0)
                     for j, v in enumerate(M[i])] for i in range(r)]
            bad += rank(rows) < k
        assert bad <= bound and (mixed or bad == bound)
        print("four slopes, mixed offset", mixed, "failures", bad, "bound", bound)


def residual():
    # Include cases where the fixed row span already contains variable rows.
    r, d = 9, 4
    V = [[i**j for j in range(d)] for i in range(1, r+1)]
    for a in range(d):
        bound = 2**a * sum(comb(r-2*a, j) for j in range(d-a))
        for aligned in [True, False]:
            W = V[:a] if aligned else [[int(i == j) for j in range(d)] for i in range(a)]
            bad = footprint = 0
            for bits in product([0, 1], repeat=r-a):
                # Evaluate the spanning-set count independently of the offsets.
                subset = [v for v, bit in zip(V, bits) if bit]
                fails = rank(W+subset) < d
                footprint += fails
                if fails:
                    kept, skipped = W[:], 0
                    for v, bit in zip(V, bits):
                        if rank(kept+[v]) == len(kept):
                            skipped += 1
                        elif bit:
                            kept.append(v)
                    assert skipped <= a and len(kept) < d
                rows = [[v*bit + (i if j == 0 else 0) for j, v in enumerate(row)]
                        for i, (row, bit) in enumerate(zip(V, bits))]
                bad += rank(W+rows) < d
            assert bad <= footprint <= bound
            if aligned:
                assert footprint == bound
            print("fixed rows", a, "aligned", aligned,
                  "failures, footprint, scan bound", bad, footprint, bound)


def interpolation():
    m = 40
    nodes = [1+Q(i+1, m*m) for i in range(m)]
    powers = [[t**j for t in nodes] for j in range(m)]
    largest = 0
    for i in range(m):
        left = [u for u in range(9) if u != i][:8]
        right = [u for u in range(m-9, m) if u != i][:8]
        for j in range(0, m, 2):
            coeff = {i: Q(1)}
            for l, r in zip(left, right):
                alpha = Q(r-i, r-l)
                for u, c in [(l, alpha), (r, 1-alpha)]:
                    coeff[u] = -c*powers[j][i]/(8*powers[j][u])
                    largest = max(largest, abs(coeff[u]))
            assert all(sum(v*powers[k][u] for u, v in coeff.items()) == 0
                       for k in [j, j+1])
    assert largest < Q(3, 4)
    print(m*m//2, "interpolations, max modulus below 3/4")


def announced_price():
    # Four columns vanish on the signed cube vertex by direct summation.
    # Powers of the actual nodes differ from the following by column scalings.
    m, d = 16, 4
    F = [(-1)**bin(i).count("1") for i in range(m)]
    rows = [[(m*m+i+1)**j for j in range(d)] for i in range(m)]
    assert all(sum(s*v[j] for s, v in zip(F, rows)) == 0 for j in range(d))
    slopes = []
    for target in F:
        x = Q(1, 3) if target == 1 else -Q(11, 15)
        active = []
        for first, second in product([0, 1], repeat=2):
            y, derivative = x, Q(1)
            for p, bit in [(2, first), (4, second)]:
                gap = y-Q(p-1, p+1)
                if (bit and gap < 0) or (not bit and gap > 0):
                    break
                coeff = 1+p if bit else -Q(p+1, p)
                y = -1+coeff*gap
                derivative *= coeff
            else:
                assert y == target
                active.append(derivative*8)
        assert len(set(active)) == 2 and all(v.denominator == 1 for v in active)
        slopes.append(list(map(int, active)))

    def gradients(bits):
        return [[slopes[i][bits[i]]*x for x in row] for i, row in enumerate(rows)]

    # List actual d-planes from 16 branch tuples incident to this very price.
    spaces = [gradients(pattern*4) for pattern in product([0, 1], repeat=4)]
    assert all(rank(space) == d for space in spaces)
    for n, bits in enumerate(product([0, 1], repeat=m), 1):
        candidate = gradients(bits)
        if all(rank([a+b for a, b in zip(candidate, space)]) == 2*d for space in spaces):
            print("one announced price,", len(spaces), "adversarial planes, first escape", n)
            return
    raise AssertionError("no simultaneous escape")


if __name__ == "__main__":
    grid()
    residual()
    interpolation()
    announced_price()
